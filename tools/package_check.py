"""Check the relative Markdown resource links used by this library."""
import re


def check(condition, message):
    if not condition:
        raise ValueError(message)


def package_resources(folder):
    folder = folder.resolve()
    name = folder.name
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
    return resources
