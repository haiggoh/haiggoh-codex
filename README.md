# haiggoh-codex

Codex-native, low-profile workflows inspired by haiggoh's Claude Code work.
This project is independent from `get-haiggoh`: it neither modifies nor
distributes Claude Code plugins.

## Included skills

- **agent-hygiene** — make measured, visible, reversible changes.
- **mcp-smoke-test** — onboard an MCP server with observable evidence.
- **local-offload** — delegate bounded, low-risk work to a local model while
  keeping Codex as the primary orchestrator.

Codex discovers these repository-local skills in `.agents/skills`. Invoke one
explicitly with `$agent-hygiene`, `$mcp-smoke-test`, or `$local-offload`.

The publishable bundle is under `plugins/haiggoh-codex/`, with a repo-local
marketplace entry at `.agents/plugins/marketplace.json`.

## Local-offload helper

The helper targets an OpenAI-compatible local endpoint; it does not replace the
model running Codex.

```powershell
$env:LOCAL_OFFLOAD_BASE_URL = 'http://127.0.0.1:8000'
python .agents/skills/local-offload/scripts/dispatch_local.py `
  --model local-operator --prompt 'Summarize these test failures.'
```

Use only non-sensitive, bounded tasks and verify results against source files,
tests, or other authoritative evidence before applying them.

## Validation

```powershell
python -m pip install -r requirements-dev.txt
python -m unittest discover -s tests -v
python tools/validate_skills.py
python tools/sync_plugin.py --check
python tools/validate_plugin.py
python C:\Users\brant\.codex\skills\.system\skill-creator\scripts\quick_validate.py .agents\skills\agent-hygiene
python C:\Users\brant\.codex\skills\.system\skill-creator\scripts\quick_validate.py .agents\skills\mcp-smoke-test
python C:\Users\brant\.codex\skills\.system\skill-creator\scripts\quick_validate.py .agents\skills\local-offload
```

See [PROJECT_PLAN.md](PROJECT_PLAN.md) for scope decisions and the deferred
full-local-session feasibility research. See [docs/upstream-review.md](docs/upstream-review.md)
for the periodic changelog review process. Use [docs/manual-test-prompts.md](docs/manual-test-prompts.md)
and [docs/release-checklist.md](docs/release-checklist.md) before packaging.
