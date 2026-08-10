#!/usr/bin/env python3
"""Dependency-free structural validation for repository-local Codex skills."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path


NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
FRONTMATTER_RE = re.compile(
    r"\A---\r?\nname: (?P<name>[^\r\n]+)\r?\ndescription: (?P<description>[^\r\n]+)\r?\n---\r?\n"
)


def validate_skill(skill_dir: Path) -> list[str]:
    errors: list[str] = []
    name = skill_dir.name
    if not NAME_RE.fullmatch(name):
        errors.append(f"{skill_dir}: directory name must be lowercase kebab-case")
    skill_file = skill_dir / "SKILL.md"
    if not skill_file.is_file():
        return [f"{skill_dir}: missing SKILL.md"]
    text = skill_file.read_text(encoding="utf-8")
    match = FRONTMATTER_RE.match(text)
    if not match:
        errors.append(f"{skill_file}: invalid frontmatter; name and description are required")
    else:
        if match.group("name") != name:
            errors.append(f"{skill_file}: frontmatter name does not match directory")
        if len(match.group("description")) < 40:
            errors.append(f"{skill_file}: description is too short to trigger reliably")
    if "TODO" in text:
        errors.append(f"{skill_file}: contains TODO placeholder text")
    metadata = skill_dir / "agents" / "openai.yaml"
    if not metadata.is_file():
        errors.append(f"{skill_dir}: missing agents/openai.yaml")
    else:
        metadata_text = metadata.read_text(encoding="utf-8")
        for key in ("display_name:", "short_description:", "default_prompt:"):
            if key not in metadata_text:
                errors.append(f"{metadata}: missing {key}")
        if f"${name}" not in metadata_text:
            errors.append(f"{metadata}: default_prompt does not mention ${name}")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", nargs="?", type=Path, default=Path(".agents/skills"))
    args = parser.parse_args()
    if not args.root.is_dir():
        print(f"error: skills directory not found: {args.root}", file=sys.stderr)
        return 2
    skill_dirs = sorted(path for path in args.root.iterdir() if path.is_dir() and not path.name.startswith("."))
    if not skill_dirs:
        print(f"error: no skills found in {args.root}", file=sys.stderr)
        return 2
    errors = [error for skill_dir in skill_dirs for error in validate_skill(skill_dir)]
    if errors:
        for error in errors:
            print(f"FAIL: {error}")
        return 1
    print(f"OK: validated {len(skill_dirs)} skill(s) in {args.root}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
