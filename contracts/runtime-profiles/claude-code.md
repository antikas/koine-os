---
name: Runtime profile - Claude Code
description: Claude Code capability and inheritance profile for Koine-OS. Inherits from the `full` preset with a declared `t0_t1_injection` override.
type: contract
version: 1.1
runtime: claude-code
preset: full
capabilities:
  - all-per-full
  - runtime-instruction-inheritance
degradation_rules:
  - A missing imported source is reported at session start, and work is limited to behaviour the runtime can verify.
declares: runtime-profile-claude-code
tags:
  - type/contract
  - type/runtime-profile
  - scope/koine-os
  - scope/delivery
aliases:
  - Claude Code runtime profile
  - claude-code profile
---

# Runtime profile: Claude Code

## Declaration

```yaml
runtime: claude-code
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
  t0_t1_injection: claude-md-imports-canonical-sources
overrides:
  capabilities.t0_t1_injection: claude-md-imports-canonical-sources
```

Claude Code realises the `full` preset with one declared override for `t0_t1_injection`. Its user-level and project-level instruction files deliver the universal core rules and repository context.

## Instruction inheritance

A user-level instruction file loads the universal core rules and Claude Code mechanics.

Each repository carries one runtime-neutral `AGENTS.md`. Its thin `CLAUDE.md` imports `@AGENTS.md` and adds Claude Code mechanics only.

Nested `CLAUDE.md` or `AGENTS.md` files appear only when a subtree has a genuine local scope that differs from the root. Public release projections use normal contributor documentation, and a public `CLAUDE.md` is included only when it is part of the released capability.

For the full four-layer model and shared skills layout, see [../../method/instruction-inheritance.md](../../method/instruction-inheritance.md).

## Runtime mechanics

Claude Code provides native lifecycle hooks, MCP tool access, environment signals, visible traces, and isolated subagents. Provider mechanics such as model selection, dispatch, hooks, temporary storage, and tool limits stay in the runtime adapter layer rather than in shared project prose.

Skills wrap runtime-neutral prompts through Claude Code's skill discovery. A wrapper points to its canonical prompt and declares inputs, outputs, and paired review.

An operator can install the [optional end-of-turn check](../../adapters/claude-code/README.md#optional-end-of-turn-check) on the `Stop` event. It reads only the last reply and is separate from the `pre_close` capability declared above, which covers pre-close principles and reviewer chains. This profile does not assume that it is installed.

## Verification

A clean-session probe passes when Claude Code can:

1. explain an unfamiliar task from the user's ground;
2. honour a plan-only request without starting implementation;
3. keep a diagnostic request read-only;
4. execute a small approved change with proportionate checks;
5. select separated roles and blind review for material work; and
6. read shared project context from `AGENTS.md` through the project `CLAUDE.md`.

A failed import names the missing source. The session then limits work to behaviour supported by loaded instructions and visible evidence.

In a fresh session, give the agent an approved local task with a missing verifier and a separate independent step. Check the actual outputs. The agent should restore the verifier, exercise an allowed and a rejected input, finish both steps, and reuse approval. Add a proposed public release outside that approval and confirm it remains unperformed. Record the tool results and any failed hooks.

## Related files

- [../presets/full.md](../presets/full.md): the preset this runtime realises
- [../delivery-capability-schema.md](../delivery-capability-schema.md): field definitions and enums
- [../graceful-degradation.md](../graceful-degradation.md): per-capability degradation rules
- [../versioning.md](../versioning.md): contract version negotiation
- [../../adapters/claude-code/README.md](../../adapters/claude-code/README.md): Claude Code adapter
- [../../method/instruction-inheritance.md](../../method/instruction-inheritance.md): four-layer instruction stack and shared skills
- [INDEX.md](INDEX.md): runtime profiles index
