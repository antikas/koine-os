---
name: Preset - minimal
description: The `minimal` preset. Generic harness with no hooks, filesystem tool protocol, CS-1 only. Composition reduces to session-open filesystem-injected bundle plus T3 review-gate via skill invocation. Lowest-capability runtime shape.
type: contract
version: 1.0
preset: minimal
capabilities:
  - filesystem-only
  - cs1-only
  - no-hooks
declares: preset-minimal
tags:
  - type/contract
  - type/preset
  - scope/koine-os
  - scope/delivery
aliases:
  - minimal preset
---

# Preset: `minimal`

## Intent

The floor of what Koine-OS can run against. A generic harness with no lifecycle hooks, no MCP, and no inferred signals. Composition reduces to: a filesystem-injected bundle at session open (read by the runtime via a configured path), plus any T3 review gates that fire by explicit skill invocation.

Used when the runtime is a shell script, a custom container, or a third-party harness over which the composition layer has no direct control. Every capability above the floor is declared in a custom-deployed preset override rather than here.

## Default capability values

```yaml
preset: minimal
contract_version: "1.0"
capabilities:
  hooks:
    session_open: filesystem-polling
    session_close: none
    per_turn: none
    pre_tool_use: none
    pre_close: none
  tool_protocol: filesystem
  signal_sources:
    cs1_explicit: yes
    cs2_inferred: no
    cs3_environment: no
    cs4_structured: no
  trace_visibility: none
  subagent: no
  t0_t1_injection: filesystem-injected-bundle
```

## Justification per field

- **`session_open: filesystem-polling`.** The runtime reads a configured bundle file at the start of each invocation. Composition writes the bundle to the configured path; runtime picks it up. No active hook; passive read.
- **All other hooks `none`.** The runtime has no lifecycle event surface.
- **`tool_protocol: filesystem`.** Tools are exposed as files the runtime reads; retrieval queries are requests the runtime writes to a designated path and the composition layer responds to asynchronously. Slow but workable.
- **`cs1_explicit: yes`.** The caller can declare context at invocation time (command-line argument, environment variable, or bundle header).
- **`cs2_inferred: no`, `cs3_environment: no`, `cs4_structured: no`.** Nothing inferred; no environment queryable; no structured state read. Only explicit declaration fires.
- **`trace_visibility: none`.** Traces land on filesystem only.
- **`subagent: no`.** No subagent available.
- **`t0_t1_injection: filesystem-injected-bundle`.** Composition layer writes the principle bundle to the configured path; runtime reads it. Refreshes on demand via explicit skill invocation.

## Degradation required

Almost every capability degrades. The preset is the degradation floor; the graceful-degradation rules for higher presets all converge here in the worst case.

Principle bundles fire only at session open as a filesystem-injected bundle. T2 and T3 tier principles fire only if the caller deliberately invokes a T2/T3 skill at the appropriate point.

## Known runtimes declaring this preset

- None as primary. `minimal` is the fallback shape for any runtime where a richer preset cannot be established. A custom-deployed runtime declaring `preset: minimal` with selective `overrides:` is the typical pattern for unusual harnesses.

## Related files

- [../delivery-capability-schema.md](../delivery-capability-schema.md): field definitions and enums
- [../graceful-degradation.md](../graceful-degradation.md): degradation rules (`minimal` is the floor)
- [custom-deployed.md](custom-deployed.md): custom runtimes often start from `minimal` and override upward
- [INDEX.md](INDEX.md): presets index
