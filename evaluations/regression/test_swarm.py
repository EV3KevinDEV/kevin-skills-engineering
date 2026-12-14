"""Check the optional global preference in isolated, disposable profiles."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

SCRIPTS = Path(__file__).resolve().parents[2] / "skills/swarm-128/scripts"
sys.path.insert(0, str(SCRIPTS))
import preference as pref


class SwarmPreference(unittest.TestCase):
    def setUp(self):
        scratch = tempfile.TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        self.root = Path(scratch.name).resolve()
        self.home = self.root / "profile"
        self.home.mkdir()
        self.base = self.home / "AGENTS.md"
        self.override = self.home / "AGENTS.override.md"

    def commit(self, remove=False):
        proposal = pref.update(self.home, remove)
        result = pref.update(self.home, remove, proposal["fingerprint"])
        self.assertEqual(result["status"], "applied")

    def test_creation_preview_idempotence(self):
        self.home = self.home / "new"
        pref.update(self.home)
        self.assertFalse(self.home.exists())
        self.commit()
        self.assertTrue((self.home / "AGENTS.md").is_file())
        self.assertEqual(pref.update(self.home)["status"], "unchanged")

    def test_nonblank_override_priority_and_exact_undo(self):
        original = b"\xef\xbb\xbf" + "Do not deploy.\r\n使用本地测试".encode()
        self.base.write_bytes(b"Keep this")
        self.override.write_bytes(original)
        self.commit()
        written = self.override.read_bytes()
        self.assertTrue(written.startswith(original + b"\r\n\r\n"))
        self.assertNotIn(b"\n", written.replace(b"\r\n", b""))
        self.commit(remove=True)
        self.assertEqual(self.override.read_bytes(), original)
        self.assertEqual(self.base.read_bytes(), b"Keep this")

    def test_blank_override_and_empty_base(self):
        self.override.write_bytes(b"\xef\xbb\xbf  \r\n")
        self.base.write_bytes(b"")
        self.commit()
        self.assertEqual(self.override.read_bytes(), b"\xef\xbb\xbf  \r\n")
        self.assertIn(pref.RULE, self.base.read_text())

    def test_preserve_later_user_edits(self):
        self.base.write_bytes(b"Earlier.")
        self.commit()
        with self.base.open("ab") as stream:
            stream.write(b"Later.\n")
        self.commit(remove=True)
        self.assertEqual(self.base.read_bytes(), b"Earlier.\nLater.\n")

    def test_stale_preview_detection(self):
        self.base.write_bytes(b"Existing")
        token = pref.update(self.home)["fingerprint"]
        self.base.write_bytes(b"Changed")
        with self.assertRaises(ValueError):
            pref.update(self.home, apply=token)
        self.assertEqual(self.base.read_bytes(), b"Changed")
        token = pref.update(self.home)["fingerprint"]
        self.override.write_bytes(b"New override")
        with self.assertRaises(ValueError):
            pref.update(self.home, apply=token)
        self.assertEqual(self.override.read_bytes(), b"New override")

    def test_malformed_or_edited_content(self):
        for original in (b"a\0b", b"\xff", pref.START.encode(), pref.END.encode()):
            self.base.write_bytes(original)
            with self.assertRaises(ValueError):
                pref.update(self.home)
            self.assertEqual(self.base.read_bytes(), original)
        self.base.write_bytes(b"")
        self.commit()
        self.base.write_bytes(self.base.read_bytes().replace(b"128", b"3"))
        with self.assertRaises(ValueError):
            pref.update(self.home, remove=True)

    def test_custom_home_and_explicit_profile(self):
        with patch.dict(os.environ, {"CODEX_HOME": str(self.home)}):
            self.assertEqual(pref.home_path(), self.home)
            self.assertEqual(pref.home_path(str(self.root)), self.root)
            with self.assertRaises(ValueError):
                pref.home_path("relative")

    def test_linked_target(self):
        self.base.write_bytes(b"Do not change")
        os.link(self.base, self.override)
        with self.assertRaises(ValueError):
            pref.update(self.home)

    def test_cli_checks_revision_and_does_not_touch_config(self):
        config = self.home / "config.toml"
        config.write_bytes(b"[agents]\nmax_threads = 2\n")
        cmd = [sys.executable, "-B", str(SCRIPTS / "preference.py"), "--home", str(self.home)]
        preview = json.loads(subprocess.check_output(cmd))
        self.assertFalse(self.base.exists())
        failed = subprocess.run(cmd + ["--apply", "mismatch"], capture_output=True)
        self.assertEqual(failed.returncode, 2)
        self.assertFalse(self.base.exists())
        self.assertEqual(json.loads(subprocess.check_output(
            cmd + ["--apply", preview["fingerprint"]]))["status"], "applied")
        self.assertEqual(config.read_bytes(), b"[agents]\nmax_threads = 2\n")
        self.assertEqual(json.loads(subprocess.check_output(cmd))["status"], "unchanged")
