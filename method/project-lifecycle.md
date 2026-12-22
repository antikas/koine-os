---
name: Project Lifecycle, incubation, graduation, operation
description: The cross-cutting Koine-OS method for how a project moves from thinking to built thing without the operating system ceasing to be the brain. Projects incubate as thinking inside the OS, graduate to a build repository by seeding rather than evacuating, and operate with the repo as source of built truth while the OS holds the reasoning, closed back into the brain by federation over prose, code, and data.
type: method
tags:
  - type/method
  - project/koine-os
  - domain/knowledge-management
  - topic/project-lifecycle
  - topic/seeding
  - cross-cutting
aliases:
  - Project Lifecycle
  - Incubation and Graduation
  - Seeding Method
  - Graduation is not evacuation
---

# Project Lifecycle: incubation, graduation, operation

## Why this document exists

A team operating system is **upstream** of the repositories it produces. Projects are not born as repositories; they are born as *thinking* (an idea, a design exploration, a plan, a set of decisions) inside the OS's knowledge base. Only when the thinking is ready does a project *graduate* to a build repository.

Without a clear lifecycle, graduation degrades into one of two failures:

- **Evacuation:** the artefacts move to the repository and the OS is left holding thin pointers, so the brain becomes a mere *index of repositories*. The reasoning that birthed the project (the *why*, the rejected options, the cross-project connections) is lost from the place that is supposed to remember it.
- **Duplication:** the content lives in both the OS and the repository, the two drift, and SSOT rots.

This method defines how a project moves from thinking to built thing while **the OS stays the brain**. The load-bearing slogan: **graduation is not evacuation.**

## The role rule (the partition)

Every piece of project content is partitioned by one question:

> **Does this *ship with the build*, or is it the *reasoning about the build*?**

- **Ships-with-the-build -> the repository, as SSOT.** Code, data, and the canonical documents that are *part of the product*: a reference architecture's artefacts, a runtime spec, principles carried as runtime context, the README, schemas.
- **Reasoning-about-the-build -> the OS, permanently.** The why, the strategy, design exploration, research, decisions, the planning, the build audit trail, and the cross-project connections. Born in the OS and *kept* there. Never stubbed away.
- **The bridge.** The OS holds a thin project surface that points to the repository; **federation** indexes the repository back into the brain so recall reasons over the built reality, not just notes about it.

**Dual-role artefacts** (a document that both incubates as thinking *and* ships as a deliverable, such as a specification): at graduation the artefact's SSOT moves to the repository because it ships, while the OS keeps the design rationale and decisions that birthed it. The artefact graduates; its lineage stays.

## The lifecycle

1. **Incubate:** the project exists as thinking in the OS (`projects/<name>/`, plans, research, decisions) *before* it is a repository. This is where it is shaped, planned, and pressure-tested.
2. **Graduate (seed):** create the repository and **seed** it by copying forward the ships-with-the-build artefacts. The OS **keeps** the incubation lineage; it is not stubbed out. SSOT now splits by the role rule.
3. **Operate:** the repository is SSOT for the built thing; the OS project surface points to it; **federation indexes the repository (prose, code, and data)** back into the brain; and the OS remains the place where the *next* increment and cross-project thinking incubate. The seed flows OS -> repo once at birth; federation flows repo -> brain continuously.

## The sequencing rule (the load-bearing constraint)

**Do not reduce the OS's projection of a graduated artefact to a bare pointer until federation can index the repository.** A bare stub before federation exists is *premature evacuation*: the brain goes blind to the artefact because it can no longer read it anywhere. Until federation closes the loop, keep a **substantive projection** (an abstract that forwards to the repository) or retain the full content. Use a bare pointer only once federation makes the repository recall-able.

**Federation is therefore a precondition of clean graduation, not an optional enhancement.** Graduating content the brain cannot index is evacuation by another name. The brain must be aware of *all* graduated projects and the **code and data** within them, not only their prose, or recall silently under-serves the team.

## Anti-patterns

- **OS-as-mirror:** treating the knowledge base as a thin index of repositories. The OS is the incubator and the brain, not a directory listing.
- **Evacuation:** graduating the deliverable *and* the reasoning, leaving the OS hollow.
- **Premature stubbing:** bare-pointering before federation indexes the repository, blinding the brain.
- **Dual-home drift:** keeping full content in both places "to be safe"; the copies diverge and SSOT rots.
- **Graduating code and data without federation:** the brain stays unaware of the actual built reality.

## Relationship to the knowledge disciplines

This method defines how **SSOT** (Discipline 1 in [knowledge-discipline.md](knowledge-discipline.md)) applies across the OS-to-repository boundary: the role rule decides which side is the source. It composes with the **sources inbox** (raw material enters the OS, is compiled, and may later seed a repository), **archive-not-delete** (superseded incubation thinking is archived, not erased), and **[intent-readiness separation](intent-readiness-separation.md)** (a project graduates when its intent is ready, not when someone is impatient).
