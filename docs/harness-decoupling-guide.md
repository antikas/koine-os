---
name: Harness Decoupling Guide
description: Practical walkthrough for running one Koine-OS team operating system across Claude Code, Codex, Antigravity, and GitHub Copilot with thin shims, shared skills, capability presets, graceful degradation, and tool-server safety
type: guide
tags:
  - type/guide
  - project/koine-os
  - scope/adapters
  - scope/delivery
aliases:
  - Harness Decoupling Guide
  - Multi-Runtime Guide
---

# Harness decoupling guide

This guide walks through running a single Koine-OS instance across four AI runtimes: Claude Code, Codex, Antigravity, and GitHub Copilot. The goal is one canonical set of rules, prompts, and skills with thin runtime adapters that can be swapped or mixed across a team without duplicating prose.

## Core design rule

Keep three concerns strictly separate, as defined in [../method/harness-decoupling.md](../method/harness-decoupling.md):

- **Logic** lives in neutral prompts (`prompts/`) and workflow specifications. It names steps, domain rules, and required evidence, never vendor CLI flags or runtime-specific syntax.
- **Enforcement** lives in reviewers (`prompts/reviewers/`), validators, and schemas. It checks prerequisites and outputs and returns `PASS` or `FAIL`.
- **Tools** live behind adapters (`adapters/`) and capability profiles (`contracts/runtime-profiles/`).

Before adding a rule or script, apply the first-sentence test: if a design sentence names a specific shell, harness binary, or vendor config format as the execution mechanism, move that sentence into the adapter layer.

## Step 1: set up the shared instruction root

Place every runtime-neutral project rule in one `AGENTS.md` at your repository root, and point it at your team's short universal core file. Follow the four-layer stack in [../method/instruction-inheritance.md](../method/instruction-inheritance.md):

1. Keep cross-project operating rules, owner gates, and decision boundaries in one short universal core document.
2. Put repository architecture, build commands, verification rules, and local conventions in `AGENTS.md`.
3. Add nested `AGENTS.md` files only in subdirectories that genuinely need local overrides.
4. Store standing rules in these versioned files, never solely in vendor auto-memory. Dispatched subagents and other runtimes cannot read one tool's private memory store.

## Step 2: wire thin per-runtime shims

Each runtime connects to the same `AGENTS.md` and universal core through a thin adapter shim carrying mechanics only. Never copy project prose into a shim.

### Claude Code

Use [../adapters/claude-code/README.md](../adapters/claude-code/README.md):

- Create a minimal `CLAUDE.md` at the repository root whose first line imports `@AGENTS.md`, followed only by Claude Code mechanics (model routing, permission rules, hook references).
- Wrap neutral prompts as thin skill files using [../adapters/claude-code/SKILL-WRAPPER-TEMPLATE.md](../adapters/claude-code/SKILL-WRAPPER-TEMPLATE.md).
- Link `.claude/skills/` to your canonical `.agents/skills/` directory so skills are authored once.
- Run the Koine Loop using plan mode for the plan file, then invoke generator and reviewer skills cleanly.

### Codex

Use [../adapters/codex/README.md](../adapters/codex/README.md):

- Codex reads repository `AGENTS.md` natively.
- Configure a session-start hook that injects the universal core file and keep Codex-specific mechanics in the global `AGENTS.md` router.
- Place thin skill wrappers under `.agents/skills/` using [../adapters/codex/WRAPPER-TEMPLATE.md](../adapters/codex/WRAPPER-TEMPLATE.md).
- Use collaboration agents for isolated builder and blind reviewer seats so reviewers do not inherit the generator's reasoning history.

### Antigravity

Use [../adapters/antigravity/README.md](../adapters/antigravity/README.md):

- Antigravity runs as two separate installations: the desktop app (`antigravity`) and the CLI (`antigravity-cli`). Verify both installations from their own configuration roots when both are in use.
- Wire interactive sessions through the desktop plugin (`rules/AGENTS.md` and session hook) or CLI rule file so every session loads the universal core and nearest repository `AGENTS.md`.
- Point skills at `.agents/skills/` using [../adapters/antigravity/WRAPPER-TEMPLATE.md](../adapters/antigravity/WRAPPER-TEMPLATE.md).
- Scope external tool servers with an explicit per-connection tool allowlist rather than exposing every tool by default.

### GitHub Copilot

Use [../adapters/copilot/README.md](../adapters/copilot/README.md):

- Create `.github/copilot-instructions.md` from [../adapters/copilot/copilot-instructions.md](../adapters/copilot/copilot-instructions.md), referencing `AGENTS.md` and the shared context hierarchy without copying them.
- Add scoped `.github/instructions/*.instructions.md` files with `applyTo:` globs for domain areas that need progressive context loading.
- Install the two-prompt Koine Loop primitives (`plan-first.prompt.md` and `execute-plan.prompt.md`) plus thin prompt wrappers from [../adapters/copilot/PROMPT-WRAPPER-TEMPLATE.md](../adapters/copilot/PROMPT-WRAPPER-TEMPLATE.md) under `.github/prompts/`.

## Step 3: share one skills tree

Keep `.agents/skills/` as the single canonical home for skill wrappers. Each wrapper stays short and does four things:

1. Declares its name and one-line description.
2. Points to the authoritative neutral prompt in your `koine-os/prompts/` snapshot.
3. Names its paired reviewer prompt(s) without auto-invoking them inside the generator.
4. States the Koine Loop output path convention (`plans/YYYY-MM-DD-<topic>/draft-v<N>.md`).

When you update a neutral prompt in `koine-os/prompts/`, every runtime picks up the change on the next invocation.

## Step 4: declare capability presets and handle degradation

Runtimes do not expose identical lifecycle hooks or isolation primitives. Koine-OS models these differences declaratively in [../contracts/delivery-capability-schema.md](../contracts/delivery-capability-schema.md) rather than branching prompt logic per vendor.

Choose the preset that matches your runtime from [../contracts/presets/INDEX.md](../contracts/presets/INDEX.md):

- **`full` ([../contracts/presets/full.md](../contracts/presets/full.md)):** full lifecycle hooks, MCP tool protocol, full execution traces, and native subagent dispatch.
- **`ide-assisted` ([../contracts/presets/ide-assisted.md](../contracts/presets/ide-assisted.md)):** workspace-open hook approximation, MCP subset, summary traces, and custom-instructions injection.
- **`tool-only` ([../contracts/presets/tool-only.md](../contracts/presets/tool-only.md)):** session-open delivery, MCP tool access, and skill-invoked closure without per-turn hooks.
- **`minimal` ([../contracts/presets/minimal.md](../contracts/presets/minimal.md)):** degradation floor using filesystem polling, filesystem tool exchange, and explicit declarations.
- **`custom-deployed` ([../contracts/presets/custom-deployed.md](../contracts/presets/custom-deployed.md)):** template starting at the `minimal` floor for internal or custom-hosted agents with explicit overrides.

Compare against the concrete profiles under [../contracts/runtime-profiles/INDEX.md](../contracts/runtime-profiles/INDEX.md) (`claude-code.md`, `codex.md`, `antigravity.md`, `github-copilot.md`, `claude-desktop.md`).

When a runtime lacks a capability that a workflow prefers, apply [../contracts/graceful-degradation.md](../contracts/graceful-degradation.md):

1. **Declare at session open:** state which capabilities are degraded and which fallback is active so no team member assumes a missing hook ran.
2. **Use the specified fallback:** for example, replace an automatic pre-close hook with an explicit closure skill, or replace native subagent dispatch with a fresh blind-review session.
3. **Refuse at the safety boundary:** if a task requires an enforceable boundary (such as isolated credentials or mandatory policy mediation) that the active runtime cannot supply or safely emulate, refuse the run rather than silently dropping the safeguard.

## Step 5: enforce tool-server safety for bounded roles

Interactive developer sessions typically hold broad local shell and filesystem permissions. Unattended runs, automated inbox processors, and bounded review seats require a stricter boundary:

- **Remove raw shell and direct file-write tools** from the bounded session.
- **Expose only named, typed operations** through an external tool server (for example, over standard input and output or a scoped MCP connection).
- **Check policy outside the model and harness:** the tool server validates every read and proposed write against role scope before touching durable state.
- **Stage approvals outside the session:** when a bounded role proposes an action requiring owner sign-off, the server records a structured proposal and the session exits without holding approval credentials. A separate runner applies approved proposals later.
- **Allow-list tools per seat:** configure each runtime connection with the smallest set of tools the role needs using a per-connection tool allowlist (see [../adapters/antigravity/README.md](../adapters/antigravity/README.md) for the Antigravity configuration).

Because the policy boundary sits in the tool server and runner, changing models or swapping harnesses does not weaken enforcement.

## Verification checklist

Confirm a multi-runtime setup is healthy before onboarding the whole team:

- Open a clean session on every configured runtime and confirm it loads both the universal core and repository `AGENTS.md` with zero missing-file errors.
- Inspect every per-runtime shim and confirm zero duplicated project prose.
- Invoke one shared skill through at least two runtimes and verify both produce the same Koine Loop plan, draft, and review artefact layout.
- For runtimes with multiple installations (such as desktop app and CLI), test both startup and actual tool execution in each installation.
- For any bounded role, confirm an unauthorised operation is rejected by the tool server and an authorised operation succeeds within scope.
