"""Install reviewed packages into an explicit skills directory. Preview by default."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import stat
import tempfile
from zipfile import BadZipFile, ZipFile, ZIP_DEFLATED

from package_check import package_resources

SOURCE = Path(__file__).resolve().parents[1] / "skills"
# SHA-256 of raw skills/ blobs at 6e40c8b479f62e5be1052e17c8d52047e0c04bf7.
PREVIOUS = json.loads(Path(__file__).with_name("skills-6e40c8b.json").read_text(encoding="utf-8"))
# Exact Windows installation at f85f18e. Refuse to overwrite a modified copy.
LEGACY = {
    "SKILL.md": "BC15EE0616F5211DB188CF9547F49869F31255E48D4941EE7A7C77717E93F37A",
    "agents/openai.yaml": "639A0116E307C700286E876252251F434D1F7C6C6992A7B3225169BF478D57DA",
    "references/manager.md": "92F465567CC7C8C623D7D2FE4B4333932DEEA91B5DAE8D088D8835FBE4ADB727",
    "references/practice.md": "7B48EF65D9E03F7161A4151E02D8969FE3771F124ADFFB461AA96FDFD7DC7D85",
    "references/voices.md": "6CE569F1DE3E9A0D3564C6482AF0DD0294C1DC2D76FE6D58D676C6D319127E47",
}


def digest(content):
    return hashlib.sha256(content).hexdigest().upper()


def manifest(folder):
    result = {}
    pending = [folder]
    while pending:
        p = pending.pop()
        info = p.lstat()
        if stat.S_ISLNK(info.st_mode) or getattr(info, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT:
            raise ValueError(f"Review link manually: {p}")
        if stat.S_ISDIR(info.st_mode):
            pending.extend(p.iterdir())
        elif stat.S_ISREG(info.st_mode):
            result[p.relative_to(folder).as_posix()] = digest(p.read_bytes())
        else:
            raise ValueError(f"Review special file manually: {p}")
    return result


def verified_backup(backup, upgrades):
    files = {f"{dst.name}/{rel}": (dst / rel, sig)
             for dst, before in upgrades.items() for rel, sig in before.items()}
    backup.parent.mkdir(parents=True, exist_ok=True)
    with ZipFile(backup, "x", ZIP_DEFLATED) as archive:
        for name, (path, _) in files.items():
            archive.write(path, name)
    with ZipFile(backup) as archive:
        if sorted(archive.namelist()) != sorted(files) or any(
                digest(archive.read(name)) != sig for name, (_, sig) in files.items()):
            raise ValueError("Backup mismatch. No packages changed.")
    print("Verified backup", backup)


def require_unchanged(dst, before):
    if manifest(dst) != before:
        raise ValueError(f"Local change during installation at {dst}. Review the backup.")


def upgrade(src, dst, before, expected):
    require_unchanged(dst, before)
    for rel, sig in expected.items():
        if before.get(rel) == sig:
            continue
        path = dst / rel
        content = (src / rel).read_bytes()
        if digest(content) != sig:
            raise ValueError(f"Source changed during installation: {src / rel}")
        if rel not in before:
            path.parent.mkdir(parents=True, exist_ok=True)
            with path.open("xb") as new:
                new.write(content)
            continue
        with tempfile.TemporaryDirectory(dir=path.parent) as staging:
            replacement = Path(staging) / path.name
            replacement.write_bytes(content)
            if path.is_symlink() or digest(path.read_bytes()) != before[rel]:
                raise ValueError(f"Local change during installation at {path}. Review the backup.")
            os.replace(replacement, path)


def install(target, backup=None, apply=False):
    target = target.resolve()
    if target.is_relative_to(SOURCE) or SOURCE.is_relative_to(target):
        raise ValueError("Choose a skills directory separate from the source")
    plans = []
    upgrades = {}
    for src in sorted(SOURCE.iterdir()):
        if not src.is_dir():
            continue
        expected = manifest(src)
        if "SKILL.md" not in expected or "agents/openai.yaml" not in expected:
            raise ValueError(f"Incomplete package: {src.name}")
        resources = package_resources(src)
        allowed = {"SKILL.md", "agents/openai.yaml"} | {
            p.relative_to(src.resolve()).as_posix() for p in resources
        }
        extra = set(expected) - allowed
        if extra:
            raise ValueError(f"Unexpected files in {src.name}: {sorted(extra)}. Use a clean source.")
        dst = target / src.name
        if dst.is_symlink():
            raise ValueError(f"Review link manually: {dst}")
        if dst.exists():
            before = manifest(dst)
            if before == expected:
                continue
            known = before == PREVIOUS.get(src.name) or (src.name == "skunk-works" and before == LEGACY)
            if not known or not before.keys() <= expected.keys():
                raise ValueError(f"Local differences in {dst}. Reconcile manually, no files changed.")
            upgrades[dst] = before
            action = "upgrade"
        else:
            action = "add"
        plans.append((action, src, dst, expected))
    if upgrades and (not backup or backup.suffix.lower() != ".zip" or backup.exists() or backup.is_symlink()
                     or backup.resolve().is_relative_to(target) or backup.resolve().is_relative_to(SOURCE)):
        raise ValueError("Supply --backup with a new ZIP path outside the source and target skills directories")
    print("Apply" if apply else "Preview", [(action, src.name) for action, src, _, _ in plans])
    if not apply or not plans:
        return len(plans)
    if upgrades:
        verified_backup(backup, upgrades)
        # Catch drift anywhere in the batch before writing even the first package.
        for dst, before in upgrades.items():
            require_unchanged(dst, before)
    target.mkdir(parents=True, exist_ok=True)
    for action, src, dst, expected in plans:
        if action == "add":
            shutil.copytree(src, dst)
        else:
            upgrade(src, dst, upgrades[dst], expected)
        if manifest(dst) != expected:
            raise ValueError(f"Verification failed: {dst}. Check partial installation.")
    print("Verified changes", len(plans))
    return len(plans)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--target", type=Path, required=True)
    parser.add_argument("--backup", type=Path, help="New ZIP outside the skills directories, required for upgrades")
    parser.add_argument("--apply", action="store_true", help="Write changes after preflight")
    options = parser.parse_args()
    try:
        install(options.target, options.backup, options.apply)
    except (ValueError, OSError, BadZipFile) as exc:
        parser.error(str(exc))
