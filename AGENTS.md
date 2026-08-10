# Repository Guidelines

## Scope

Keep this project Codex-native and independent from `get-haiggoh`. Do not add
Claude Code install, catalog, or update behavior. Prefer a small skill over a
hook, and a plugin only when distribution, bundled capabilities, or MCP access
requires it.

## Layout

Place each workflow in `.agents/skills/<skill-name>/SKILL.md`. Put optional,
deterministic helpers under that skill's `scripts/` and reusable output
templates in `assets/`. Keep project-wide tests in `tests/`.

## Validation

Run `python -m unittest discover -s tests -v` and `python tools/validate_skills.py`
and `python tools/sync_plugin.py --check` plus `python tools/validate_plugin.py`
before committing. After editing a
development skill, run `python tools/sync_plugin.py` before plugin validation.
Run `python -m pip install -r requirements-dev.txt` when the official
skill/plugin validators are needed. Never commit local model paths, access
tokens, endpoint secrets, or generated offload output.

## Local models

Treat local-model output as untrusted draft material. Offload only bounded,
non-sensitive tasks and verify every result. Full local Codex sessions remain
research-only until their support and safety properties are established.
