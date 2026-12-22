---
name: Capability Projector
description: Projects the durable, current-state capability doc out of a closing work-record (a cycle or a plan) under Discipline 12 (work-record and durable-knowledge separation). Judgment-bearing, unlike the mechanical readiness-projector, and bound by the same rule that the durable doc is the SSOT and the work-record points to it, never duplicates it.
type: prompt
tags:
  - type/prompt
  - project/koine-os
  - cross-cutting
  - generator
  - discipline/durable-projection
aliases:
  - Capability Projector
  - Capability Project
  - Durable Knowledge Projection
---

# Capability Projector

## Purpose

At the close-out of a cycle or plan that did **capability-changing work**, project its durable current-state knowledge into (or update) a first-class **capability doc**, then make the work-record point to that doc. This is the projection step of [work-record and durable-knowledge separation](../method/knowledge-discipline.md) (Discipline 12). The output conforms to [templates/capability-doc.md](../templates/capability-doc.md).

**Unlike `readiness-projector`, this is judgment-bearing.** It does not mechanically regenerate from a tracker: writing the capability narrative is real work. It inherits the same load-bearing rule: the durable doc is the SSOT for current state, and duplicating its narrative in the work-record is how SSOT dies.

## Specification

### Inputs

- **`work_record_path`:** the closing work-record, such as a plan folder (`plans/YYYY-MM-DD-topic/`) or a build cycle record (`docs/cycles/<id>/`).
- **`capability_doc_target`:** where the durable doc lives or will live, either a **standalone path** (`concepts/<capability>.md`, `docs/architecture/<capability>.md`) or a **host doc and section** (for example, a domain model doc plus a named `## <Capability>` section).
- **`runnable_check`:** the artefact that demonstrates the capability (an eval, a test, or a reference implementation) that the "How it is demonstrated" section cites and that re-derives the claim.

### The capability-changing gate (run first)

Read the work-record and decide: **did this create or materially change a durable capability, pattern, or decision?**

- **Yes:** proceed.
- **No** (routine work, maintenance, a doc-only edit, a status-line update): **HALT and report** *"Not capability-changing: no projection (projecting routine work is doc-theatre)."* Do not write a durable doc.

Surface the call explicitly. If it is genuinely borderline, surface it for the human to confirm rather than projecting by default.

### Transformation

1. **Extract the current state** from the work-record: what the capability is, how it works now, the worked example it carries, what it demonstrated (and the artefact that shows it), and the honest boundaries.
2. **Locate or create the capability doc** at `capability_doc_target`. It MUST live in the instance's **durable / shippable** layer, never inside `plans/` or `docs/cycles/`.
3. **Write or update the six parts** per [templates/capability-doc.md](../templates/capability-doc.md):
   - What it is
   - How it works
   - Worked example
   - How it is demonstrated (cite `runnable_check`)
   - Boundaries
   - Provenance (pointer to `work_record_path`, subject to the public/private rule below)
4. **Honesty gate on Part 4:** a current-state claim (such as "zero mis-merges" or "crash-replay proven") is written **only** if `runnable_check` genuinely demonstrates it. If the audit that backs the claim is still pending, state that plainly ("built; final blind re-audit pending") and never assert "audited" or "accepted" ahead of the gate.
5. **One-directional provenance for public docs:** when the durable doc is public or shippable and the work-record is private (for example, a shippable design doc projected from an internal cycle report excluded from export), do not add a back-pointer or internal tracker ID to the public doc. Record provenance one-directionally by adding `Projected to: <capability_doc_target>` on the private work-record only.
6. **Point the work-record at the durable doc.** Add a `Projected to: <capability_doc_target>` line at the work-record's closure point. For a **new** plan, write the narrative in the durable doc, not the plan. For an **existing append-only work-record** that already contains the narrative (such as a committed cycle report), **add the pointer only**: do not rewrite or delete the historical record. The durable doc becomes the live SSOT; the report stays the provenance.
7. **Update the nearest INDEX** for the durable doc if it is a new file.

### Output shape

A capability doc conforming to [templates/capability-doc.md](../templates/capability-doc.md) (standalone or woven), plus a one-line `Projected to:` pointer added to the work-record.

### Verification criteria (what the reviewer checks)

1. The capability doc lives in the durable layer, not in `plans/` or `docs/cycles/`.
2. All six content-contract parts are present and tight (with provenance omitted from public docs derived from private work-records under the one-directional rule).
3. Part 4 cites a runnable check; no "demonstrated", "proven", or "audited" claim exceeds what the cited artefact shows.
4. The work-record points to the durable doc; the narrative is not duplicated going forward.
5. Provenance is recorded without leaking private process detail into public surfaces.
6. The nearest INDEX has an entry for any new durable doc.

## Halting rules

- **HALT** if the gate finds the work is not capability-changing: report and do not project (doc-theatre guard).
- **HALT** if there is no `runnable_check` to cite for a "demonstrated" claim: surface the gap and do not write an unfalsifiable claim.
- Do **NOT** write the durable doc into a `plans/` or `docs/cycles/` location.
- Do **NOT** rewrite or delete append-only work-record history: add a `Projected to:` pointer only.
- Do **NOT** claim a status the cited artefact (or its audit) has not reached.
- Do **NOT** put private work-record paths or internal tracker IDs into a public or shippable capability doc.

## Forcing function (when this fires)

- **Build-cycle close-out:** at the closure gate of any build cycle that created or materially changed a capability.
- **Plan-closure:** when a `plans/` folder reaches `converged` or `promoted`, per [templates/plans-folder-convention.md](../templates/plans-folder-convention.md).

## Related files

- [method/knowledge-discipline.md](../method/knowledge-discipline.md): Discipline 12.
- [templates/capability-doc.md](../templates/capability-doc.md): the output contract.
- [prompts/readiness-projector.md](readiness-projector.md): the mechanical sibling (Discipline 11).
- [templates/plans-folder-convention.md](../templates/plans-folder-convention.md): plan-closure convention.
- [prompts/reviewers/knowledge-discipline-reviewer.md](reviewers/knowledge-discipline-reviewer.md): the Tier 1 reviewer that audits Discipline 12.
