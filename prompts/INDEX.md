---
name: Generator Prompts Index
description: Index of the runtime-neutral generator prompts in the Koine-OS pack, plus a pointer to the reviewer prompts
type: index
tags:
  - type/index
  - project/koine-os
aliases:
  - Prompts Index
  - Generators Index
---

# Generator prompts

Runtime-neutral generator prompts. Each is invoked through one of the runtime adapters in [../adapters/](../adapters/) and produces a durable file artefact, never a chat transcript.

The entry-point prompt for a new adopter is [bootstrap-interview.md](bootstrap-interview.md); it produces the Stage 1 artefact map for a real team.

## Generators

- [bootstrap-interview.md](bootstrap-interview.md), the entry-point prompt for a fresh adoption. Interviews the team and produces the Stage 1 artefact map, candidate-skill list, and tacit-knowledge gap list.
- [artefact-archaeology.md](artefact-archaeology.md), Stage 1 generator: produce a structured artefact map from interview notes
- [skill-candidate-generator.md](skill-candidate-generator.md), Stage 2 generator: produce a bus-factor-ranked skill candidate list
- [intent-vs-readiness-reconciler.md](intent-vs-readiness-reconciler.md), Stage 3 generator: produce a gap report between current capability and stated intent
- [lifecycle-state-tracker.md](lifecycle-state-tracker.md), Stage 4 generator: maintain a state machine for any tracked artefact class
- [readiness-projector.md](readiness-projector.md), supporting generator: project readiness state forward from current evidence
- [extract-learning.md](extract-learning.md), Stage 5 generator: scan the last four weeks of plans and learnings for generic patterns
- [compile-source.md](compile-source.md), Discipline 9 reference implementation: read raw material from an instance's sources inbox, propose refined artefacts with provenance, register them in the nearest INDEX, archive the source on apply
- [capability-project.md](capability-project.md), Discipline 12 generator: project durable current-state capability documentation out of a closing work-record and link the work-record to it

## Reviewers

Every generator pairs with one or more reviewers, per the Koine Loop convention. The reviewer prompts live in [reviewers/](reviewers/), indexed at [reviewers/INDEX.md](reviewers/INDEX.md).

## Wrapping

For Claude Code: see [../adapters/claude-code/README.md](../adapters/claude-code/README.md).
For Codex: see [../adapters/codex/README.md](../adapters/codex/README.md).
For Antigravity: see [../adapters/antigravity/README.md](../adapters/antigravity/README.md).
For GitHub Copilot: see [../adapters/copilot/README.md](../adapters/copilot/README.md).
