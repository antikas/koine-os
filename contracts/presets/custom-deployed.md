---
name: Preset - custom-deployed
description: The `custom-deployed` preset. Agents built and deployed by a team where capabilities vary by instance. Starts at the minimal floor and declares per-instance overrides for each supported capability.
type: contract
version: 1.0
preset: custom-deployed
capabilities:
  - varies-per-instance
declares: preset-custom-deployed
tags:
  - type/contract
  - type/preset
  - scope/koine-os
  - scope/delivery
aliases:
  - custom-deployed preset
---

# Preset: `custom-deployed`

## Intent

Agents built and deployed by a team where the runtime is under the team's control and its capabilities vary by instance. Voice-only agents have no filesystem. Research agents may have no UI for trace visibility. Autonomous harnesses may skip `per_turn` because "turn" does not map. Each instance declares its actual capabilities rather than inheriting a closed preset definition.

`custom-deployed` is a template that other presets cannot be: a starting shape that expects per-instance overrides to be the norm, not the exception.

Illustrative examples:

- **A customer-support agent:** server-hosted, structured ticket state, skill-wrapped tool calls, and traces written to an operator dashboard rather than shown to the end customer.
- **A voice-first tutoring agent:** no filesystem from the learner's surface, no subagent, and a domain-specific CS-3 environment (learner profile, session history, activity state).
- **A batch research agent:** full filesystem and full tool protocol, `per_turn` unused because the agent runs batch tasks, and subagent support enabled for parallel literature synthesis.

## Default capability values

```yaml
preset: custom-deployed
contract_version: "1.0"
# No defaults beyond a minimal shape. Instance MUST declare overrides for every field it intends to provide beyond the minimal-preset floor.
capabilities:
  hooks:
    session_open: filesystem-polling     # minimum; override upward
    session_close: none                  # override if supported
    per_turn: none                       # override if supported
    pre_tool_use: none                   # override if supported
    pre_close: none                      # override if supported
  tool_protocol: filesystem              # minimum; override upward
  signal_sources:
    cs1_explicit: yes                    # any custom-deployed runtime receives explicit declarations
    cs2_inferred: no                     # override if the runtime surfaces conversation or task inference
    cs3_environment: no                  # override per instance; declare the environment shape
    cs4_structured: no                   # override if the instance reads structured state
  trace_visibility: none                 # override if the runtime surfaces traces
  subagent: no                           # override if the runtime supports spawn
  t0_t1_injection: filesystem-injected-bundle  # override with the instance's actual mechanism
```

## Justification

- **Minimum floor.** Starting from `minimal` ensures that any field not explicitly overridden degrades rather than fails. This matches the reality that custom-deployed runtimes emerge with incomplete capability sets early and grow them over time.
- **Overrides are expected.** Unlike `full`, `ide-assisted`, or `tool-only` where the preset name implies stable defaults, `custom-deployed` makes every capability declaration explicit. This is by design: custom runtimes have unusual shapes, and silent inheritance of defaults would mislead the composition layer.
- **Declaring the instance's actual capabilities is a first-class discipline.** Every custom-deployed runtime authors a runtime profile file declaring its overrides. The profile is an artefact, versioned alongside the agent code.

## Override pattern

A custom-deployed runtime profile has the same file shape as other runtime profiles but carries a rich `overrides:` map. Illustrative example (a customer-support agent profile):

```yaml
runtime: support-agent
preset: custom-deployed
contract_version: "1.0"
capabilities:
  hooks:
    session_open: filesystem-polling
    session_close: none
    per_turn: none
    pre_tool_use: none
    pre_close: none
  tool_protocol: skill-wrapped
  signal_sources:
    cs1_explicit: yes
    cs2_inferred: no
    cs3_environment: yes
    cs4_structured: yes
  trace_visibility: summary
  subagent: no
  t0_t1_injection: system-prompt-composed
overrides:
  capabilities.signal_sources.cs3_environment: yes  # customer profile + ticket state
  capabilities.signal_sources.cs4_structured: yes    # session history file
  capabilities.t0_t1_injection: system-prompt-composed  # composition runs on the server before the model call
  capabilities.tool_protocol: skill-wrapped          # agent invokes skills, not raw MCP
  capabilities.trace_visibility: summary             # brief summary inline; full trace on operator dashboard
```

The example illustrates that custom-deployed profiles are often richer than the minimum floor and frequently add capabilities that other presets do not expose (for example, `cs3_environment` populated with domain-specific state the composition layer is configured to read).

## Degradation required

Whatever the instance's overrides do not lift above `minimal` carries `minimal`'s degradation. The runtime profile is the authoritative record of which capabilities degrade and which do not for that specific deployment.

## Known runtimes declaring this preset

- None bundled in the base pack. Teams deploying custom agents author a profile per deployment using this preset and its override pattern.

## Related files

- [../delivery-capability-schema.md](../delivery-capability-schema.md): field definitions and enums
- [../graceful-degradation.md](../graceful-degradation.md): degradation rules
- [minimal.md](minimal.md): the floor that `custom-deployed` inherits before overrides
- [full.md](full.md): the ceiling `custom-deployed` may approach with sufficient overrides
- [INDEX.md](INDEX.md): presets index
