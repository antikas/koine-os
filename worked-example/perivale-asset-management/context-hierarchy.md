---
name: Perivale Data Platform Lab, context hierarchy
description: The proposed context layout for the lab's Koine-OS instance, root context plus four nested areas, with the 5-minute navigability test worked through three sample queries
type: context-hierarchy
tags:
  - type/context-hierarchy
  - project/koine-os
  - worked-example
  - stage/3
aliases:
  - Perivale Context Hierarchy
---

# Perivale Data Platform Lab, context hierarchy

Produced during Stage 3 (Minimum Viable OS) for the lab's Koine-OS instance. Names what goes in the root context file and what goes in nested files, and tests the layout against plausible queries.

## Layout

```
perivale-data-platform-lab/
├── AGENTS.md                          # shared runtime-neutral root context (Claude Code via CLAUDE.md import, Codex natively, Antigravity via plugin or CLI rules, Copilot via .github/copilot-instructions.md pointer)
├── CLAUDE.md                          # thin Claude Code shim; imports @AGENTS.md
├── .github/
│   ├── copilot-instructions.md        # thin Copilot pointer shim
│   └── instructions/
│       ├── data-contracts.instructions.md       # applyTo: data-contracts/**
│       ├── reference-implementations.instructions.md # applyTo: reference-implementations/**
│       ├── governance.instructions.md           # applyTo: governance/**
│       └── pattern-catalogue.instructions.md    # applyTo: patterns/**
├── koine-os/                          # snapshotted pack core
├── data-contracts/
├── reference-implementations/
├── governance/
├── patterns/
├── templates/
├── plans/
├── daily/
├── learnings/
├── status/
└── archive/
```

The concrete root and nested context files are filled in under [root-context/](root-context/) and [nested-context/](nested-context/).

## What goes in the root

The root file is deliberately thin. The pack's method reviewer checks that the root file is navigable in under a minute of reading. The lab's root context carries:

- **Team profile:** four named members with handles, one line each on what they own.
- **Method reference:** a pointer to `koine-os/method/00-overview.md` so any session starts with the method loaded.
- **Ownership pointer:** a pointer to `governance/ownership-registry.md` where skill and area ownership is recorded.
- **Status dashboard pointer:** a pointer to `status/dashboard.md` so every session reads the volatile state first.
- **One-line summary of each domain area:** data contracts, reference implementations, governance, pattern catalogue.

The root file does **not** carry:

- The full ownership registry. That lives in its own file and is pointed at.
- The method content. That lives in the snapshotted pack core under `koine-os/method/` and is pointed at.
- The status dashboard content. That lives in `status/dashboard.md` and is pointed at.
- Domain-specific context. That lives in nested instructions files.

## What goes in each nested area

Four nested areas, shown under `nested-context/` as Copilot `applyTo:` files. On the other runtimes, the same area context sits in each runtime's native scoping mechanism: nested `CLAUDE.md` files in area folders for Claude Code, nested `AGENTS.md` files in area folders for Codex, and the nearest project `AGENTS.md` for Antigravity.

### `data-contracts/**`

Loads when anything under `data-contracts/` is active. Carries:

- The contracts register conventions.
- The consumer register shape.
- The breaking-change taxonomy (what counts as breaking, what does not).
- The review pipeline pointers (which reviewer to invoke for which kind of change).

### `reference-implementations/**`

Loads when anything under `reference-implementations/` is active. Carries:

- The SQL and dbt conventions.
- The materialisation decision tree.
- The testing conventions (what tests every model must have, what tests are optional).
- Pointers to blessed patterns that inform implementation shape.

### `governance/**`

Loads when anything under `governance/` is active. Carries:

- The decision log conventions (how ADRs are numbered, what sections are required).
- The readiness tracker conventions (how state transitions are recorded).
- The gap report conventions (what categories the report must cover).
- Pointers to the forcing function (the monthly platform governance meeting).

### `patterns/**`

Loads when anything under `patterns/` is active. Carries:

- The promotion criteria (how a candidate becomes blessed).
- The pattern ADR shape.
- The migration path conventions.
- The reference-implementation pairing rule (every blessed pattern has a reference implementation).

## 5-minute navigability test, worked queries

The test from `method/knowledge-discipline.md` discipline 6: can a newcomer or an agent, starting from a question, reach the right guidance in under five minutes? Three queries:

### Query 1, "A downstream team wants to adopt `holdings-current`. What do I give them?"

Path through the pack:

1. Root context names the data contracts area and points at `data-contracts/register.md`.
2. Register points at the specific contract for `holdings-current`.
3. Contract points at the consumer onboarding template at `templates/consumer-onboarding.md`.
4. Onboarding template names the four items the adopter's lead needs: the spec, the contract, the consumer obligations, the escalation path.

Under two minutes from question to answer. Pass.

### Query 2, "We've seen the same pattern three times across recent specs. How do I promote it?"

Path:

1. Root context names the patterns area and points at `patterns/catalogue.md`.
2. Catalogue points at `patterns/candidates/` and the promotion criteria.
3. Promotion criteria names the ADR shape and the reference-implementation requirement.
4. The `bless-pattern` skill invocation produces the draft ADR via the Koine Loop.

Under four minutes from question to action. Pass.

### Query 3, "A contract change is proposed. Who is affected and what happens next?"

Path:

1. Root context names the data contracts area.
2. Nested instructions file for `data-contracts/**` names the review pipeline and the `review-data-contract` skill.
3. The skill invocation takes the proposed change and the consumer register as input.
4. The skill produces the review artefact with breaking-change assessment, affected consumers, and migration path.

Under three minutes. Pass.

## What fails the test, and why the layout was chosen to prevent it

Layouts that would fail:

- **A monolithic root.** If the decision log conventions, the SQL conventions, and the promotion criteria all lived in the root file, a reader would have to scan the whole root to find any one of them. Fails after the root passes ~300 lines.
- **Unnested domain areas.** If `data-contracts/`, `reference-implementations/`, `governance/`, and `patterns/` all loaded their full context on every session, the context window would be spent on irrelevant domains. Fails when any one domain's content grows beyond a few files.
- **INDEX-less deep folders.** If `data-contracts/` has 30 contracts and no `INDEX.md`, a reader cannot find the right contract quickly. Fails on the first folder to exceed ~5 files.

The proposed layout avoids all three by splitting the root into a thin pointer file, nesting each domain's context in its own `applyTo:` file, and using `INDEX.md` inside each domain folder with more than five items. See `method/knowledge-discipline.md` discipline 6 for the INDEX drill-down rule.

## Open items

- **Ownership registry format.** Proposal: a single markdown file with one row per skill or area, four columns (name, owner, deputy, last reviewed). Decided informally at the Stage 3 planning session; to be codified at the first forcing-function cycle.
- **`applyTo:` glob for cross-area artefacts.** Artefacts that span two areas (for example, a pattern that applies across contracts and reference implementations) are handled by loading both areas' nested files rather than inventing a new glob. To be reviewed at the four-week Stage 5 run.
