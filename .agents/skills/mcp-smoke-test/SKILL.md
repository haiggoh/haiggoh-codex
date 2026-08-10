---
name: mcp-smoke-test
description: Onboard, verify, or document an MCP server that connects to an external application or service. Use when configuring a new MCP integration, investigating whether its tools actually work, probing supported operations, or producing an evidence-based capabilities guide. Do not use for a general code test that does not involve an MCP server.
---

# MCP Smoke Test

1. Establish the target, account/environment, authentication state, permitted
   scope, and whether the test may change external data. Never place credentials
   in reports or test fixtures.
2. Inspect the advertised tools and required prerequisites. Record the server
   version, connection method, and configuration location without copying
   secrets.
3. Run the least-invasive probe first: list, get-status, or read a known safe
   object. Capture the request, observable response, and any external state
   that confirms it.
4. Test each important capability with an assertion that could fail. When a
   write is necessary, use an explicitly approved disposable target and verify
   both the created state and cleanup.
5. Classify capabilities as **WORKS**, **PARTIAL**, **BROKEN**, or **NOT
   TESTED**. Do not call a tool working merely because it returned no error.
6. Create a concise capabilities report from
   `assets/mcp-capability-report.md`. Include prerequisites, repeatable steps,
   evidence, limitations, and safe next actions.

Stop and request direction when a test would access production data, send a
message, incur material cost, or make an irreversible change.
