#!/usr/bin/env python3
"""Check that the agent adapters in this repository are well formed.

Usage: python tools/check_adapters.py

For the OpenCode adapter it tests the documented discovery rules:
  - the skill is a folder holding a file named exactly SKILL.md,
  - the folder name is a lowercase kebab-case ID of 1 to 64 characters,
  - the front matter has a description (a skill without one is not advertised),
  - every relative path in the skill resolves to a real file or folder when
    read from the folder that holds SKILL.md.

For the Kiro adapter it checks the steering file's front matter.

It does not start OpenCode or Kiro. It tests the files only.
Exit code 1 if any check fails.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ID_PATTERN = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
REL_PATH = re.compile(r"`((?:\.\./)+[^`\s<>]+)`")


def front_matter(text: str) -> dict:
    m = re.match(r"^---\n(.*?)\n---\n", text.replace("\r\n", "\n"), re.S)
    if not m:
        return {}
    fields = {}
    for line in m.group(1).split("\n"):
        if ":" in line and not line.startswith((" ", "\t")):
            key, _, value = line.partition(":")
            fields[key.strip()] = value.strip()
    return fields


def check_opencode(problems: list, notes: list):
    source = ROOT / "adapters" / "opencode"
    skills = sorted(p.parent for p in source.rglob("SKILL.md"))
    if not skills:
        problems.append("OpenCode: no SKILL.md found under adapters/opencode")
        return
    for skill_dir in skills:
        rel = skill_dir.relative_to(ROOT)
        skill_id = skill_dir.name
        if not (1 <= len(skill_id) <= 64 and ID_PATTERN.match(skill_id)):
            problems.append(f"OpenCode: {rel}: ID '{skill_id}' is not lowercase kebab-case of 1 to 64 characters")
        text = (skill_dir / "SKILL.md").read_text(encoding="utf-8")
        fm = front_matter(text)
        if not fm.get("description"):
            problems.append(f"OpenCode: {rel}: front matter has no description, so the skill would not be advertised")
        paths = REL_PATH.findall(text)
        if not paths:
            problems.append(f"OpenCode: {rel}: no relative paths to the repository found")
        for rp in paths:
            target = (skill_dir / rp).resolve()
            if not target.exists():
                problems.append(f"OpenCode: {rel}: path {rp} does not resolve (looked for {target})")
        notes.append(f"OpenCode skill '{skill_id}' ({rel}): {len(paths)} relative paths checked")
    # the source folder named in the example config must contain the skill
    example = source / "opencode.example.json"
    if example.is_file():
        data = example.read_text(encoding="utf-8")
        if "./.lcars/adapters/opencode" not in data:
            problems.append("OpenCode: opencode.example.json does not point at ./.lcars/adapters/opencode")
    else:
        problems.append("OpenCode: adapters/opencode/opencode.example.json is missing")


def check_kiro(problems: list, notes: list):
    f = ROOT / "adapters" / "kiro" / "lcars-design.md"
    if not f.is_file():
        problems.append("Kiro: adapters/kiro/lcars-design.md is missing")
        return
    fm = front_matter(f.read_text(encoding="utf-8"))
    for key in ("inclusion", "name", "description"):
        if not fm.get(key):
            problems.append(f"Kiro: front matter is missing '{key}'")
    notes.append("Kiro steering file: front matter checked")


def main() -> int:
    problems, notes = [], []
    check_opencode(problems, notes)
    check_kiro(problems, notes)
    for n in notes:
        print("ok  ", n)
    for p in problems:
        print("FAIL", p)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
