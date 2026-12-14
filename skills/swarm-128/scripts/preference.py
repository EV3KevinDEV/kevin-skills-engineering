"""Preview or explicitly toggle the managed global swarm preference."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import stat
import tempfile

START = "<!-- codex-swarm:begin -->"
END = "<!-- codex-swarm:end -->"
RULE = (
    "Proactively use up to 128 parallel subagents when independent work can finish "
    "faster without sacrificing quality, within the available capacity, permissions "
    "and user budget. Do not wait for a separate delegation request when permitted. "
    "Give each worker a distinct scope. The lead integrates and verifies the result."
)


def home_path(explicit=None):
    configured = explicit or os.environ.get("CODEX_HOME")
    home = Path(configured).expanduser() if configured else Path.home() / ".codex"
    if not home.is_absolute():
        raise ValueError("Verify an absolute Codex home first.")
    return home.resolve()


def read_regular(path):
    try:
        info = path.lstat()
    except FileNotFoundError:
        return None
    if (not stat.S_ISREG(info.st_mode) or info.st_nlink != 1 or
            getattr(info, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT):
        raise ValueError("Review linked or special instructions manually.")
    raw = path.read_bytes()
    if b"\0" in raw:
        raise ValueError("Expected UTF-8 Markdown.")
    raw.decode("utf-8-sig")
    return raw


def select(home):
    for name in ("AGENTS.override.md", "AGENTS.md"):
        path = home / name
        data = read_regular(path)
        if data is not None and data.decode("utf-8-sig").strip():
            return path, data
    return path, data


def change(raw, remove):
    data = raw or b""
    text = data.decode("utf-8")
    present = START in text or END in text
    newline = "\r\n" if "\r\n" in text else "\n"
    block = newline.join([START, RULE, END, ""])
    if present:
        if text.count(START) != 1 or text.count(END) != 1 or block not in text:
            raise ValueError("Managed text has changed. Review it manually.")
        if not remove:
            return data
        before, after = text.split(block)
        if before and not before.endswith(newline * 2):
            raise ValueError("Managed boundary has changed. Review it manually.")
        original = before.removesuffix(newline * 2)
        if (original.lstrip("\ufeff") and after and not original.endswith(("\r", "\n"))
                and not after.startswith(("\r", "\n"))):
            original += newline
        return (original + after).encode("utf-8")
    if remove or RULE in text:
        return data
    return data + ((newline * 2 if data else "") + block).encode("utf-8")


def update(home, remove=False, apply=None):
    path, original = select(home)
    new = change(original, remove)
    action = "remove" if remove else "append"
    fingerprint = hashlib.sha256(
        str(path).encode() + b"\0" + action.encode() + b"\0" +
        (b"missing" if original is None else b"present" + original) + b"\0" + new
    ).hexdigest()
    if apply is not None and apply != fingerprint:
        raise ValueError("Preview changed or mismatched. Preview again.")
    if new == (original or b""):
        return {"path": str(path), "status": "unchanged"}
    result = {"path": str(path), "action": action, "rule": RULE,
              "fingerprint": fingerprint, "status": "preview"}
    if apply is None:
        return result
    home.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=home) as folder:
        staged = Path(folder) / "instructions"
        staged.write_bytes(new)
        if select(home) != (path, original):
            raise ValueError("Instruction source changed. Preview again.")
        if original is None:
            with path.open("xb") as fresh:
                fresh.write(new)
        else:
            mode = path.stat().st_mode
            if not mode & stat.S_IWUSR:
                raise ValueError("Read-only instructions. Review manually.")
            staged.chmod(stat.S_IMODE(mode))
            os.replace(staged, path)
    if read_regular(path) != new:
        raise ValueError("Could not verify the updated file.")
    result["status"] = "applied"
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--home", help="Verified absolute Codex home")
    parser.add_argument("--remove", action="store_true", help="Preview removing the managed text")
    parser.add_argument("--apply", metavar="FINGERPRINT", help="Apply exactly the reviewed preview")
    options = parser.parse_args()
    try:
        print(json.dumps(update(home_path(options.home), options.remove, options.apply), indent=2))
    except (ValueError, OSError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
