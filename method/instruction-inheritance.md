---
name: Instruction Inheritance and Shared Skills
description: The four-layer instruction stack (universal core, runtime-neutral AGENTS.md, thin per-runtime shims, shared .agents/skills) and why standing rules stay out of vendor memory
type: method
tags:
  - type/method
  - project/koine-os
  - cross-cutting
aliases:
  - Instruction Inheritance
  - Four-Layer Instruction Stack
---

# Instruction inheritance and shared skills

## Vocabulary

- **Universal core file** is the single short document that owns cross-project operating rules, owner gates, and decision discipline.
- **Repository `AGENTS.md`** is the runtime-neutral project context file at the root of a repository.
- **Runtime shim** is a thin, provider-specific entry file, hook, or plugin rule that loads the universal core and repository `AGENTS.md` without duplicating their prose.
- **Shared skills tree** is the canonical `.agents/skills/` directory holding thin skill wrappers shared across runtimes.
- **Vendor memory** is a runtime's per-repository or per-user auto-memory store, which holds facts rather than standing rules.

## Why instruction inheritance matters

Teams rarely stay on one AI runtime forever. One person uses Claude Code, another uses Codex, another uses Antigravity or GitHub Copilot, and unattended build seats run in isolated workspaces. If each runtime carries its own full copy of project context and operating rules, the copies diverge within weeks. A rule updated in one file is silently ignored by three other tools.

Koine-OS solves this with a four-layer instruction stack where every rule and project fact has one canonical home and each runtime connects to it through a thin adapter.

## The four-layer instruction stack

### Layer 1: one short universal core file

Cross-project behaviour lives once in a short universal core file. It defines owner gates, how decisions are made, work lanes, reply standards, seat dispatch boundaries, and where rules live. Every interactive session and every managed seat loads this file (or the policy supplied to that seat). Keeping it short ensures it loads reliably across runtimes without crowding out task context.

### Layer 2: one runtime-neutral repository `AGENTS.md`

Each repository owns its project facts, architecture boundaries, build and verification commands, and local conventions in a single runtime-neutral `AGENTS.md` at the repository root. Nested `AGENTS.md` files appear only when a subtree has a genuine local scope that differs from the root.

No runtime-specific mechanics belong in `AGENTS.md`. If a rule applies regardless of which AI tool opens the repository, it belongs here.

### Layer 3: thin per-runtime shims

Each runtime loads Layer 1 and Layer 2 through its own thin mechanism, carrying only provider-specific mechanics (hooks, model selection, tool scoping, or invocation syntax):

- **Claude Code:** a thin `CLAUDE.md` at the repository root imports `@AGENTS.md` and adds Claude Code mechanics only. See [../adapters/claude-code/README.md](../adapters/claude-code/README.md).
- **Codex:** a session-start hook emits the universal core, a global `AGENTS.md` router carries Codex mechanics, and Codex reads the repository `AGENTS.md` directly. See [../adapters/codex/README.md](../adapters/codex/README.md).
- **Antigravity:** a desktop app plugin (with `rules/AGENTS.md` and a session hook) or a CLI rule points interactive sessions at the universal core and the nearest repository `AGENTS.md`. See [../adapters/antigravity/README.md](../adapters/antigravity/README.md).
- **GitHub Copilot:** `.github/copilot-instructions.md` references the shared context and pairs with `applyTo:` scoped instruction files in `.github/instructions/`. See [../adapters/copilot/README.md](../adapters/copilot/README.md).

A shim never copies universal prose or project context. Copying breaks single-source-of-truth discipline and causes silent drift across tools.

### Layer 4: one shared `.agents/skills/` tree

Reusable skill wrappers live once in `.agents/skills/` as their canonical home. Each runtime reaches `.agents/skills/` either natively or through a link (such as a symlink or junction) from its own skills folder (for example, `.claude/skills/` for Claude Code).

Inside that tree, each skill wrapper stays thin: it points at the neutral prompt in the instance's `koine-os/prompts/` snapshot and declares its paired reviewer. Updating the snapshot updates the prompt for every runtime at once.

## Why standing rules must not live only in vendor memory

Many AI coding tools offer a built-in memory store scoped to a single repository, user profile, or installation. Putting standing behaviour rules only in vendor memory fails in three predictable ways:

1. **Dispatched subagents do not load it.** Isolated builder seats, blind reviewers, and unattended runs load the universal core file and repository `AGENTS.md`, never personal or vendor memory. Any rule stored only in memory vanishes whenever work is delegated.
2. **Other repositories, runtimes, and installations do not see it.** A rule saved in one tool's memory store is invisible to other runtimes, other repositories, and separate installations of the same tool (such as a desktop app versus a CLI on another operating system).
3. **It drifts into silent contradiction.** Memory entries accumulate without code review, version history, or index coverage. When a written rule changes, stale memory entries keep contradicting it with no visible error.

The stack resolves all three failures cleanly:

- **Cross-project rules** live in the universal core file.
- **Project facts and project rules** live in repository `AGENTS.md`.
- **Repeated failures get a mechanism.** When a rule is broken twice while already loaded, add a hook, a validator check, or a tool default rather than a second prose reminder.
- **Memory holds facts only.** Use memory for volatile or discovered facts, never as the sole home of a standing behavioural rule.

## Verification

A multi-runtime setup is healthy when:

- A clean session on each configured runtime loads the universal core and the repository's `AGENTS.md` without missing-source errors.
- Per-runtime shims contain only runtime mechanics and imports (such as `@AGENTS.md`), with no duplicated universal or project prose.
- Separate installations of a runtime (for example desktop app and CLI) are each verified from their own configuration root, testing both startup and actual tool execution rather than relying on a tool listing alone.

## Related files

- [00-overview.md](00-overview.md): the five-stage method at a glance
- [knowledge-discipline.md](knowledge-discipline.md): single-source-of-truth and context hygiene disciplines
- [the-koine-loop.md](the-koine-loop.md): how generators and reviewers run across all four adapters
- [../adapters/INDEX.md](../adapters/INDEX.md): index of all four runtime adapters
