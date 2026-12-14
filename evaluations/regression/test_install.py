"""Exercise installation entirely in temporary directories."""
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from zipfile import ZipFile

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
import install


class Installation(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.base = Path(tmp.name).resolve()
        self.target = self.base / "installed"
        self.dest = self.target / "skunk-works"
        self.backup = self.base / "old.zip"

    def test_preview_install_and_idempotence(self):
        n = len(list(install.SOURCE.glob("*/SKILL.md")))
        self.assertEqual(install.install(self.target), n)
        self.assertFalse(self.target.exists())
        self.assertEqual(install.install(self.target, apply=True), n)
        self.assertEqual(install.install(self.target, apply=True), 0)

    def test_missing_nested_resource_prevents_install(self):
        src = self.base / "package" / "sample"
        (src / "agents").mkdir(parents=True)
        (src / "references").mkdir()
        (src / "agents/openai.yaml").write_text("interface: {}", encoding="utf-8")
        (src / "SKILL.md").write_text("[Doc](references/info.md)", encoding="utf-8")
        (src / "references/info.md").write_text("[Run](../scripts/missing.py)", encoding="utf-8")
        with patch.object(install, "SOURCE", src.parent):
            with self.assertRaisesRegex(ValueError, "missing.py"):
                install.install(self.target, apply=True)
        self.assertFalse(self.target.exists())

    def test_unexpected_source_files_prevent_install(self):
        src = self.base / "package" / "sample"
        (src / "agents").mkdir(parents=True)
        (src / "agents/openai.yaml").write_text("interface: {}", encoding="utf-8")
        (src / "SKILL.md").write_text("example", encoding="utf-8")
        (src / "notes.tmp").write_bytes(b"scratch")
        (src / "scripts/__pycache__").mkdir(parents=True)
        (src / "scripts/__pycache__/junk.pyc").write_bytes(b"cache")
        with patch.object(install, "SOURCE", src.parent):
            with self.assertRaisesRegex(ValueError, "Unexpected files"):
                install.install(self.target, apply=True)
        self.assertFalse(self.target.exists())

    def test_unexpected_drift_stops_before_writes(self):
        self.dest.mkdir(parents=True)
        (self.dest / "SKILL.md").write_bytes(b"local edit")
        with self.assertRaises(ValueError):
            install.install(self.target, self.backup, True)
        self.assertEqual(list(self.target.iterdir()), [self.dest])
        self.assertFalse(self.backup.exists())

    def test_legacy_backup_required_and_checked(self):
        self.dest.mkdir(parents=True)
        (self.dest / "SKILL.md").write_bytes(b"original")
        with patch.object(install, "LEGACY", install.manifest(self.dest)):
            with self.assertRaises(ValueError):
                install.install(self.target, apply=True)
            install.install(self.target, self.backup, True)
        with ZipFile(self.backup) as archive:
            self.assertEqual(archive.read("skunk-works/SKILL.md"), b"original")
        self.assertEqual(install.manifest(self.dest), install.manifest(install.SOURCE / "skunk-works"))
