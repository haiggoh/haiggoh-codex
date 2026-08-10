# Upstream Review Process

`haiggoh-codex` is an independent Codex project. The Claude Code repositories
below remain authoritative for their own development, but they are useful
signals for future Codex adaptations:

- [get-haiggoh](https://github.com/haiggoh/get-haiggoh) — Claude-only catalog;
  review for ecosystem changes, never for Codex installation behavior.
- [no-hidden-changes](https://github.com/haiggoh/no-hidden-changes)
- [measure-twice](https://github.com/haiggoh/measure-twice)
- [brief-agents](https://github.com/haiggoh/brief-agents)
- [mcp-smoke-test](https://github.com/haiggoh/mcp-smoke-test)
- [waypoints](https://github.com/haiggoh/waypoints)
- [resume-interrupted](https://github.com/haiggoh/resume-interrupted)
- [audit-loose-ends](https://github.com/haiggoh/audit-loose-ends)
- [local-agents](https://github.com/haiggoh/local-agents)

## Review checklist

At a sensible interval—typically before a Codex release or after a notable
upstream release:

1. Read each relevant upstream `CHANGELOG.md`, release page, and README change.
2. Record only changes that may affect a Codex workflow, trigger, safety rule,
   or reusable helper.
3. For each candidate, decide: **adopt**, **adapt later**, **already covered**,
   or **not applicable**. Include the reasoning and the source release.
4. If adopting, write a Codex-specific test or manual acceptance prompt before
   changing the skill.
5. Update the relevant skill and this review record. Do not copy Claude
   manifests, install commands, hooks, or host-specific assumptions blindly.

## Review record

| Date | Upstream release/change | Candidate | Decision | Follow-up |
|---|---|---|---|---|
| 2026-08-11 | Initial baseline review | Existing first-release concepts | Adopted selectively | See `PROJECT_PLAN.md` |
