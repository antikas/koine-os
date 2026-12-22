---
name: Koine-OS Architecture Overview
description: Complete cold-reader overview of the Koine-OS architecture, covering the five stages, twelve disciplines, Koine Loop, project lifecycle, instruction stack, delivery contract, three-layer separation, and companion repositories
type: guide
tags:
  - type/guide
  - project/koine-os
  - scope/architecture
aliases:
  - Architecture Overview
  - Koine-OS Architecture
---

# Koine-OS architecture overview

This guide explains how Koine-OS works from first principles for a reader with no prior context. It shows how the method, knowledge disciplines, instruction layers, runtime contracts, and companion repositories fit together as one operating system for human-agent teams.

## Vocabulary

- **Team OS (instance)** is a team's forked repository holding its shared context, knowledge registers, skills, and governance rituals.
- **Generator** is a runtime-neutral prompt that drafts one named artefact from declared inputs.
- **Reviewer** is a paired prompt that audits a generator's draft against explicit pass/fail criteria.
- **Koine Loop** is the operating rhythm that turns a brief into a reviewed artefact: plan, generate, review, revise, and promote.
- **Forcing function** is an existing team ritual that triggers operating-system updates on a fixed cadence so the OS does not rot.
- **Harness port** is the adapter boundary through which workflows invoke an AI runtime without depending on vendor-specific syntax.
- **Delivery capability contract** is the schema a runtime uses to declare what hooks, tools, and isolation features it supports.

## What problem Koine-OS solves

AI models have collapsed the cost of producing a first draft, shifting the team's scarce resource from drafting to judging. Teams that bolt AI onto unchanged processes produce more drafts, including plausible-looking errors that slip past review. Teams that capture context once, draft against it, audit drafts against named criteria, and tie maintenance to existing rituals compound quality over time.

Koine-OS is a copy-and-own pack of markdown methods, prompts, templates, contracts, and runtime adapters. There is no server to host and no binary to install. A team copies the pack into its own repository, runs a structured bootstrap, and owns the resulting operating system.

## The five-stage factory

Koine-OS builds a team operating system in five ordered stages, documented in [../method/00-overview.md](../method/00-overview.md):

1. **Artefact archaeology ([../method/01-artefact-archaeology.md](../method/01-artefact-archaeology.md)):** map what the team already produces, who consumes each artefact, and where the supporting context lives.
2. **Bus-factor audit ([../method/02-bus-factor-audit.md](../method/02-bus-factor-audit.md)):** rank candidate skills by continuity risk, asking what knowledge would be lost if a key person left tomorrow.
3. **Minimum viable OS ([../method/03-minimum-viable-os.md](../method/03-minimum-viable-os.md)):** ship three to five paired skills, a thin root context file, named owners, and one forcing function, then stop expanding until the loop runs in practice.
4. **Forcing-function handoff ([../method/04-forcing-function-handoff.md](../method/04-forcing-function-handoff.md)):** bind OS updates to a recurring meeting or delivery ritual that the team already cannot skip.
5. **Factory feedback loop ([../method/05-factory-feedback-loop.md](../method/05-factory-feedback-loop.md)):** review the running instance every four weeks to prune unused skills and lift generic patterns back into the core method.

## The twelve knowledge disciplines

Stateless AI sessions lose context every time a chat ends. Koine-OS treats documentation as infrastructure through twelve cross-cutting disciplines in [../method/knowledge-discipline.md](../method/knowledge-discipline.md), grouped into four mutually reinforcing layers:

- **Trustworthy history:** single source of truth (Discipline 1), archive-not-delete with provenance headers (Discipline 2), and delta-notated commit messages using ADDED, MODIFIED, and REMOVED (Discipline 3).
- **Navigability:** required YAML frontmatter (Discipline 4), nested `INDEX.md` drill-down maps passing a five-minute navigability test (Discipline 6), and a volatile-state status dashboard read first in every session (Discipline 7).
- **Compounding knowledge:** append-only daily logs (Discipline 5), cross-cutting learnings with their own index (Discipline 8), and a sources inbox where raw material is compiled before working prompts read it (Discipline 9, backed by [../prompts/compile-source.md](../prompts/compile-source.md)).
- **Ongoing alignment with reality:** ritual-bound forcing functions (Discipline 10), intent-readiness separation tracking decisions separately from operational availability (Discipline 11, [../method/intent-readiness-separation.md](../method/intent-readiness-separation.md)), and work-record versus durable-knowledge separation (Discipline 12, backed by [../prompts/capability-project.md](../prompts/capability-project.md)).

Discipline 12 closes the output boundary: dated plans and build logs record what happened in order, while capability docs hold what is true right now. At the close-out of capability-changing work, the team projects durable facts out of the work-record into a current-state doc and links the work-record to it.

## The Koine Loop

Every significant artefact moves through the same loop, defined in [../method/the-koine-loop.md](../method/the-koine-loop.md):

1. Write a plan file under `plans/YYYY-MM-DD-<topic>/plan.md` naming the generator, inputs, reviewers, output path, and iteration cap.
2. Run the generator to produce `draft-v1.md`.
3. Run the paired Tier 1 and domain reviewers to produce structured `PASS` or `FAIL` verdicts with findings.
4. Revise the draft until every required reviewer passes.
5. Promote the clean artefact to its permanent home and leave the plan folder as the audit trail.

Generators never ship without paired reviewers. Keeping plan, draft, and review files on disk makes quality reviewable by both humans and agents.

## Project lifecycle: incubate, graduate, operate

A team OS sits upstream of the build repositories it spawns. [../method/project-lifecycle.md](../method/project-lifecycle.md) defines how a project moves from early thinking to a running codebase without hollowing out the OS:

1. **Incubate:** early ideas, design trade-offs, research, and plans live in the OS before a build repository exists.
2. **Graduate (seed):** when the design is ready to build, create the repository and seed it with artefacts that ship with the product (code, schemas, runtime specs, README). Keep the design rationale, rejected options, and cross-project lineage in the OS.
3. **Operate:** the build repository is the single source of truth for built reality; the OS holds ongoing reasoning and next-increment planning; federation indexes the repository back into shared recall so the brain sees built code and data as well as prose.

The governing constraint is sequencing: never reduce an OS projection to a bare pointer before federation can index the target repository, or the team OS goes blind to the built system.

## Four-layer instruction stack

Teams often run more than one AI tool across laptops, IDEs, and automated build runners. [../method/instruction-inheritance.md](../method/instruction-inheritance.md) keeps instructions from diverging across tools with four layers:

1. **Universal core file:** one short document owning cross-project rules, owner gates, and decision discipline.
2. **Repository `AGENTS.md`:** one runtime-neutral file per repository owning project facts, boundaries, build commands, and local rules.
3. **Thin per-runtime shims:** provider-specific entry points (`CLAUDE.md` importing `@AGENTS.md`, Codex hooks and router, Antigravity desktop plugin or CLI rules, Copilot `.github/copilot-instructions.md` and `applyTo:` files) carrying mechanics only and zero duplicated prose.
4. **Shared `.agents/skills/` tree:** one canonical directory of thin skill wrappers pointing at the neutral prompts in `prompts/`, reachable by every runtime.

Standing behaviour rules live in Layers 1 and 2, never solely in vendor auto-memory. Isolated subagents and other runtimes do not read one tool's private memory store.

## Three layers: logic, enforcement, and tools

To stay portable as harnesses and models change, [../method/harness-decoupling.md](../method/harness-decoupling.md) separates every workflow into three strict layers:

- **Logic:** the deterministic sequence of steps, domain rules, and required evidence. Written once and independent of which AI tool executes it.
- **Enforcement:** gates, validators, schemas, and tests that inspect prerequisites and evidence, then pass or refuse without embedding workflow sequencing.
- **Tools:** variable execution mechanisms (agent harnesses, shells, trackers, file systems, model providers) reached behind a harness port.

Bounded or unattended sessions add **tool-server safety**: instead of raw shell and filesystem access, the session calls named, typed operations on an external tool server that checks policy on every call and stages human-approved actions outside the proposing session.

## Delivery capability contract

Runtimes differ in what hooks, tool protocols, subagent mechanisms, and trace formats they expose. Rather than scattering vendor branches across prompts, Koine-OS defines a declarative contract in [../contracts/INDEX.md](../contracts/INDEX.md):

- **Schema ([../contracts/delivery-capability-schema.md](../contracts/delivery-capability-schema.md)):** every runtime declares a typed capability descriptor.
- **Presets ([../contracts/presets/INDEX.md](../contracts/presets/INDEX.md)):** five named baselines (`full`, `ide-assisted`, `tool-only`, `minimal`, `custom-deployed`) reduce boilerplate.
- **Runtime profiles ([../contracts/runtime-profiles/INDEX.md](../contracts/runtime-profiles/INDEX.md)):** concrete descriptors for Claude Code, Codex, Antigravity (desktop and CLI), GitHub Copilot, and Claude Desktop.
- **Graceful degradation ([../contracts/graceful-degradation.md](../contracts/graceful-degradation.md)):** explicit fallback behaviour when a runtime lacks a capability, announced at session open, with a narrow refusal boundary when safety cannot be upheld.
- **Versioning ([../contracts/versioning.md](../contracts/versioning.md)):** semantic version negotiation between the composition layer and each runtime profile.

## Companion ecosystem

Koine-OS owns the team operating method, knowledge disciplines, prompts, and runtime contracts. Three public companion repositories cover adjacent operational concerns while keeping clean boundaries:

- **Work tracking ([pinax-tracker](https://github.com/antikas/pinax-tracker)):** file-backed, git-native backlog and work-item tracker used as the operational source of truth for live queues and task state.
- **Autonomous execution ([autobuild-factory](https://github.com/antikas/autobuild-factory)):** coordinated build factory that runs approved work queues through isolated builder seats, blind reviewers, and deterministic validators behind the harness port.
- **Enterprise memory and recall ([enterprise-brain-reference-architecture](https://github.com/antikas/enterprise-brain-reference-architecture)):** reference architecture for federating prose, code, and operational data across repositories into a governed retrieval layer.

Each companion is optional. A team can adopt Koine-OS alone in a single markdown repository and connect a tracker, build runner, or federated recall layer only when its scale warrants it.
