---
name: Preset - full
description: The `full` preset. Reference runtime. All hooks, MCP tool protocol, all signal sources, full trace visibility, subagent support. Claude Code is the reference runtime that realises this preset.
type: contract
version: 1.0
preset: full
capabilities:
  - all
declares: preset-full
tags:
  - type/contract
  - type/preset
  - scope/koine-os
  - scope/delivery
aliases:
  - full preset
---

# Preset: `full`

## Intent

The reference runtime. Every capability is available and no degradation is required. `full` is the preset by which other presets are measured: each capability a lower preset lacks is a capability the lower preset must degrade.

Claude Code is the primary realisation of `full` (see [../runtime-profiles/claude-code.md](../runtime-profiles/claude-code.md)).

## Default capability values

```yaml
preset: full
contract_version: "1.0"
capabilities:
  hooks:
    session_open: native
    session_close: native
    per_turn: native
    pre_tool_use: native
    pre_close: native
  tool_protocol: mcp
  signal_sources:
    cs1_explicit: yes
    cs2_inferred: yes
    cs3_environment: yes
    cs4_structured: yes
  trace_visibility: full
  subagent: yes
  t0_t1_injection: session-start-hook-composes-claude-md-prepend
```

## Justification per field

- **All hooks `native`.** The runtime fires lifecycle events as first-class; no approximation is needed.
- **`tool_protocol: mcp`.** Full Model Context Protocol server exposes retrieval, composition queries, and write-back routed through the composition layer.
- **All four signal sources available.** Explicit caller declaration, conversation inference, runtime environment, and structured state files are all reachable at resolution time.
- **`trace_visibility: full`.** Traces produced by `explain()` surface inline in the session; no filesystem round-trip is required for normal use.
- **`subagent: yes`.** Subagent spawn with full context isolation.
- **`t0_t1_injection: session-start-hook-composes-claude-md-prepend`.** Composition layer prepends a computed principle bundle at SessionStart. The bundle is derived at session open from T0 + resolved T1 + any T2/T3 warranted by the declared task kind.

## Degradation required

None. A `full`-preset runtime without degradation is the contract target.

## Test coverage expectations

Every capability in the test-criteria table in [../delivery-capability-schema.md](../delivery-capability-schema.md) must pass for a runtime declaring `preset: full`. Missing any capability escalates the runtime to either an `overrides:` declaration (and the matching degradation rule fires) or a preset downgrade.

## Known runtimes declaring this preset

- [../runtime-profiles/claude-code.md](../runtime-profiles/claude-code.md): Claude Code as primary reference runtime
- [../runtime-profiles/codex.md](../runtime-profiles/codex.md): Codex (inherits `full` with declared hook overrides)

## Related files

- [../delivery-capability-schema.md](../delivery-capability-schema.md): field definitions and enums
- [../graceful-degradation.md](../graceful-degradation.md): not applicable at this preset level; referenced for completeness
- [../versioning.md](../versioning.md): contract version negotiation
- [INDEX.md](INDEX.md): presets index
