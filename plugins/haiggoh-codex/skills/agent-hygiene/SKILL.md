---
name: agent-hygiene
description: Plan or implement software changes with measured discovery, visible and reversible edits, and evidence-based validation. Use for feature work, automation, configuration, refactors, code review follow-up, or delegation where existing mechanisms, scope, and safe completion need checking. Do not use for a simple factual answer that does not change files or systems.
---

# Agent Hygiene

1. Inspect the relevant repository, configuration, and existing workflow before
   proposing or creating a new mechanism. State any material assumption.
2. Define the smallest useful outcome and identify the real trigger that makes
   it relevant. Reuse an existing capability when it already satisfies the
   need.
3. Keep changes observable and reversible. Prefer files and configuration that
   users can inspect over hidden state, silent mutation, or UI-deceptive
   workarounds.
4. Separate diagnosis from repair when the cause is uncertain. Preserve
   unrelated work in a dirty tree.
5. Before delegating material work, provide the subagent with objective, scope,
   relevant constraints, acceptance criteria, and the files it must respect.
6. Validate the actual outcome with the narrowest meaningful check: tests,
   logs, a diff review, or an observable external result. Report what ran and
   what remains unverified.

Do not invent automation merely to demonstrate automation. Treat secrets,
credentials, destructive operations, and external side effects as explicit
boundaries requiring appropriate confirmation.
