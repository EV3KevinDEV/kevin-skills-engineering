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
