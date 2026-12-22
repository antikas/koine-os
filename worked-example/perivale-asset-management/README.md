---
name: Perivale Asset Management Data Platform Lab, worked example
description: The pack's end-to-end worked example, a fictional four-person data platform lab demonstrating every Koine-OS stage and every layer of the pack, from artefact map through Koine Loop run
type: worked-example
tags:
  - type/worked-example
  - project/koine-os
  - domain/data-platform
aliases:
  - Perivale Example
  - Perivale Data Platform Lab
---

# Perivale Asset Management Data Platform Lab

## This is fiction

Perivale Asset Management, the Data Platform Lab, and the four colleagues named below are invented. No real company exists under this name. Every URL in this example is `example.com`. Every dataset reference is fictional. Every figure is obviously made up.

This example exists so a reader coming to Koine-OS for the first time can see every stage of the method running on a plausible-looking team, without the content being lifted from any real practitioner's work. Read it to understand the method. Do not copy its files into your own instance: after you understand the method here, fork the pack and run the bootstrap interview against your own team. Your real team's outputs are what your instance should be built from, not Perivale's.

## The team

The Perivale Data Platform Lab is a four-person team inside a larger data organisation at a UK-scale asset manager. The lab's remit is to build and maintain reference data products, run the review pipelines around data contracts and blessed patterns, and drive the governance standards that the rest of the platform adopts.

- **Aria Okonkwo**, lab lead. Senior practitioner. Owns team context, method compliance, and the monthly platform governance meeting.
- **Tomasz Weiss**, data engineer. Owns reference implementations (dbt models, materialisations, tests) and the SQL conventions.
- **Priya Raman**, governance analyst. Owns the pattern catalogue, the decision log, and the readiness tracker.
- **Callum Diaz**, reference-implementation engineer. Owns the data contracts register and the data product specification template.

All four are invented. If these names resemble anyone you know, that is coincidence.

## What this example demonstrates

Read these files in order if you want to follow the method's progression:

1. [artefact-map.md](artefact-map.md), Stage 1 output. What the lab produces and who consumes it.
2. [context-hierarchy.md](context-hierarchy.md), Stage 3 supporting artefact. The proposed Koine-OS context layout.
3. [root-context/](root-context/), filled-in root context files for the lab's four runtimes (shared `AGENTS.md` plus thin per-runtime shims).
4. [nested-context/](nested-context/), filled-in nested instructions files scoped by team area.
5. [candidate-skills/](candidate-skills/), five skills that would land in the MVO, each with generator and reviewer outlines.
6. [forcing-function.md](forcing-function.md), Stage 4 output. The monthly platform governance meeting that cascades over three disciplines.
7. [koine-loop-run/](koine-loop-run/), one complete Koine Loop run, specifying the `holdings-current` reference data product end to end: plan, first draft, two reviews, revised draft, final.

Each file can stand on its own if you want to sample instead of reading linearly.

## What is deliberately not here

- **No bus-factor audit output.** Stage 2 is named in the artefact map's context gap list but not demonstrated as its own artefact.
- **No worked intent-readiness tracker or decision log.** The `readiness-gap-report` skill describes how the lab produces one; the artefact itself is left for an adopter to fill in with real team state.
- **No Stage 5 cross-instance lift demonstrated.** Stage 5 produces cross-instance learnings that get lifted from `learnings/` of multiple running instances into the pack core via the `extract-learning` skill. A synthetic instance cannot demonstrate Stage 5 honestly: there is only one instance to compare against, and a fabricated cross-instance lift would teach the wrong shape (it would suggest the pack-builder invents the lift rather than waits for genuine cross-instance signal). An adopter looks in their own running instance's `learnings/` directory and the `extract-learning` skill output, surfaced quarterly to the pack maintainers, for the shape Stage 5 actually produces.
- **No installable pack delivery.** This example is for reading, not adoption.

If you want to go further than reading, fork the Koine-OS repo, run the bootstrap interview prompt against your own team, and produce your own artefact map. Do not copy Perivale's files into production use, the fiction is meant to make the method legible, not to double as a template.
