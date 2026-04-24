---
description: Root context for the Perivale Data Platform Lab, loaded on every Copilot session in this repository
---

# Perivale Data Platform Lab, root context (Copilot runtime)

Thin root context for the Perivale Data Platform Lab's Koine-OS instance on GitHub Copilot. Copilot loads this file on every session. Nested context loads via `applyTo:` globs on the files in `.github/instructions/`.

## The lab

Four-person data platform lab inside a larger data organisation at a UK-scale asset manager. The lab builds and maintains reference data products, runs the data contract review pipeline, and stewards the pattern catalogue the wider platform adopts.

### Members

- **Aria Okonkwo**, lab lead. Owns team context, method compliance, the monthly platform governance meeting. Handle: `@aria`.
- **Tomasz Weiss**, data engineer. Owns reference implementations, SQL and dbt conventions. Handle: `@tomasz`.
- **Priya Raman**, governance analyst. Owns pattern catalogue, decision log, readiness tracker. Handle: `@priya`.
- **Callum Diaz**, reference-implementation engineer. Owns data contracts register, data product specification template, consumer onboarding. Handle: `@callum`.

## Method

The lab runs Koine-OS. The authoritative method reference is [koine-os/method/00-overview.md](koine-os/method/00-overview.md). Every significant artefact goes through the Koine Loop. On Copilot, the Koine Loop is driven by the two-prompt pattern: `/koine-plan-first` produces the plan file, then `/koine-execute-plan` reads it and runs the generator plus reviewers.

## Ownership

Skill and area ownership is recorded in [governance/ownership-registry.md](governance/ownership-registry.md). Every skill has a named owner and a named deputy.

## Status

Volatile lab state lives in [status/dashboard.md](status/dashboard.md). Read it first in every session.

## Domain areas

Nested instructions files load progressively via `applyTo:` globs. Pointers:

- **`data-contracts/**`**, see `.github/instructions/data-contracts.instructions.md`.
- **`reference-implementations/**`**, see `.github/instructions/reference-implementations.instructions.md`.
- **`governance/**`**, see `.github/instructions/governance.instructions.md`.
- **`patterns/**`**, see `.github/instructions/pattern-catalogue.instructions.md`.

## Prompts and skills

The pack's generators and reviewers are wrapped as Copilot prompts under `.github/prompts/`. Each wrapper is thin and points at a source neutral prompt under `koine-os/prompts/` or `koine-os/prompts/reviewers/`. See [koine-os/adapters/copilot/README.md](koine-os/adapters/copilot/README.md) for the wrapping pattern.

The two-prompt pattern that replaces Claude Code's plan mode is provided by the adapter as `plan-first.prompt.md` and `execute-plan.prompt.md`, installed at `.github/prompts/`.

## Conventions

- **Plans:** every significant output is produced inside a `plans/YYYY-MM-DD-<topic>/` folder. The plan file names the generator, the inputs, the reviewers.
- **Daily log:** append-only at `daily/YYYY-MM-DD.md`.
- **Learnings:** cross-cutting lessons go to `learnings/` with their own INDEX.
- **Archive, not delete:** superseded content moves to `archive/` with a provenance header.
- **Delta notation:** every knowledge-touching commit uses ADDED / MODIFIED / REMOVED with a one-line reason.

## Forcing function

The lab's primary forcing function is the **monthly platform governance meeting**, cascading over three disciplines per firing: the gap report, the pattern catalogue refresh, and the contract change log review. See [governance/forcing-function.md](governance/forcing-function.md).
