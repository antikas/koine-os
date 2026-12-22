---
name: Perivale Asset Management Data Platform Lab, instance declaration
description: Instance-declaration file for the Perivale worked example. Names the pack version, adoption date, lead, and the optional core principles the instance is in scope for.
type: koine-os-instance
tags:
  - type/koine-os-instance
  - project/koine-os
  - worked-example
core-version: <koine-os-pack-v1.0>
adopted-on: 2026-01-07
optional-principles:
  - org-neutrality
  - unilateral-usability
runtimes:
  - claude-code
  - codex
  - antigravity
  - copilot
adopted-by:
  - Aria Okonkwo, lab lead
aliases:
  - Perivale Instance Declaration
---

# Perivale Asset Management Data Platform Lab, instance declaration

This is the instance-declaration file an adopter creates after running the bootstrap interview and committing to the method. It is the file the Tier 1 reviewers read to know which optional core principles to fire on, and which to skip.

## Instance

- **Name:** Perivale Asset Management Data Platform Lab.
- **Pack version snapshot:** `<koine-os-pack-v1.0>`. Replaced with the actual cutover tag when the public pack ships.
- **Adoption date:** 2026-01-07. The first governance meeting cycle, run with Aria's manager present as witness, is the moment the lab took ownership.
- **Lead:** Aria Okonkwo. The named human accountable for the instance's compliance with the method.

## Runtimes in use

The lab runs Koine-OS across four runtimes from one shared `AGENTS.md` root context:

- **Claude Code (`claude-code`):** thin `CLAUDE.md` shim importing `@AGENTS.md`.
- **Codex (`codex`):** reads the repository `AGENTS.md` natively; separately, a session-start hook emits the universal core and a global `AGENTS.md` router carries Codex mechanics.
- **Antigravity (`antigravity`):** points desktop app plugin and CLI rules at `AGENTS.md` with least-privilege MCP scoping.
- **GitHub Copilot (`copilot`):** thin `.github/copilot-instructions.md` pointer shim to `AGENTS.md` and `applyTo:` scoped nested instructions.

## Optional core principles in scope

Two of the four optional principles fire on this instance:

- **org-neutrality.** The lab serves multiple downstream consumer teams and is itself part of a larger data organisation that periodically reorgs. Skill prose references team roles via the lab's `org-context.md` rather than naming specific teams.
- **unilateral-usability.** The forcing function depends on the monthly governance meeting attendees showing up, but every prepared artefact (gap report, catalogue diff, contract change log) is valuable to its author even if the meeting is cancelled. The artefacts are not contingent on counterparty response.

The two omitted optional principles:

- **cycles-first-class.** The lab's coordination shape is mostly hierarchical (lab produces, downstream consumes); reciprocal cycles are not a load-bearing feature. The reviewer reports `SKIPPED` on this instance.
- **findability-by-register.** The lab does not feed external systems with poor findability; consumer teams discover artefacts via the platform's catalogue. The reviewer reports `SKIPPED`.

## What this file is for

When a Tier 1 reviewer runs against this instance, it reads the `optional-principles` frontmatter list to decide whether to fire or skip. The reviewer files at `prompts/reviewers/org-neutrality-reviewer.md`, `unilateral-usability-reviewer.md`, `cycles-first-class-reviewer.md`, and `findability-register-reviewer.md` all consult this file before applying their checks.

The file is updated when the lab decides to adopt or drop an optional principle. Each change is a one-line frontmatter edit committed with a delta-notation message.
