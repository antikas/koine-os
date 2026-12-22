---
name: Capability Doc Template
description: The content contract for a durable capability doc, the first-class current-state artefact a cycle or plan projects its durable knowledge into under Discipline 12 (work-record and durable-knowledge separation). Usable as a standalone doc or as a woven section inside an existing durable doc.
type: template
tags:
  - type/template
  - project/koine-os
  - cross-cutting
  - domain/knowledge-management
  - discipline/durable-projection
aliases:
  - Capability Doc Template
  - Durable Capability Doc
---

# Capability Doc Template

The durable, current-state home for *what a capability is and how it is demonstrated*: the materialised view that a work-record (a cycle or a plan) projects into at close-out under [work-record and durable-knowledge separation](../method/knowledge-discipline.md) (Discipline 12).

## Where it lives

A capability doc is **not** a fixed file type. It lives wherever the instance's durable knowledge lives, and it may be:

- **A standalone doc:** for example, `concepts/<capability>.md` in a knowledge base or `docs/architecture/<capability>.md` in a project repository.
- **A woven section inside an existing durable doc:** for example, a `## Resolution` worked-example block inside a canonical domain model document, where the demonstration sits next to the design claim.

What matters is the **content contract** below and the **placement rule**: it must live in the instance's *durable / shippable* layer, never in the *work-log* layer (`plans/`, `docs/cycles/`).

## The content contract (the six parts)

Every capability doc, standalone or woven, carries these six parts. Keep each tight; the doc is a projection, not an essay.

1. **What it is.** One paragraph: the capability in plain terms, and the problem it solves. A reader who knows nothing should grasp the point here.
2. **How it works.** The mechanism: the steps, the deterministic guarantees, and what is model-free versus model-bearing. Enough that a reader understands *why it is trustworthy*, not just *that it exists*.
3. **The worked example.** One concrete case carried end to end, ideally the hard case that makes the mechanism real. This is the part that separates a demonstration from a claim.
4. **How it is demonstrated.** The evidence and the **link to the runnable check** that re-derives it: the eval, the test, or the reference implementation. A current-state claim ("zero mis-merges", "crash-replay proven") is valid only when the cited artefact genuinely demonstrates it; an independent reviewer checks every such claim against the cited runnable artefact.
5. **Boundaries.** What the capability does *not* cover, the honest edges, and what is deferred. Prevents the doc from over-claiming.
6. **Provenance.** A pointer back to the work-record it was projected from (the cycle or plan), so the *how-we-got-here* is one hop away without polluting the current-state view. **Surface-separation exception:** when the durable doc is *public / shippable* and the work-record is *private* (for example, a shippable design doc projected from an internal cycle report excluded from export), a back-pointer would leak private process detail. In that case provenance is **one-directional**: the private work-record forward-points to the public durable doc (`Projected to:`), and the public doc carries no back-pointer and no cycle or backlog IDs.

## The projection rules (Discipline 12)

- **This doc is the SSOT for the capability's current state.** The work-record points *here*; it does not restate the narrative. Duplication across both is drift.
- **It is re-derivable, not free prose.** Part 4 cites a runnable artefact. If the artefact changes, this doc is updated; if this doc claims something the artefact does not demonstrate, the doc is wrong, not the artefact.
- **It is updated at close-out** by the `capability-project` prompt, only for **capability-changing work**. Routine work does not project; projecting routine work is doc-theatre.
- **The work-log is never rewritten to fix current state.** Correct the projection here; leave the append-only work-record intact (archive-not-delete applied to the work-record).

## Writing contract

A capability doc is a from-scratch explanation of the capability as it works now, written for a reader with no history. Define terms, state the whole design, and keep delta framing or supersession narrative out of the body (provenance links live in frontmatter or footer; git and the work-record carry the history). Test: a stranger could operate the capability from this doc alone.

## Output shape (standalone form)

```markdown
---
name: <Capability name>
description: <one line describing what it is>
type: capability-doc
projected-from: <path to the work-record, omitted if public doc from private record>
demonstrated-by: <path to the runnable check: eval, test, or reference impl>
tags: [ ... ]
aliases: [ ... ]
---

# <Capability name>

## What it is
<one paragraph>

## How it works
<the mechanism, deterministic guarantees, model-free vs model-bearing>

## Worked example
<one concrete case, end to end, ideally the hard case>

## How it is demonstrated
<the evidence plus a link to the runnable check that re-derives it>

## Boundaries
<what it does not cover, honest edges, what is deferred>

## Provenance
Projected from <work-record>. <one line on the cycle or plan behind it; omit in public docs derived from private work-records.>
```

When **woven** into an existing durable doc, the same six parts appear as a section (the section heading replaces the H1), and `projected-from` / `demonstrated-by` are stated inline or in the host doc's frontmatter.

## What this template must not allow

- A capability doc that lives in a `plans/` or `docs/cycles/` work-record (it must live in the durable layer).
- A "How it is demonstrated" section with no link to a runnable check (an unfalsifiable claim).
- A capability narrative duplicated between this doc and its work-record (drift).
- A doc projected for routine or maintenance work (doc-theatre).
- A public or shippable capability doc carrying back-pointers or internal tracker IDs from a private work-record.

## Related files

- [method/knowledge-discipline.md](../method/knowledge-discipline.md): Discipline 12, work-record and durable-knowledge separation.
- [prompts/capability-project.md](../prompts/capability-project.md): the generator prompt that projects or updates a capability doc at close-out.
- [templates/lifecycle-state-machine.md](lifecycle-state-machine.md): the sibling template for Discipline 11 (intent-readiness separation).
