---
name: Runtime Profiles Index
description: Index of concrete runtime capability profiles declaring how each supported host realises the delivery contract
type: index
tags:
  - type/index
  - project/koine-os
  - scope/delivery
aliases:
  - Runtime Profiles Index
---

# Runtime profiles

Concrete runtime profiles instantiate a named preset and declare any installation-specific overrides and degradation behaviour.

- [claude-code.md](claude-code.md): Claude Code (`full` preset with `t0_t1_injection` override)
- [codex.md](codex.md): Codex (`full` preset with `per_turn`, `pre_close`, and `t0_t1_injection` overrides)
- [antigravity.md](antigravity.md): Antigravity desktop app (`antigravity`) and CLI (`antigravity-cli`), inheriting `tool-only`
- [github-copilot.md](github-copilot.md): GitHub Copilot Chat (`ide-assisted` preset)
- [claude-desktop.md](claude-desktop.md): Claude Desktop (`tool-only` preset)

See [../INDEX.md](../INDEX.md) for the full delivery contracts map and [../presets/INDEX.md](../presets/INDEX.md) for the five presets.
