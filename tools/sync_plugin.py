#!/usr/bin/env python3
"""Copy validated repository-local skills into the publishable plugin bundle."""

from __future__ import annotations

import argparse
import filecmp
import shutil
from pathlib import Path


def sync(root: Path) -> list[str]:
    source_root = root / ".agents" / "skills"
    package_root = root / "plugins" / "haiggoh-codex" / "skills"
    if not source_root.is_dir():
        return [f"missing source skills directory: {source_root}"]
    if not package_root.is_dir():
        return [f"missing plugin skills directory: {package_root}"]
    for source in source_root.iterdir():
        if source.is_dir():
            shutil.copytree(source, package_root / source.name, dirs_exist_ok=True)
    return []


def package_matches(root: Path) -> list[str]:
    source_root = root / ".agents" / "skills"
    package_root = root / "plugins" / "haiggoh-codex" / "skills"
    errors: list[str] = []
    for source in sorted(source_root.iterdir()):
        if not source.is_dir():
            continue
        package = package_root / source.name
        if not package.is_dir():
            errors.append(f"missing packaged skill: {source.name}")
            continue
        comparison = filecmp.dircmp(source, package)
        if comparison.left_only or comparison.right_only or comparison.diff_files or comparison.funny_files:
            errors.append(f"packaged skill differs: {source.name}")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."))
    parser.add_argument("--check", action="store_true", help="Check parity without copying files.")
    args = parser.parse_args()
    root = args.root.resolve()
    if not args.check:
        errors = sync(root)
        if errors:
            for error in errors:
                print(f"FAIL: {error}")
            return 1
    errors = package_matches(root)
    if errors:
        for error in errors:
            print(f"FAIL: {error}")
        return 1
    print("OK: packaged skills match repository-local skills")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
