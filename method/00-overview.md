---
name: Koine-OS Method Overview
description: The five stages of the Koine-OS method at a glance, with cross-cutting principles and the operating rhythm
type: method
tags:
  - type/method
  - project/koine-os
  - stage/overview
aliases:
  - Method Overview
  - Five Stages
  - Koine-OS Method
---

# The Koine-OS Method: Overview

Koine-OS is a factory. Given a team, any knowledge-work team, any size, any domain, it produces a team operating system fit for that team. The factory is a method in five stages, plus two cross-cutting principles (knowledge discipline and intent-readiness separation) and one operating rhythm (the Koine Loop).

## The five stages

1. **Artefact archaeology:** map what the team actually produces, who consumes it, what context each artefact needs, and where that context currently lives. Output: a list of candidate skills, candidate context files, and candidate tacit-knowledge interviews. See [01-artefact-archaeology.md](01-artefact-archaeology.md).
2. **Bus-factor audit:** for each team member, ask what would be lost if they disappeared tomorrow. The highest-damage losses are the highest-value skill candidates, because they are also the team's continuity risks. This is how the OS gets sold internally: not productivity, continuity. See [02-bus-factor-audit.md](02-bus-factor-audit.md).
3. **Minimum viable OS:** ship three to five skills. Not thirty. A thin root context file, a small set of generators with reviewer pairs, one forcing function, ownership assigned. Stop there. See [03-minimum-viable-os.md](03-minimum-viable-os.md).
4. **Forcing-function handoff:** tie OS updates to a ritual the team already has to do and cannot skip. Without a forcing function the OS is a to-do list that someone will eventually stop touching. See [04-forcing-function-handoff.md](04-forcing-function-handoff.md).
5. **Factory feedback loop:** after four weeks and every four weeks thereafter, review the instance. Which skills got invoked? Which did not? What generic patterns should be lifted back into the core? See [05-factory-feedback-loop.md](05-factory-feedback-loop.md).

## Cross-cutting principles

These apply across every stage and every instance. They are not optional and they are not negotiable per-team.

- **Knowledge discipline:** eleven sub-disciplines lifted from the author's working vault: SSOT, archive-not-delete, delta notation, frontmatter, append-only daily logs, learnings as first-class content, status dashboard, sources inbox, INDEX drill-down, forcing functions, intent-readiness separation. These are the write-time hygiene rules that stop an OS from rotting. See [knowledge-discipline.md](knowledge-discipline.md).
- **Intent and readiness are separate states:** every decision has a corresponding operational state; the gap between them is a first-class view tied to a governance ritual. This is the generalisation of a principle first named in *Architecture as Context*. See [intent-readiness-separation.md](intent-readiness-separation.md).

## Optional core principles (added 2026-04-13 from Phase 3 wave 1)

These primitives live in the core for any derivative pack to adopt, but no pack is required to use all four. The pack-builder declares which ones the instance uses in `koine-os-instance.md` frontmatter:

```yaml
optional-principles:
  - org-neutrality
  - unilateral-usability
  - cycles-first-class
  - findability-by-register
```

Each principle ships with a paired Tier 1 reviewer that fires when declared and reports `SKIPPED` otherwise. Other derivative packs that do not benefit from a given principle simply omit it from the list.

- **Org-neutrality:** skills reference teams abstractly via a single `org-context.md` file. Reorg becomes a one-file edit. Adopt when the audience spans multiple teams subject to reorganisation. See `prompts/reviewers/org-neutrality-reviewer.md` and `templates/org-context.md`.
- **Unilateral usability:** every cross-counterparty skill produces an artefact valuable to its author independent of counterparty response. Adopt when adoption is asymmetric. See `prompts/reviewers/unilateral-usability-reviewer.md`.
- **Cycles are first-class:** coordination templates support reciprocal and circular cases honestly with named-reciprocity and joint-sequencing affordances. Adopt when the pack's coordination domain has cycles in practice. See `prompts/reviewers/cycles-first-class-reviewer.md`.
- **Findability by register:** in-repo register convention alongside systems of record. Adopt when artefacts feed external systems with poor findability. See `prompts/reviewers/findability-register-reviewer.md` and `templates/registers-scaffold/`.

Future Phase 3 waves may surface additional optional principles from later derivative builds. The mechanism is the durable contribution; any specific principle is the first instance of it.

## The Koine Loop

The operating rhythm of every significant output in the pack:

> **prompt → create → review → adjust → (loop until clean)**

Every generator ships with at least one reviewer. All iterations are committed as durable artefacts under `plans/YYYY-MM-DD-topic/`. The final clean output is promoted out of `plans/` to its permanent home. See [the-koine-loop.md](the-koine-loop.md).

## How the stages connect to the pack's contents

- Stage 1 uses `prompts/bootstrap-interview.md` and `prompts/artefact-archaeology.md`, plus `templates/artefact-map.md`
- Stage 2 uses prompts generated from the same interview, plus `templates/skill-candidate.md`
- Stage 3 uses `templates/context-hierarchy.md`, `templates/frontmatter.md`, and whichever adapter wires the result into the target runtime (`adapters/claude-code/` or `adapters/copilot/`)
- Stage 4 uses `templates/forcing-function-registry.md`
- Stage 5 uses `prompts/extract-learning.md` and `templates/plans-folder-convention.md`

## Stop points

The method has explicit stop points at the end of each stage. Do not proceed without a human review. The pack enforces this by:

- Producing plan files at each stage boundary, committed to `plans/`, that the team lead must explicitly approve before the next stage begins
- Tier 1 reviewers running at Stage 3 (MVO ready for dog-fooding), Stage 4 (forcing function and handoff ready for live use), and Stage 5 (feedback loop has produced at least one core change candidate)

## What this method refuses to do

- **It will not produce thirty skills on day one:** MVO is three to five. Anyone asking for more has misunderstood the method.
- **It will not ship a generator without a reviewer:** Every generator is paired. The Koine Loop is non-negotiable.
- **It will not ship an OS without a forcing function:** An instance without a ritual-bound update trigger is dead on arrival and will be flagged by the ownership and forcing function Tier 1 reviewer.
- **It will not guess:** The method interviews. It asks the team lead, captures the answers, and works from what the team said, not from a template of what similar teams usually look like.
- **It will not treat Stage 5 as optional:** Stage 5 is the stage that distinguishes a factory from a template.

## Runtime and domain neutrality

The method itself is runtime-neutral (Claude Code, Copilot, future runtimes) and domain-neutral (PM, architecture, data, legal, research, ops, anything). Domain-specific content lives in instances and worked examples, never in the core method.

### Two layers, two strictness levels

The runtime-neutrality rule applies in two layers, with different strictness:

- **Architectural neutrality (strict):** every method document, neutral prompt, neutral reviewer, and template must be functional on any supported runtime. A reader following the pack on Claude Code and a reader following it on Copilot reach the same artefacts via different mechanics. Templates in particular are runtime-neutral because adopters copy them; an adopter on Copilot must not inherit Claude-Code-shaped placeholders.
- **Editorial colour (relaxed):** worked examples drawn from the author's lived practice are written in the runtime the author actually uses (Claude Code). The category covers the `/session-end` example in `method/knowledge-discipline.md` and the vault-instance pattern in `method/04-forcing-function-handoff.md`. Both are concrete demonstrations of the principle in the author's lived setup. They are not runtime canonicality; they are a practitioner showing their working. An adopter on Copilot reading these examples sees the *shape* of the discipline, then translates into Copilot mechanics via the adapter.

If a reader needs the runtime-neutral form of any author-vault example, the relevant Copilot construction lives in `adapters/copilot/`. If a reader is unsure whether something is architectural or editorial, the test is: would copying this verbatim into a Copilot instance work? If yes, it is architectural and must be neutral. If no, it is editorial and Claude Code colour is allowed.

The two-layer rule is enforced asymmetrically in the runtime-neutrality reviewer's checks. The reviewer FAILs on template leaks (architectural surface) and PASSes on author-vault worked examples in method and reviewer prose (editorial surface), provided the worked examples are recognisable as such.
