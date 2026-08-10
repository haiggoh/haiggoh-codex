#!/usr/bin/env python3
"""Dependency-free validation for the local haiggoh-codex plugin bundle."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path


SEMVER_RE = re.compile(r"^\d+\.\d+\.\d+$")


def validate(root: Path) -> list[str]:
    errors: list[str] = []
    plugin_root = root / "plugins" / "haiggoh-codex"
    manifest_path = plugin_root / ".codex-plugin" / "plugin.json"
    marketplace_path = root / ".agents" / "plugins" / "marketplace.json"
    if not manifest_path.is_file():
        return [f"missing plugin manifest: {manifest_path}"]
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as error:
        return [f"invalid plugin JSON: {error}"]
    for key in ("name", "version", "description", "author", "skills", "interface"):
        if key not in manifest:
            errors.append(f"manifest missing {key}")
    if manifest.get("name") != "haiggoh-codex":
        errors.append("manifest name must be haiggoh-codex")
    if not SEMVER_RE.fullmatch(str(manifest.get("version", ""))):
        errors.append("manifest version must be strict semver")
    if not isinstance(manifest.get("author", {}).get("name"), str):
        errors.append("manifest author.name is required")
    interface = manifest.get("interface", {})
    for key in ("displayName", "shortDescription", "longDescription", "developerName", "category"):
        if key not in interface:
            errors.append(f"manifest interface missing {key}")
    if manifest.get("skills") != "./skills/":
        errors.append("manifest skills must point to ./skills/")
    if not (plugin_root / "skills").is_dir():
        errors.append("plugin skills directory is missing")
    if not marketplace_path.is_file():
        errors.append(f"missing marketplace manifest: {marketplace_path}")
    else:
        marketplace = json.loads(marketplace_path.read_text(encoding="utf-8"))
        entries = [entry for entry in marketplace.get("plugins", []) if entry.get("name") == "haiggoh-codex"]
        if len(entries) != 1:
            errors.append("marketplace must contain exactly one haiggoh-codex entry")
        elif entries[0].get("source", {}).get("path") != "./plugins/haiggoh-codex":
            errors.append("marketplace source path is incorrect")
    return errors


def main() -> int:
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(".")
    errors = validate(root.resolve())
    if errors:
        for error in errors:
            print(f"FAIL: {error}")
        return 1
    print("OK: plugin manifest and marketplace entry are valid")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
