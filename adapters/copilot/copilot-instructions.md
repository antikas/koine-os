---
name: Koine-OS Copilot Instructions Template
description: Template root context file for Copilot instances, thin, progressive-loading, reference-based
type: template
tags:
  - type/template
  - project/koine-os
  - runtime/copilot
aliases:
  - Copilot Instructions Template
  - copilot-instructions.md template
---

<!--
THIS FILE IS A TEMPLATE. Copy to .github/copilot-instructions.md in a new instance and fill in the placeholders marked <PLACEHOLDER>.

This file is what Copilot loads into every chat and agent session. It must stay thin. Everything that is not universally relevant to the team belongs in .github/instructions/*.instructions.md files with applyTo: globs, not here.

The thin-root principle is non-negotiable. A root instructions file that grows past ~60 lines is a smell and will be flagged by the context-architecture Tier 1 reviewer.
-->

# <TEAM NAME>: Koine-OS Instance

This is a Koine-OS instance. The method, prompts, and templates live under `koine-os/`. Read `koine-os/README.md` first to orient.

## What this team does

<ONE PARAGRAPH describing the team's purpose and primary outputs. Keep it tight, the team's detailed context lives in nested instructions files, not here.>

## Runtime

- **Runtime:** GitHub Copilot in VS Code
- **Model:** <Claude / GPT / other. name explicitly>
- **Adapter:** `koine-os/adapters/copilot/`
- **Koine-OS version snapshot:** see `koine-os-instance.md` at the instance root

## The Koine Loop

Every significant output follows the Koine Loop. The sequence on this runtime is:

1. Invoke `/koine-plan-first` with a task description. This produces a plan file in `plans/YYYY-MM-DD-<topic>/plan.md`. Review and edit the plan before executing.
2. Invoke `/koine-execute-plan plans/YYYY-MM-DD-<topic>/plan.md`. Agent mode reads the plan, invokes the generator, writes the draft to a file.
3. The plan file names the reviewers. Invoke each reviewer in turn; each writes a critique file.
4. If any reviewer fails, revise the draft and re-run the failed reviewer. Loop until clean.
5. When all reviewers pass, promote the final draft from `plans/` to its permanent path named in the plan.

Full details: `koine-os/method/the-koine-loop.md`.

## Knowledge discipline

This instance runs the twelve knowledge disciplines documented in `koine-os/method/knowledge-discipline.md`. The forcing function for this instance is:

**Forcing function:** <NAMED RITUAL, e.g., "the weekly team sync", "the fortnightly retro", "every feature launch", "every ADR review meeting">
**Trigger:** <UNAMBIGUOUS STATEMENT, e.g., "when a feature ships, the repo is updated before the feature is marked shipped in Linear">
**Registered owners:** see `status/dashboard.md`

## Navigation

- **Method reference:** `koine-os/method/`
- **Current state:** `status/dashboard.md`. read first in every session
- **Active threads:** see dashboard
- **Daily log:** `daily/YYYY-MM-DD.md`
- **Audit trail of recent Koine Loop work:** `plans/`
- **Team-area context:** `.github/instructions/*.instructions.md`. loaded automatically by `applyTo:` globs when you work on files in the relevant area

## Team members and handles

<NAMED PEOPLE with tool handles, GitHub, Slack, email. Keep it short. If the team grows past ~10 people, move this to a dedicated instructions file.>

## What NOT to put in this file

- Detailed team-area context (goes in `.github/instructions/*.instructions.md` with `applyTo:` globs)
- Current status (goes in `status/dashboard.md`)
- Historical decisions (goes in the team's ADR log or equivalent)
- Customer or stakeholder detail (goes in scoped instructions files)
- Long-form documentation (goes in `koine-os/method/` or the team's own docs)

This file stays thin by design. If you are tempted to add a fifth section, add an instructions file instead.
