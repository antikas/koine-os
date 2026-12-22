---
name: Migrating from v2026.04 to v2026.12
description: Step-by-step upgrade guide for existing v2026.04 Koine-OS forks adopting v2026.12 changes, including Discipline 12, thin CLAUDE.md shims, Codex and Antigravity adapters, and delivery contracts
type: guide
tags:
  - type/guide
  - project/koine-os
  - scope/migration
aliases:
  - Migration Guide
  - Upgrading to v2026.12
---

# Migrating from v2026.04 to v2026.12

This guide covers upgrading an existing `v2026.04` Koine-OS fork to `v2026.12`. Because Koine-OS uses a copy-and-own snapshot model, you adopt each change explicitly inside your own repository and keep your team's existing registers, learnings, and history intact.

## Summary of what changed

Between `v2026.04` and `v2026.12`, Koine-OS expanded in four areas:

- **Knowledge disciplines and lifecycle:** added Discipline 12 (work-record and durable-knowledge separation) with its generator and template, hardened `compile-source` for approval-scope preservation and partial-source resume, and added the project lifecycle method (incubation, graduation by seeding, operation with federation).
- **Instruction inheritance and thin shims:** moved runtime-neutral project context into `AGENTS.md` and turned `CLAUDE.md` into a thin `@AGENTS.md` shim.
- **Multi-runtime adapters:** added `adapters/codex/` and `adapters/antigravity/` alongside `adapters/claude-code/` and `adapters/copilot/`, backed by one shared `.agents/skills/` tree.
- **Delivery contracts and decoupling:** added `contracts/` (capability schema, graceful degradation, versioning, presets, runtime profiles), `method/harness-decoupling.md`, and cold-reader explanatory guides under `docs/`.

## Step 1: refresh your core snapshot

1. Copy the updated `method/`, `prompts/`, `templates/`, `adapters/`, `contracts/`, and `docs/` directories from `v2026.12` into your instance's `koine-os/` snapshot folder.
2. Update the snapshot version stamp in your root `koine-os-instance.md`.
3. Commit the snapshot refresh with delta notation before modifying your instance-specific files so the upgrade diff stays easy to review.

## Step 2: adopt Discipline 12

`v2026.04` shipped eleven knowledge disciplines. `v2026.12` adds **Discipline 12: work-record and durable-knowledge separation** ([../method/knowledge-discipline.md](../method/knowledge-discipline.md)).

1. Review your active `plans/` folders and identify any current-state capability facts that exist only inside a dated plan or build log.
2. Copy or reference [../templates/capability-doc.md](../templates/capability-doc.md) as your six-part durable capability doc template.
3. Wrap [../prompts/capability-project.md](../prompts/capability-project.md) into your skills folder so capability-changing close-outs project durable docs automatically while routine maintenance skips projection.
4. Update your forcing-function registry so Discipline 12 fires at the close-out of capability-changing work.
5. Update your local review checklists to run the updated `knowledge-discipline-reviewer.md` across all twelve disciplines.

## Step 3: migrate CLAUDE.md to a thin @AGENTS.md shim

In `v2026.04`, Claude Code instances often placed full project context directly inside `CLAUDE.md`. In `v2026.12`, `AGENTS.md` owns all runtime-neutral project context ([../method/instruction-inheritance.md](../method/instruction-inheritance.md)).

1. Move every runtime-neutral section out of `CLAUDE.md` (repository role, architecture boundaries, domain rules, build and test commands, conventions) into a root `AGENTS.md`.
2. Reduce `CLAUDE.md` to an `@AGENTS.md` import plus Claude Code mechanics only (hooks, permissions, model or skill wiring).
3. If your instance also uses GitHub Copilot, update `.github/copilot-instructions.md` to reference `AGENTS.md` rather than duplicating its rules.
4. Verify that no standing behavioural rule lives solely in vendor auto-memory; promote any durable rule into your universal core file or `AGENTS.md`.

## Step 4: adopt Codex and Antigravity adapters (if needed)

If your team uses Codex or Antigravity alongside Claude Code or Copilot:

1. Move your canonical thin skill wrappers into `.agents/skills/` and link `.claude/skills/` to it if you also run Claude Code.
2. For Codex, follow [../adapters/codex/README.md](../adapters/codex/README.md) to configure the session-start hook and use [../adapters/codex/WRAPPER-TEMPLATE.md](../adapters/codex/WRAPPER-TEMPLATE.md) for wrappers.
3. For Antigravity, follow [../adapters/antigravity/README.md](../adapters/antigravity/README.md) to wire the desktop plugin and/or CLI rule file, configure a per-connection tool allowlist for any tool server, and use [../adapters/antigravity/WRAPPER-TEMPLATE.md](../adapters/antigravity/WRAPPER-TEMPLATE.md).
4. Review [harness-decoupling-guide.md](harness-decoupling-guide.md) for the full multi-runtime verification checklist.

## Step 5: add delivery contracts

1. Keep `contracts/` in your snapshot so your team has the v1 delivery capability schema ([../contracts/delivery-capability-schema.md](../contracts/delivery-capability-schema.md)), graceful degradation rules ([../contracts/graceful-degradation.md](../contracts/graceful-degradation.md)), and version negotiation policy ([../contracts/versioning.md](../contracts/versioning.md)).
2. Record which preset (`full`, `ide-assisted`, `tool-only`, `minimal`, or `custom-deployed`) and runtime profile(s) your instance runs in your instance setup notes.
3. If any runtime you use lacks a hook or subagent feature, verify that its declared fallback from `graceful-degradation.md` is wired into your team ritual.

## Step 6: verify your upgraded fork

Before declaring the upgrade complete:

- Run a clean session on every runtime your team uses and confirm it loads the universal core and `AGENTS.md` without errors.
- Check that every `INDEX.md` covers all new files and that no relative links are broken.
- Confirm your `compile-source` wrapper points at the updated `prompts/compile-source.md` (which now preserves approval scope and supports partial-source resume).
- Append an upgrade entry to `daily/YYYY-MM-DD.md` using delta notation and commit your changes cleanly.
