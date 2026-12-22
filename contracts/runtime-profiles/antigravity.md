---
name: Runtime profile - Antigravity
description: Antigravity runtime profile covering both the desktop app plugin (`antigravity`) and the CLI (`antigravity-cli`). Inherits from the `tool-only` preset with declared installation overrides.
type: contract
version: 1.0
runtime: antigravity
preset: tool-only
capabilities:
  - mcp
  - least-privilege-tool-scoping
  - runtime-instruction-inheritance
declares: runtime-profile-antigravity
tags:
  - type/contract
  - type/runtime-profile
  - scope/koine-os
  - scope/delivery
aliases:
  - Antigravity runtime profile
  - antigravity profile
  - antigravity-cli profile
---

# Runtime profile: Antigravity

Antigravity ships in two installations with separate configuration roots and different `session_open` mechanisms: the desktop app (via a plugin and session hook) and the CLI (via a configured rule file). Because the delivery schema identifies each runtime by a unique identifier, this profile declares one descriptor per installation.

## Declarations

### Desktop app (`antigravity`)

```yaml
runtime: antigravity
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
  t0_t1_injection: plugin-rule-plus-session-hook
overrides:
  capabilities.t0_t1_injection: plugin-rule-plus-session-hook
```

### CLI (`antigravity-cli`)

```yaml
runtime: antigravity-cli
preset: tool-only
contract_version: "1.0"
capabilities:
  hooks:
    session_open: filesystem-polling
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
  t0_t1_injection: rules-file
overrides:
  capabilities.hooks.session_open: filesystem-polling
  capabilities.t0_t1_injection: rules-file
```

## How each capability maps to Antigravity

### Hooks and injection

- **Desktop app (`session_open: native`, `t0_t1_injection: plugin-rule-plus-session-hook`):** the desktop app plugin registers a session hook that reads the core rules at session start, paired with a thin plugin rule pointing interactive sessions at the core rules and the nearest repository `AGENTS.md`.
- **CLI (`session_open: filesystem-polling`, `t0_t1_injection: rules-file`):** the CLI loads a configured rule file at invocation that directs sessions to read the core rules and the nearest repository `AGENTS.md`. No native session hook is declared, so `session_open` uses `filesystem-polling` rather than `none`.
- **Other hooks (`session_close`, `per_turn`, `pre_tool_use`, `pre_close`: `none`):** none of these hooks have been verified on either installation. Only `session_close` relies on explicit close-skill invocation; `per_turn` and `pre_close` at `none` fire as advisory context at session open per [../graceful-degradation.md](../graceful-degradation.md).

### Tool protocol

Both installations use MCP (`tool_protocol: mcp`) with an explicit per-connection tool allowlist to enforce least privilege. Each installation maintains its own MCP configuration; see [../../adapters/antigravity/README.md](../../adapters/antigravity/README.md) for layout and separate-installation verification.

### Signal sources, traces, and subagent

- **`cs1_explicit: yes`, `cs2_inferred: yes`, `cs4_structured: yes`:** declared `yes` from the installations' documented behaviour (explicit skill or command declarations, conversation context, and readable structured state files) and not yet verified against the test criteria in [../delivery-capability-schema.md](../delivery-capability-schema.md).
- **`cs3_environment: no`, `trace_visibility: none`, `subagent: no`:** declared conservative defaults where no verification has established the capability.

## Unverified capabilities and degradation

Every `none` or `no` value in both descriptors above is declared because no verification has established that capability on the installation. When a capability is verified against the test criteria in [../delivery-capability-schema.md](../delivery-capability-schema.md), the deployment raises it explicitly through an `overrides:` entry. Meanwhile, the matching rows of [../graceful-degradation.md](../graceful-degradation.md) apply:

- **`session_close: none`:** close-gate reviewer chains fire only through explicit close-skill invocation.
- **`pre_close: none`:** pre-close principles fire as advisory context at `session_open`; there is no gate at close.
- **`per_turn: none`:** per-turn principles fire at `session_open` only, as advisory context.
- **`pre_tool_use: none`:** `pre_write` principles are advisory only and cannot block; violations are caught at closure-gate skill invocation.
- **`cs3_environment: no`:** context resolution relies on CS-1, CS-2, and CS-4 combined.
- **`trace_visibility: none`:** traces write to filesystem for inspection via an explicit skill.
- **`subagent: no`:** multi-step work runs in-context or is declined with a trace rather than assuming subagent support.

## Layout and verification

For desktop app plugin layout, CLI rule and MCP configuration, shared skills resolution, and separate-installation verification steps, see [../../adapters/antigravity/README.md](../../adapters/antigravity/README.md).

## Related files

- [../presets/tool-only.md](../presets/tool-only.md): the preset both descriptors inherit from
- [../delivery-capability-schema.md](../delivery-capability-schema.md): field definitions, enums, and test criteria
- [../graceful-degradation.md](../graceful-degradation.md): degradation rules in effect for every `none` and `no` field
- [../versioning.md](../versioning.md): contract version negotiation
- [../../adapters/antigravity/README.md](../../adapters/antigravity/README.md): Antigravity adapter layout and verification
- [../../method/instruction-inheritance.md](../../method/instruction-inheritance.md): four-layer instruction stack and shared skills
- [INDEX.md](INDEX.md): runtime profiles index
