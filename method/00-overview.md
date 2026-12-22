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

This document is the at-a-glance map of how the pack works. It names the five stages, the cross-cutting principles, and the operating rhythm; deeper documents in this folder unpack each one.

Think of the pack as a factory for team operating systems. Given a real team, it produces a working operating system fit for that specific team's domain, the AI tools the team uses, and the people involved. The factory runs in five stages, plus two principles (knowledge discipline, intent-readiness separation) that apply to every stage and one operating rhythm (the Koine Loop) that drives every significant output.

## The five stages

1. **Artefact archaeology:** map what the team actually produces, who consumes it, what context each artefact needs, and where that context currently lives. Output: a list of candidate skills, candidate context files, and candidate tacit-knowledge interviews. See [01-artefact-archaeology.md](01-artefact-archaeology.md).
2. **Bus-factor audit:** for each team member, ask what would be lost if they disappeared tomorrow. The highest-damage losses are the highest-value skill candidates, because they are also the team's continuity risks. When teams ask "why adopt this", the answer that lands is not productivity. It is continuity. See [02-bus-factor-audit.md](02-bus-factor-audit.md).
3. **Minimum viable OS:** ship three to five skills. Not thirty. A thin root context file, a small set of generators with reviewer pairs, one forcing function, ownership assigned. Stop there. See [03-minimum-viable-os.md](03-minimum-viable-os.md).
4. **Forcing-function handoff:** tie OS updates to a ritual the team already has to do and cannot skip. Without a forcing function the OS is a to-do list that someone will eventually stop touching. See [04-forcing-function-handoff.md](04-forcing-function-handoff.md).
5. **Factory feedback loop:** after four weeks and every four weeks thereafter, review the instance. Which skills got invoked? Which did not? What generic patterns should be lifted back into the core? See [05-factory-feedback-loop.md](05-factory-feedback-loop.md).

## Cross-cutting principles

These apply across every stage and every instance. They are not optional and they are not negotiable per-team.

- **Knowledge discipline:** twelve small rules about how the team's documentation is organised, from single-source-of-truth at one end to forcing-function discipline at the other. They are the write-time hygiene rules that stop a team OS from rotting over time. See [knowledge-discipline.md](knowledge-discipline.md) for the full list with definitions.
- **Intent and readiness are separate states:** a thing being decided is not the same as a thing being available. Most teams conflate the two and lose the trust of the people they serve when "decided" turns out not to mean "usable". The pack tracks both separately, exposes the gap between them, and ties the gap report to a regular team ritual. See [intent-readiness-separation.md](intent-readiness-separation.md).

## Optional core principles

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

Future derivative packs may surface additional optional principles. The mechanism is the durable contribution; any specific principle is the first instance of it.

## The Koine Loop

The operating rhythm of every significant output in the pack:

> **prompt → create → review → adjust → (loop until clean)**

Every generator ships with at least one reviewer. All iterations are committed as durable artefacts under `plans/YYYY-MM-DD-topic/`. The final clean output is promoted out of `plans/` to its permanent home. See [the-koine-loop.md](the-koine-loop.md).

## How the stages connect to the pack's contents

- Stage 1 uses `prompts/bootstrap-interview.md` and `prompts/artefact-archaeology.md`, plus `templates/artefact-map.md`
- Stage 2 uses prompts generated from the same interview, plus `templates/skill-candidate.md`
- Stage 3 uses `templates/context-hierarchy.md`, `templates/frontmatter.md`, and whichever adapter wires the result into the target runtime (`adapters/claude-code/`, `adapters/codex/`, `adapters/antigravity/`, or `adapters/copilot/`)
- Stage 4 uses `templates/forcing-function-registry.md`
- Stage 5 uses `prompts/extract-learning.md` and `templates/plans-folder-convention.md`

## Stop points

The team lead reviews each stage handoff. Check whether the lead has already accepted this version and the proposed next stage. Reuse that decision within scope. A draft revision inside an approved stage needs another human decision only when the plan requires one or the scope changes. The handoff uses these records.

- Producing plan files at each stage boundary, committed to `plans/`, that the team lead must explicitly approve before the next stage begins
- Tier 1 reviewers running at Stage 3 (MVO ready for dog-fooding), Stage 4 (forcing function and handoff ready for live use), and Stage 5 (feedback loop has produced at least one core change candidate)

## What this method refuses to do

- **It will not produce thirty skills on day one:** MVO is three to five. Anyone asking for more has misunderstood the method.
- **It will not ship a generator without a reviewer:** Every generator is paired. The Koine Loop is non-negotiable.
- **It will not ship an OS without a forcing function:** An instance without a ritual-bound update trigger is dead on arrival and will be flagged by the ownership and forcing function Tier 1 reviewer.
- **It will not guess:** The method interviews. It asks the team lead, captures the answers, and works from what the team said, not from a template of what similar teams usually look like.
- **It will not treat Stage 5 as optional:** Stage 5 is the stage that distinguishes a factory from a template.

## Runtime and domain neutrality

The method itself works regardless of which AI tool you use (Claude Code, Codex, Antigravity, GitHub Copilot, future tools) and regardless of what kind of team you have (PM, architecture, data, legal, research, ops, anything). Tool-specific bits live in the adapters folder; team-specific bits live in your own instance and the worked examples; the method itself is neutral.

How the neutrality rule is applied to different surfaces of the pack (architectural surfaces are strictly checked; editorial surfaces allow worked examples) is documented in `prompts/reviewers/runtime-neutrality-reviewer.md` under the *two-layer rule*.
