# First Release Checklist

## Scope and safety

- [ ] `get-haiggoh` remains Claude Code-only and is not changed.
- [ ] No Claude plugin manifests, install commands, or host-specific hooks are
      copied into this project.
- [ ] Full local Codex sessions remain documented as research-only.
- [ ] Local configuration, endpoint keys, model paths, and generated output are
      excluded from Git.

## Skill quality

- [ ] Each skill has complete `name` and `description` metadata.
- [ ] Each skill has a positive and negative manual test prompt.
- [ ] Trigger descriptions are specific enough for implicit selection and do
      not claim capabilities the skill does not provide.
- [ ] Skills use the lowest-profile mechanism that satisfies the workflow.

## Validation

- [ ] `python -m unittest discover -s tests -v` passes.
- [ ] `python tools/validate_skills.py` passes without external dependencies.
- [ ] `python tools/sync_plugin.py --check` passes.
- [ ] `python tools/validate_plugin.py` passes.
- [ ] `python -m pip install -r requirements-dev.txt` has been run when using
      the official skill/plugin validators.
- [ ] `python -m py_compile .agents/skills/local-offload/scripts/dispatch_local.py`
      passes.
- [ ] All skills pass `quick_validate.py` in an environment with its YAML
      dependency installed.
- [ ] Local-offload dry run shows the intended endpoint and payload without
      making a network request.
- [ ] MCP reports contain evidence, limitations, and cleanup status.

## Distribution decision

- [ ] Test the skills from a clean clone in a fresh Codex conversation.
- [ ] Decide whether any stable capability merits plugin packaging.
- [ ] If packaging, create a local marketplace entry and test installation
      before publishing.
