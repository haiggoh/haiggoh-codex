---
name: local-offload
description: Delegate a bounded, non-sensitive, low-risk subtask from Codex to a locally hosted OpenAI-compatible language model, then verify and integrate the result. Use for summaries, classification, mechanical transformations, first-pass reviews, or independent drafts when a local endpoint is already configured. Do not use to replace the Codex session model, handle secrets, make external changes, or delegate high-stakes reasoning without independent verification.
---

# Local Offload

Keep Codex responsible for task selection, supervision, verification, and final
integration. A local model produces untrusted draft material, not authority.

1. Offload only a self-contained task with a clear expected artifact and no
   credentials, private data, production writes, or destructive action.
2. Choose a local role/model suited to the task. Keep the prompt small and
   provide only necessary project context.
3. Confirm the local endpoint is intentional and reachable. Set
   `LOCAL_OFFLOAD_BASE_URL`; set `LOCAL_OFFLOAD_API_KEY` only when the endpoint
   requires it.
4. Dispatch with the bundled helper:

   ```powershell
   python .agents/skills/local-offload/scripts/dispatch_local.py `
     --model local-operator --prompt 'Classify these errors by likely cause.'
   ```

   Add `--system` for a short task-specific role instruction, `--prompt-file`
   for an existing text file, and `--output result.txt` to retain a draft.
5. Verify the response against source files, tests, commands, or authoritative
   documentation before using it. Correct or discard unsupported claims.

Do not attempt to route an entire Codex session through a local model. That
future capability is explicitly deferred until its support, safety, transcript,
tool-call, and upgrade behavior are researched and documented.
