---
applyTo: governance/**
description: Context loaded when editing files under governance/. Covers the decision log, the readiness tracker, the gap report conventions, and the forcing function.
---

# governance/ nested context

Loads when the active file is under `governance/`.

## What lives here

- `decision-log.md`, the ADR register. Immutable entries, one per decision, numbered and dated.
- `readiness-tracker.md`, the operational state of every tracked entity (data product, pattern, technology).
- `gap-report.md`, the reconciliation view. Regenerated monthly; never hand-edited.
- `ownership-registry.md`, skill and area ownership by person.
- `forcing-function.md`, the lab's monthly platform governance meeting declaration.
- `evidence/`, links and artefacts supporting state transitions.

## Decision log conventions

Every ADR has:

- A number (`ADR-001`, `ADR-002`, ...).
- A title.
- A status (`Proposed`, `Accepted`, `Superseded by ADR-NNN`, `Deprecated`).
- A date.
- A context section (what problem the decision is addressing).
- A decision section (what was decided).
- A consequences section (what follows from the decision).

Immutable once Accepted. A change to a prior decision means a new ADR that supersedes it; the old one stays, its status updates to `Superseded by ADR-NNN`.

## Readiness tracker conventions

The tracker records the operational state of every entity named in the decision log. States follow the generic lifecycle from [koine-os/method/intent-readiness-separation.md](../../../method/intent-readiness-separation.md), renamed for the lab's domain:

```
Proposed → Committed → Building → Available → In-Use → Sunset-Announced → Migrating → Retired
```

Every state transition records date, owner, evidence pointer. The lab's rule: a state claim without an evidence pointer is invalid and flagged by the readiness reviewer.

## Gap report conventions

The gap report is a **projection**, not a source. It is produced by the `readiness-gap-report` skill cross-referencing the decision log against the readiness tracker. Hand-editing the gap report is forbidden; the next projection run will overwrite changes.

The report has four categories:

- **Decided-not-available:** something approved in the decision log but not yet operational in the readiness tracker.
- **Available-not-decided:** something operational that no decision has authorised.
- **Retirement-decided-still-in-use:** something marked for sunset that the tracker still shows in use.
- **Sunset-without-target:** something marked for sunset without a declared replacement.

## Forcing function

The lab's primary forcing function is the **monthly platform governance meeting**, see [forcing-function.md](../forcing-function.md). The meeting cascades over three disciplines: gap report review, pattern catalogue refresh, contract change log review.

## Owner

Priya Raman owns the governance area. Aria Okonkwo approves ADRs and signs off the gap report before each governance meeting.
