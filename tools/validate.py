"""Validate package structure, local links, metadata, fixture mapping and offline tools."""
import argparse
import importlib.util
import json
import os
import re
import subprocess
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
DEFAULT = Path(os.getenv("CODEX_HOME", Path.home() / ".codex")) / "skills/.system/skill-creator/scripts/quick_validate.py"


def check(condition, message):
    if not condition:
        raise ValueError(message)


def validator(path):
    check(path.is_file(), f"Pass --validator with your skill-creator quick_validate.py path. Missing {path}")
    spec = importlib.util.spec_from_file_location("creator_validator", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.validate_skill


def inspect_package(folder, validate, count):
    ok, detail = validate(folder)
    check(ok, f"{folder.name}: {detail}")
    entry = (folder / "SKILL.md").read_text(encoding="utf-8")
    data = yaml.safe_load(entry.split("---\n", 2)[1])
    name = folder.name
    check(data["name"] == name and data["description"].strip(), f"Discovery metadata: {name}")
    iface = yaml.safe_load((folder / "agents/openai.yaml").read_text(encoding="utf-8"))["interface"]
    check(25 <= len(iface["short_description"]) <= 64 and iface["display_name"], f"Interface: {name}")
    check(re.search(r"\$" + re.escape(name) + r"(?![\w-])", iface["default_prompt"]), f"Prompt: {name}")
    seen = set()
    pending = [folder / "SKILL.md"]
    while pending:
        file = pending.pop().resolve()
        check(file.is_relative_to(folder) and file.is_file(), f"Broken or external package path: {file}")
        if file in seen:
            continue
        seen.add(file)
        if file.suffix == ".md":
            for link in re.findall(r"\]\(([^)\n]+)\)", file.read_text(encoding="utf-8")):
                if not link.startswith(("https://", "http://", "#")):
                    pending.append(file.parent / link.split("#")[0])
    resources = {p for sub in ("references", "scripts") for p in (folder / sub).rglob("*")
                 if p.is_file() and "__pycache__" not in p.parts}
    check(resources <= seen, f"Unreachable resources in {name}: {resources - seen}")
    return count(name + "\n" + data["description"]), count(entry), sum(
        count(p.read_text(encoding="utf-8")) for p in resources if p.suffix == ".md")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--validator", type=Path, default=DEFAULT)
    parser.add_argument("--tokens", action="store_true", help="Measure normalized text with tiktoken o200k_base")
    args = parser.parse_args()
    validate = validator(args.validator)
    if args.tokens:
        import tiktoken
        encoding = tiktoken.get_encoding("o200k_base")
        count = lambda text: len(encoding.encode(text))
    else:
        count = lambda text: len(text.encode("utf-8"))
    folders = sorted(p for p in (ROOT / "skills").iterdir() if p.is_dir())
    prompts = json.loads((ROOT / "evaluations/benchmarks/prompts.json").read_text(encoding="utf-8"))
    check({p.name for p in folders} == {task["skill"] for task in prompts}, "Missing or stale benchmark mapping")
    check(len(prompts) == len({task["id"] for task in prompts}), "Duplicate development ID")
    seen = set()
    metrics = {}
    for folder in folders:
        metrics[folder.name] = inspect_package(folder, validate, count)
        description = yaml.safe_load((folder / "SKILL.md").read_text(encoding="utf-8").split("---\n", 2)[1])["description"]
        check(description not in seen, f"Duplicate description: {folder.name}")
        seen.add(description)
    print("skill-creator, metadata, local links and development mapping passed:", len(folders))
    print("Units:", "o200k_base" if args.tokens else "UTF-8 bytes", "(LF normalized)")
    print("Package | discovery (name + newline + description) | entry incl. frontmatter | optional Markdown")
    for name, row in metrics.items():
        print(name, *row, sep=" | ")
    print("Total", *map(sum, zip(*metrics.values())), sep=" | ", flush=True)
    subprocess.run([sys.executable, "-B", "-m", "unittest", "discover", "-s",
                    "evaluations/regression", "-v"], cwd=ROOT, check=True)


if __name__ == "__main__":
    main()
