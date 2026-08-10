# haiggoh-codex — Project Plan

## Purpose

Build a small, Codex-native collection of reusable skills, selective lifecycle
hooks, and publishable plugins. It will adapt the useful ideas behind haiggoh's
Claude Code projects without coupling the two ecosystems or duplicating every
plugin.

## Firm Boundaries

- `get-haiggoh` remains Claude Code-only. It must not list, install, update, or
  otherwise manage Codex packages.
- `haiggoh-codex` is a separate project, repository, release stream, and
  distribution surface.
- Reuse concepts and portable scripts deliberately; do not create mechanical
  Claude-plugin clones.
- Prefer the lowest-profile implementation that solves the problem:
  `AGENTS.md` or a skill first, a hook only for genuine lifecycle automation,
  and a plugin only for distribution, bundled capabilities, or MCP access.

## First Release

Start as a repository-local collection under `.agents/skills/`, with simple
scripts only where instructions cannot perform the work reliably. The initial
set is:

1. **agent-hygiene** — behaviour drawn from `no-hidden-changes`,
   `measure-twice`, and the non-automation parts of `brief-agents`.
2. **mcp-smoke-test** — a Codex-specific MCP onboarding, evidence, and
   capability-probing workflow.
3. **local-offload** — a skill and helper interface for dispatching bounded,
   private, low-risk work to a locally hosted model; Codex remains the primary
   orchestrator and must verify every returned result.

Each skill needs a precise `description` with clear trigger and non-trigger
conditions, a small `SKILL.md`, and representative manual test prompts.

## Hooks and Plugins

Defer hooks until a workflow demonstrably needs automatic timing. Likely later
candidates are session continuity (`waypoints`, `resume-interrupted`,
`audit-loose-ends`) and subagent briefing. Hooks must be transparent, scoped,
and safe to disable.

Create a publishable Codex plugin only after a skill is stable and independently
useful. A plugin may bundle related skills, hooks, and an MCP server. Maintain a
local marketplace entry for development and test in a fresh Codex conversation
before any publication.

The v1 bundle now lives at `plugins/haiggoh-codex/` and is generated from the
validated repository-local skills. Keep the root `.agents/skills/` copies as the
development surface; update the packaged copies whenever a skill changes, then
run both the skill and plugin validators.

## Upstream Review Cadence

The original Claude Code plugins remain independently developed. Periodically
review their changelogs and release notes for new capabilities worth adapting.
Treat each candidate as a new design decision: confirm that it fits Codex, has a
real use case, and can follow the lowest-profile implementation rule. Never
automatically sync, fork, or modify the Claude repositories as part of this
review.

## Deferred Research: Full Local Codex Sessions

**Status: intentionally out of scope for the first release.** Investigate later
whether Codex supports a reliable, documented way to run an entire Codex session
against a local model or custom endpoint. This is not assumed to be feasible.
The research must establish supported configuration, tool-call compatibility,
permissions and safety behaviour, transcript/history behaviour, performance,
and an upgrade-safe test matrix. Do not emulate Claude Code's spoofed-model or
direct-routing approach unless Codex support is verified.

## Completion Criteria

First release is ready when all three initial skills work from a clean clone,
their optional local configuration is ignored by Git, tests or repeatable manual
checks pass, and documentation explains installation, invocation, and safe
removal. Only then decide whether any capability merits plugin packaging or
publication.
