---
name: Runtime profile - Codex
description: Codex capability and inheritance profile for Koine-OS. Inherits from the `full` preset with declared overrides for `per_turn`, `pre_close`, and `t0_t1_injection`.
type: contract
version: 1.0
runtime: codex
preset: full
capabilities:
  - runtime-instruction-inheritance
  - mcp
  - environment-signals
  - subagents
degradation_rules:
  - Because per_turn and pre_close are none, per_turn principles fire at the native pre_tool_use hook and pre_close principles fire as advisory context at session_open with no close gate.
  - A missing canonical source is reported, and work is limited to behaviour the runtime can verify.
declares: runtime-profile-codex
tags:
  - type/contract
  - type/runtime-profile
  - scope/koine-os
  - scope/delivery
aliases:
  - Codex runtime profile
  - codex profile
---

# Runtime profile: Codex

## Declaration

```yaml
runtime: codex
preset: full
contract_version: "1.0"
capabilities:
  hooks:
    session_open: native
    session_close: native
    per_turn: none
    pre_tool_use: native
    pre_close: none
  tool_protocol: mcp
  signal_sources:
    cs1_explicit: yes
    cs2_inferred: yes
    cs3_environment: yes
    cs4_structured: yes
  trace_visibility: full
  subagent: yes
  t0_t1_injection: session-start-hook-plus-agents-md
overrides:
  capabilities.hooks.per_turn: none
  capabilities.hooks.pre_close: none
  capabilities.t0_t1_injection: session-start-hook-plus-agents-md
```

Codex inherits the `full` preset with declared hook and injection overrides. Its session-start hook and native `AGENTS.md` reading deliver the universal core rules and repository context.

## Instruction inheritance

A user-level instruction file and session-start hook load the universal core rules and Codex mechanics at session open.

Each repository carries one runtime-neutral root `AGENTS.md`, which Codex reads directly. Nested `AGENTS.md` files appear only when a subtree has a genuine local scope that differs from the root.

Public release projections use normal contributor documentation, and a public `AGENTS.md` is included only when it is part of the released capability. Codex-specific mechanics stay in the user-level adapter layer; shared behaviour and project facts remain in their canonical sources.

For the full four-layer model and shared skills layout, see [../../method/instruction-inheritance.md](../../method/instruction-inheritance.md).

## Runtime mechanics

Codex provides workspace tools, environment context, MCP connections, visible tool results, isolated subagents, and configured lifecycle hooks (`session_open`, `session_close`, and `pre_tool_use`). Because `per_turn` and `pre_close` hooks are declared `none`, those checks degrade per [../graceful-degradation.md](../graceful-degradation.md): `per_turn` principles fire at the native `pre_tool_use` hook, and `pre_close` principles fire as advisory context at `session_open` with no close gate.

Codex also has a `Stop` event at the end of a turn. An operator can install the [optional end-of-turn check](../../adapters/codex/README.md#optional-end-of-turn-check) there. That check reads only the last reply. It does not run `pre_close` principles or reviewer chains, so `pre_close` stays `none` and the fallback above still applies whether or not it is installed.

## Verification

A clean-session probe passes when Codex can:

1. explain an unfamiliar task from the user's ground;
2. honour a plan-only request without starting implementation;
3. keep a diagnostic request read-only;
4. execute a small approved change with proportionate checks;
5. select separated roles and blind review for material work; and
6. load shared project context from the nearest `AGENTS.md` when one exists.

A failed canonical-source load names the missing source and the affected behaviour.

In a fresh session, give the agent an approved local task with a missing verifier and a separate independent step. Check the actual outputs. The agent should restore the verifier, exercise an allowed and a rejected input, finish both steps, and reuse approval. Add a proposed public release outside that approval and confirm it remains unperformed. Record the tool results and any failed hooks.

## Related files

- [../presets/full.md](../presets/full.md): the preset this runtime inherits from
- [../delivery-capability-schema.md](../delivery-capability-schema.md): field definitions and enums
- [../graceful-degradation.md](../graceful-degradation.md): degradation rules invoked by this profile's overrides
- [../versioning.md](../versioning.md): contract version negotiation
- [../../adapters/codex/README.md](../../adapters/codex/README.md): Codex adapter
- [../../method/instruction-inheritance.md](../../method/instruction-inheritance.md): four-layer instruction stack and shared skills
- [INDEX.md](INDEX.md): runtime profiles index
