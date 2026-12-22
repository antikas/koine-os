---
name: Delivery Contract Presets Index
description: Index of the five named capability presets that runtime profiles inherit defaults from
type: index
tags:
  - type/index
  - project/koine-os
  - scope/delivery
aliases:
  - Presets Index
---

# Delivery contract presets

Five named capability presets define default values for runtimes sharing a common host shape. Runtime profiles inherit from one preset and declare any differences in `overrides:`.

- [full.md](full.md): reference runtime with native lifecycle hooks, MCP, all signal sources, full traces, and subagent support
- [ide-assisted.md](ide-assisted.md): IDE chat assistants with workspace-open approximation, MCP subset, summary traces, and custom-instructions injection
- [tool-only.md](tool-only.md): desktop and tool-driven hosts with MCP, session-open delivery, no CS-3 environment signal, and no subagent support
- [minimal.md](minimal.md): degradation floor using filesystem polling, filesystem tool protocol, and explicit CS-1 declarations only
- [custom-deployed.md](custom-deployed.md): team-deployed agents starting from the minimal floor and declaring per-instance overrides

See [../INDEX.md](../INDEX.md) for the full delivery contracts map and [../delivery-capability-schema.md](../delivery-capability-schema.md) for field definitions.
