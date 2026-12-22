---
name: Runtime Adapters Index
description: Index of the four Koine-OS runtime adapters (Claude Code, Codex, Antigravity, Copilot) that wire neutral prompts into each AI tool
type: index
tags:
  - type/index
  - project/koine-os
  - type/adapter
aliases:
  - Adapters Index
---

# Runtime adapters

Koine-OS keeps its method, prompts, and templates runtime-neutral. Each adapter below provides the thin runtime-specific wiring needed to load shared project context and invoke the neutral generators and reviewers.

- [Claude Code](claude-code/README.md): thin `CLAUDE.md` shim importing `@AGENTS.md`, plan mode, parallel sub-agents, and `.claude/skills/` wrappers.
- [Codex](codex/README.md): session-start hook, global and project `AGENTS.md` inheritance, collaboration agents, and `.agents/skills/` wrappers.
- [Antigravity](antigravity/README.md): desktop app plugin layout, CLI rules and least-privilege per-connection MCP tool allowlist, shared `.agents/skills/`, and separate-installation verification.
- [GitHub Copilot](copilot/README.md): `.github/copilot-instructions.md`, `applyTo:` scoped instructions, two-prompt plan-and-execute pattern, and `.github/prompts/` wrappers.

For how the four adapters share one universal core, one repository `AGENTS.md`, and one `.agents/skills/` tree, see [../method/instruction-inheritance.md](../method/instruction-inheritance.md).
