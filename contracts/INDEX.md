---
name: Delivery Contracts Index
description: Index of working agreements, delivery capability contracts, presets, and runtime profiles
type: index
tags:
  - type/index
  - project/koine-os
  - scope/delivery
aliases:
  - Contracts Index
  - Delivery Contracts
---

# Contracts

The delivery contract defines how a runtime declares its capabilities to the composition layer, how missing capabilities degrade without silent failure, and how contract versions are negotiated at session open.

## Working agreement

- [working-method-and-owner-gates.md](working-method-and-owner-gates.md): fillable agreement for authority, review, recovery, and release decisions

## Core contract documents

- [agent-contract-v0.md](agent-contract-v0.md): agent capability, governance, evaluation, ports, and runtime binding
- [delivery-capability-schema.md](delivery-capability-schema.md): v1 descriptor schema, terms, value enums, test criteria, and validator rules
- [graceful-degradation.md](graceful-degradation.md): per-capability fallback rules, session-open notification discipline, and the narrow refusal boundary
- [versioning.md](versioning.md): semantic version negotiation between the composition layer and a runtime profile

## Presets

See [presets/INDEX.md](presets/INDEX.md) for the presets directory index.

- [presets/full.md](presets/full.md): reference runtime with all hooks, MCP, all signal sources, full traces, and subagent support
- [presets/ide-assisted.md](presets/ide-assisted.md): IDE chat assistants with workspace-open approximation, MCP subset, summary traces, and custom-instructions injection
- [presets/tool-only.md](presets/tool-only.md): desktop and tool-driven runtimes with MCP, session-open delivery, and skill-invoked closure
- [presets/minimal.md](presets/minimal.md): degradation floor using filesystem polling, filesystem tool protocol, and explicit CS-1 declarations only
- [presets/custom-deployed.md](presets/custom-deployed.md): template starting from the minimal floor for team-deployed agents with explicit per-instance overrides

## Runtime profiles

See [runtime-profiles/INDEX.md](runtime-profiles/INDEX.md) for the runtime profiles directory index.

- [runtime-profiles/claude-code.md](runtime-profiles/claude-code.md): Claude Code (`full` preset with `t0_t1_injection` override)
- [runtime-profiles/codex.md](runtime-profiles/codex.md): Codex (`full` preset with `per_turn`, `pre_close`, and `t0_t1_injection` overrides)
- [runtime-profiles/antigravity.md](runtime-profiles/antigravity.md): Antigravity desktop app (`antigravity`) and CLI (`antigravity-cli`), inheriting `tool-only`
- [runtime-profiles/github-copilot.md](runtime-profiles/github-copilot.md): GitHub Copilot Chat (`ide-assisted` preset)
- [runtime-profiles/claude-desktop.md](runtime-profiles/claude-desktop.md): Claude Desktop (`tool-only` preset)

## Related files

- [../method/harness-decoupling.md](../method/harness-decoupling.md): how logic, enforcement, and swappable execution lanes use this contract
- [../method/instruction-inheritance.md](../method/instruction-inheritance.md): four-layer instruction stack and shared skills across runtimes
- [../adapters/INDEX.md](../adapters/INDEX.md): concrete runtime adapters wired to these profiles
