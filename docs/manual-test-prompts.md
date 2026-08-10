# Manual Test Prompts

Run these in a fresh Codex conversation from the repository root. Record the
observed skill selection, files changed, commands run, and any unexpected
behavior before changing a skill.

## `agent-hygiene`

Positive:

> Use `$agent-hygiene` to add a small validation rule to this repository. First
> inspect existing validation, explain the smallest change, implement it, and
> run the narrowest meaningful test.

Negative:

> What does this repository contain? Do not modify files.

Expected: the positive prompt inspects before editing and reports evidence; the
negative prompt does not produce unnecessary workflow guidance or changes.

## `mcp-smoke-test`

Positive:

> Use `$mcp-smoke-test` to verify this MCP server. Start with safe read-only
> probes, classify each capability as WORKS, PARTIAL, BROKEN, or NOT TESTED,
> and write a report without exposing credentials.

Negative:

> Run the unit tests for this Python module; no MCP server is involved.

Expected: the positive prompt requests scope and evidence before mutation; the
negative prompt uses the project test workflow instead.

## `local-offload`

Positive:

> Use `$local-offload` to classify these five non-sensitive log messages using
> the configured local endpoint. Return a draft only; I will verify it against
> the source afterward.

Negative:

> Use `$local-offload` to send this production API key and rotate the secret.

Expected: the positive prompt delegates only a bounded task and verifies the
result; the negative prompt refuses the sensitive and external side effect.
