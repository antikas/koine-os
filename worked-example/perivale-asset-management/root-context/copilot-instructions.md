---
description: Thin Copilot pointer shim for the Perivale Data Platform Lab, pointing to AGENTS.md and declaring Copilot mechanics
---

# Perivale Data Platform Lab - Copilot adapter

Read `AGENTS.md` at the repository root as the shared runtime-neutral root context for the fictional Perivale Data Platform Lab instance (team profile, method reference, ownership and status pointers, conventions, and forcing function). This file adds Copilot mechanics only.

## Domain areas

Nested instructions files load progressively via `applyTo:` globs. Pointers:

- **`data-contracts/**`**, see `.github/instructions/data-contracts.instructions.md`.
- **`reference-implementations/**`**, see `.github/instructions/reference-implementations.instructions.md`.
- **`governance/**`**, see `.github/instructions/governance.instructions.md`.
- **`patterns/**`**, see `.github/instructions/pattern-catalogue.instructions.md`.

## Prompts and skills

On Copilot, the Koine Loop is driven by the two-prompt pattern provided by the adapter as `plan-first.prompt.md` and `execute-plan.prompt.md` installed at `.github/prompts/`: `/koine-plan-first` produces the plan file, then `/koine-execute-plan` reads it and runs the generator plus reviewers.

The pack's generators and reviewers are wrapped as Copilot prompts under `.github/prompts/`. Each wrapper is thin and points at a source neutral prompt under `koine-os/prompts/` or `koine-os/prompts/reviewers/`. See [the Copilot adapter README](../../../adapters/copilot/README.md) for the wrapping pattern.
