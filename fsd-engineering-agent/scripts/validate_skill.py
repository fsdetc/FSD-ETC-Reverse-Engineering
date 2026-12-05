#!/usr/bin/env python3
"""Standalone checker for this skill's packaging (stdlib only).

Usage: python validate_skill.py [path-to-skill-folder]   (default: parent of this script)
Checks: SKILL.md exists, frontmatter has name + single-line description,
name matches folder, size is sane, and every relative path mentioned in
backticks actually exists.
"""
import re
import sys
from pathlib import Path


def main() -> int:
    root = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent
    errors, warns = [], []
    skill = root / "SKILL.md"
    if not skill.is_file():
        print("FAIL: SKILL.md not found (name must be exactly SKILL.md)")
        return 1
    text = skill.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        print("FAIL: YAML frontmatter missing or malformed")
        return 1
    fm = {}
    for line in m.group(1).split("\n"):
        if ":" in line and not line.startswith(" "):
            k, v = line.split(":", 1)
            fm[k.strip()] = v.strip()
    for key in ("name", "description"):
        if not fm.get(key):
            errors.append(f"frontmatter '{key}' missing or empty (must be on a single line)")
    name = fm.get("name", "")
    if name and not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name):
        errors.append("name should be lowercase letters, digits and hyphens")
    if name and name != root.name:
        warns.append(f"folder name '{root.name}' differs from skill name '{name}'")
    desc = fm.get("description", "")
    if len(desc) > 1000:
        errors.append(f"description is {len(desc)} chars; keep it short")
    elif len(desc) > 500:
        warns.append(f"description is {len(desc)} chars; shorter is safer")
    lines = text.count("\n") + 1
    if lines > 500:
        warns.append(f"SKILL.md has {lines} lines; consider moving detail to references/")
    for rel in sorted(set(re.findall(r"`((?:references|scripts|examples|assets)/[^`\s]*)`", text))):
        target = rel.split(" ")[0]
        if "<" in target:
            continue
        if not (root / target).exists():
            errors.append(f"referenced path not found: {target}")
    for w in warns:
        print("WARN  " + w)
    for e in errors:
        print("FAIL  " + e)
    if not errors:
        print(f"PASS  skill '{name}' looks valid ({lines} lines, description {len(desc)} chars)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
