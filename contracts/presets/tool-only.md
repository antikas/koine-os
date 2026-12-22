---
name: Preset - tool-only
description: The `tool-only` preset. Claude Desktop, Antigravity, and similar hosts. MCP tool protocol, session-start hook only, CS-1/CS-2/CS-4 available, CS-3 unavailable. No per-turn, no pre-tool-use, no subagent.
type: contract
version: 1.0
preset: tool-only
capabilities:
  - mcp
  - session-open-only
  - trace-filesystem
declares: preset-tool-only
tags:
  - type/contract
  - type/preset
  - scope/koine-os
  - scope/delivery
aliases:
  - tool-only preset
---

# Preset: `tool-only`

## Intent

Desktop chat hosts and tool-driven runtimes (such as Claude Desktop and Antigravity) that expose the MCP tool protocol but limited lifecycle hooks. The runtime runs tools through MCP, supports a session-start hook (so T0/T1 bundles can load on open), and declares no per-turn event, no pre-tool-use interception, and no subagent support.

Suited for stand-alone assistant workflows where composition's role is primarily retrieval and session-open bundle delivery; closure-gate work runs through explicit skill invocation.

## Default capability values

```yaml
preset: tool-only
contract_version: "1.0"
capabilities:
  hooks:
    session_open: native
    session_close: none
    per_turn: none
    pre_tool_use: none
    pre_close: none
  tool_protocol: mcp
  signal_sources:
    cs1_explicit: yes
    cs2_inferred: yes
    cs3_environment: no
    cs4_structured: yes
  trace_visibility: none
  subagent: no
  t0_t1_injection: session-start-hook-composes-claude-md-prepend
```

## Justification per field

- **`session_open: native`.** Desktop hosts typically expose a session-start hook; the composition layer delivers the T0/T1 bundle here.
- **`session_close: none`.** No native shutdown hook. Closure gates fire only through explicit close-skill invocation.
- **`pre_close: none`.** No native pre-close hook. Pre-close principles fire as advisory context at `session_open`, with no close gate.
- **`per_turn: none`, `pre_tool_use: none`.** No per-turn or pre-tool events. Principles with these `fires_at` values degrade per [../graceful-degradation.md](../graceful-degradation.md).
- **`tool_protocol: mcp`.** Full MCP server supported. Retrieval and composition queries route through MCP.
- **`cs3_environment: no`.** Desktop hosts typically run in a stateless shell; no cwd, no git, no open-file context. Composition falls back to CS-1/CS-2/CS-4.
- **`trace_visibility: none`.** Desktop hosts do not render arbitrary tool traces inline. Traces write to filesystem; caller reads the trace file directly via skill invocation.
- **`subagent: no`.** No subagent isolation available.
- **`t0_t1_injection: session-start-hook-composes-claude-md-prepend`.** Same mechanism as `full` preset; the session-start hook is the bundle delivery point.

## Degradation required

- `per_turn` principles fire at `session_open` only, as advisory context.
- `pre_tool_use` principles are advisory only and cannot block; violations are caught at closure-gate skill invocation.
- `pre_close` principles fire as advisory context at `session_open` with no close gate; close-gate reviewer chains (`session_close: none`) fire only on explicit close-skill invocation (for example, a `/close-session` skill).
- `cs3_environment: no`: CS-3 environment signal is not available; composition resolver falls back to CS-1 + CS-2 + CS-4 combined.
- `explain()` traces write to filesystem; caller inspects via dedicated skill.

## Known runtimes declaring this preset

- [../runtime-profiles/claude-desktop.md](../runtime-profiles/claude-desktop.md): Claude Desktop application
- [../runtime-profiles/antigravity.md](../runtime-profiles/antigravity.md): Antigravity (`antigravity` desktop app and `antigravity-cli` CLI descriptors)

## Related files

- [../delivery-capability-schema.md](../delivery-capability-schema.md): field definitions and enums
- [../graceful-degradation.md](../graceful-degradation.md): degradation rules
- [../versioning.md](../versioning.md): contract version negotiation
- [INDEX.md](INDEX.md): presets index
