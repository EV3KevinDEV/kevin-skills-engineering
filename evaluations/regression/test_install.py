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

    def prepare_batch(self):
        """Two pinned upgrades, one unchanged package and one new installation."""
        source = self.base / "source"
        previous = {}
        archived = {}
        for name in ("alpha", "bravo", "current", "new"):
            src = source / name
            (src / "agents").mkdir(parents=True)
            (src / "agents/openai.yaml").write_bytes(b"interface: {}")
            (src / "SKILL.md").write_bytes(b"new entry")
            if name == "new":
                continue
            old = {"SKILL.md": name.encode(), "agents/openai.yaml": b"interface: {}"}
            if name == "current":
                old["SKILL.md"] = b"new entry"
            else:
                previous[name] = {rel: install.digest(data) for rel, data in old.items()}
                archived.update({f"{name}/{rel}": data for rel, data in old.items()})
                (src / "references").mkdir()
                (src / "references/new.md").write_bytes(b"more detail")
                (src / "SKILL.md").write_bytes(b"[New](references/new.md)")
            dst = self.target / name
            (dst / "agents").mkdir(parents=True)
            for rel, data in old.items():
                (dst / rel).write_bytes(data)
        patches = patch.multiple(install, SOURCE=source, PREVIOUS=previous)
        patches.start()
        self.addCleanup(patches.stop)
        return archived

    def test_batch_preview_backup_and_idempotence(self):
        archived = self.prepare_batch()
        before = install.manifest(self.target)
        self.assertEqual(install.install(self.target, self.backup), 3)
        self.assertFalse(self.backup.exists())
        self.assertEqual(install.manifest(self.target), before)
        self.assertEqual(install.install(self.target, self.backup, True), 3)
        with ZipFile(self.backup) as archive:
            self.assertCountEqual(archive.namelist(), archived)
            for name, data in archived.items():
                self.assertEqual(archive.read(name), data)
        self.assertEqual(install.manifest(self.target), install.manifest(install.SOURCE))
        self.assertEqual(install.install(self.target, apply=True), 0)

    def test_batch_requires_fresh_external_zip(self):
        self.prepare_batch()
        self.backup.write_bytes(b"existing backup")
        before = install.manifest(self.target)
        for path in (None, self.backup, self.base / "old.txt", self.target / "old.zip",
                     install.SOURCE / "old.zip"):
            with self.subTest(path=path), self.assertRaisesRegex(ValueError, "new ZIP"):
                install.install(self.target, path, True)
        self.assertEqual(self.backup.read_bytes(), b"existing backup")
        self.assertEqual(install.manifest(self.target), before)

    def test_batch_refuses_changed_second_package_before_backup(self):
        self.prepare_batch()
        (self.target / "bravo/SKILL.md").write_bytes(b"local edit")
        before = install.manifest(self.target)
        with self.assertRaisesRegex(ValueError, "Local differences"):
            install.install(self.target, self.backup, True)
        self.assertFalse(self.backup.exists())
        self.assertEqual(install.manifest(self.target), before)

    def test_batch_refuses_dropping_a_pinned_file(self):
        self.prepare_batch()
        file = self.target / "bravo/references/old.md"
        file.parent.mkdir()
        file.write_bytes(b"old documentation")
        install.PREVIOUS["bravo"]["references/old.md"] = install.digest(b"old documentation")
        before = install.manifest(self.target)
        with self.assertRaisesRegex(ValueError, "Local differences"):
            install.install(self.target, self.backup, True)
        self.assertFalse(self.backup.exists())
        self.assertEqual(install.manifest(self.target), before)

    def test_batch_verifies_archived_bytes_before_any_write(self):
        self.prepare_batch()
        before = install.manifest(self.target)
        write = ZipFile.write

        def corrupt(archive, path, name):
            if name == "bravo/SKILL.md":
                archive.writestr(name, b"wrong bytes")
            else:
                write(archive, path, name)

        with patch.object(ZipFile, "write", corrupt), self.assertRaisesRegex(ValueError, "Backup mismatch"):
            install.install(self.target, self.backup, True)
        self.assertEqual(install.manifest(self.target), before)

    def test_batch_rechecks_every_upgrade_after_backup(self):
        self.prepare_batch()
        before = install.manifest(self.target)
        backup = install.verified_backup

        def edit_after_backup(path, upgrades):
            backup(path, upgrades)
            (self.target / "bravo/SKILL.md").write_bytes(b"concurrent edit")

        with patch.object(install, "verified_backup", edit_after_backup):
            with self.assertRaisesRegex(ValueError, "Local change"):
                install.install(self.target, self.backup, True)
        before["bravo/SKILL.md"] = install.digest(b"concurrent edit")
        self.assertEqual(install.manifest(self.target), before)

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
