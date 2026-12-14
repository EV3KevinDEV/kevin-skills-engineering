"""Install reviewed packages into an explicit skills directory. Preview by default."""
import argparse
import hashlib
import os
from pathlib import Path
import shutil
import tempfile
from zipfile import ZipFile, ZIP_DEFLATED

from package_check import package_resources

SOURCE = Path(__file__).resolve().parents[1] / "skills"
# Exact Windows installation at f85f18e. Refuse to overwrite a modified copy.
LEGACY = {
    "SKILL.md": "BC15EE0616F5211DB188CF9547F49869F31255E48D4941EE7A7C77717E93F37A",
    "agents/openai.yaml": "639A0116E307C700286E876252251F434D1F7C6C6992A7B3225169BF478D57DA",
    "references/manager.md": "92F465567CC7C8C623D7D2FE4B4333932DEEA91B5DAE8D088D8835FBE4ADB727",
    "references/practice.md": "7B48EF65D9E03F7161A4151E02D8969FE3771F124ADFFB461AA96FDFD7DC7D85",
    "references/voices.md": "6CE569F1DE3E9A0D3564C6482AF0DD0294C1DC2D76FE6D58D676C6D319127E47",
}


def manifest(folder):
    result = {}
    for p in [folder, *folder.rglob("*")]:
        if p.is_symlink() or (getattr(p, "is_junction", lambda: False)()):
            raise ValueError(f"Review link manually: {p}")
        if p.is_file():
            result[p.relative_to(folder).as_posix()] = hashlib.sha256(p.read_bytes()).hexdigest().upper()
    return result


def install(target, backup=None, apply=False):
    target = target.resolve()
    if target.is_relative_to(SOURCE) or SOURCE.is_relative_to(target):
        raise ValueError("Choose a skills directory separate from the source")
    plans = []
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
            if src.name != "skunk-works" or before != LEGACY or not set(LEGACY) <= set(expected):
                raise ValueError(f"Local differences in {dst}. Reconcile manually, no files changed.")
            if not backup or backup.exists() or backup.resolve().is_relative_to(target):
                raise ValueError("Supply --backup with a new ZIP path outside the skills directory")
            action = "upgrade"
        else:
            action = "add"
        plans.append((action, src, dst, expected))
    print("Apply" if apply else "Preview", [(action, src.name) for action, src, _, _ in plans])
    if not apply or not plans:
        return len(plans)
    old = target / "skunk-works"
    if any(action == "upgrade" for action, *_ in plans):
        backup.parent.mkdir(parents=True, exist_ok=True)
        with ZipFile(backup, "x", ZIP_DEFLATED) as archive:
            for rel in LEGACY:
                archive.write(old / rel, "skunk-works/" + rel)
        with ZipFile(backup) as archive:
            if any(hashlib.sha256(archive.read("skunk-works/" + rel)).hexdigest().upper() != sig
                   for rel, sig in LEGACY.items()):
                raise ValueError("Backup mismatch. No packages changed.")
        print("Verified backup", backup)
    target.mkdir(parents=True, exist_ok=True)
    for action, src, dst, expected in plans:
        if action == "add":
            shutil.copytree(src, dst)
        else:
            if manifest(dst) != LEGACY:
                raise ValueError("Local change during installation. Review the backup.")
            for rel in expected:
                path = dst / rel
                path.parent.mkdir(parents=True, exist_ok=True)
                with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as tmp:
                    tmp.write((src / rel).read_bytes())
                os.replace(tmp.name, path)
        if manifest(dst) != expected:
            raise ValueError(f"Verification failed: {dst}. Check partial installation.")
    print("Verified changes", len(plans))
    return len(plans)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--target", type=Path, required=True)
    parser.add_argument("--backup", type=Path, help="New ZIP for upgrading the original skunk-works only")
    parser.add_argument("--apply", action="store_true", help="Write changes after preflight")
    options = parser.parse_args()
    try:
        install(options.target, options.backup, options.apply)
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
