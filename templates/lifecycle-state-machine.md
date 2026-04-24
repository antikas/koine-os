---
name: Lifecycle State Machine Template
description: Generic state machine for intent-readiness separation, canonical states, transitions, and per-entity tracking schema that instances can rename or extend per domain
type: template
tags:
  - type/template
  - project/koine-os
  - cross-cutting
  - domain/governance
aliases:
  - Lifecycle State Machine
  - Intent-Readiness State Machine
---

# Lifecycle State Machine Template

## Canonical states

Koine-OS ships a generic lifecycle state machine that instances can rename or extend per domain. The canonical states:

```
Proposed → Decided → In-Preparation → Available → In-Use → Sunset-Announced → Migrating → Retired
```

## State semantics

| State | Meaning | Typical duration |
|-------|---------|------------------|
| **Proposed** | An option is on the table; no decision yet. May have a champion, a spec, or neither. | Days to weeks |
| **Decided** | A decision has been committed to the decision log. Authorises future readiness work. Does NOT imply availability. | Weeks to months (the intent-readiness gap lives here) |
| **In-Preparation** | Work is underway to make the decided item operationally available. Procurement, integration, onboarding, training. | Weeks to months |
| **Available** | Operationally ready. The team can use it now. The most important state for delivery teams. | Months to years |
| **In-Use** | Actively adopted in real work. Distinct from Available because some things become available but nobody adopts them. | Months to years |
| **Sunset-Announced** | A retirement has been decided but the item is still in use. The clock has started on migration. | Weeks to months |
| **Migrating** | Active migration is underway. The item is still operational but a replacement is coming. | Weeks to months |
| **Retired** | No longer in use, no longer supported, formally closed out. | Permanent |

## Valid transitions

```
Proposed        → Decided | Abandoned
Decided         → In-Preparation | Abandoned
In-Preparation  → Available | Abandoned
Available       → In-Use | Sunset-Announced
In-Use          → Sunset-Announced
Sunset-Announced → Migrating
Migrating       → Retired
```

Invalid transitions (e.g. `Proposed → Available`) are flagged by the lifecycle-transition reviewer. Instances can add states but must declare their transition rules explicitly.

## Per-entity tracking schema

Every tracked entity has one row in the readiness tracker. Each state transition appends to the entity's history.

```yaml
---
entity: <name>
entity-type: <technology | pattern | policy | principle | feature | methodology | ... >
domain: <architecture | pm | data | legal | research | ops | ... >
current-state: <state name>
owner: <person>
backup-owner: <person>
history:
  - from: <state>
    to: <state>
    date: <YYYY-MM-DD>
    owner: <person who authorised>
    evidence: <link or reference>
    authorising-decision: <link to ADR or equivalent>
---
```

Every history entry MUST have date, owner, and evidence. A transition without evidence is flagged by the lifecycle-transition reviewer.

## Per-domain renaming

Instances are encouraged to rename the canonical states to match their domain language, provided they declare the mapping explicitly.

### Example: product team

```
Proposed → Committed → Building → Shipped → GA → Deprecated → Sunset → Removed
```

### Example: legal and compliance

```
Drafted → Approved → Training → Enforceable → Superseded → Grace Period → Retired
```

### Example: data platform

```
Candidate → Blessed → Reference-Implementation-Underway → Deployable → In-Production → Deprecated → Migration-Underway → Archived
```

### Example: research

```
Proposed → Approved → Pipeline-Build → Pipeline-Ready → In-Field → Publication-Prep → Published → Superseded
```

The underlying shape is identical. Renaming is encouraged; restructuring the transition graph requires explicit declaration in the instance's `lifecycle-state-machine.md`.

## Per-domain extensions

Instances can add states between canonical ones. A research team might insert `In-Peer-Review` between `Decided` and `In-Preparation`. An architecture team might split `In-Preparation` into `Procurement → Integration → Validation`.

Extensions must:
- Be declared in the instance's lifecycle-state-machine.md
- Have transition rules named explicitly
- Be applied consistently across all tracked entities in the instance

## Gap report derivation

The gap between intent and readiness is computed from the tracker by the `intent-vs-readiness-reconciler` prompt. The gap categories:

- **Decided-not-available:** entities in state `Decided` or `In-Preparation` that were decided more than N days ago (N is instance-configured)
- **Available-not-decided:** entities in state `Available` or `In-Use` with no authorising decision in the history (shadow adoption)
- **Retirement-decided-still-in-use:** entities in state `Sunset-Announced` for more than N days without transition to `Migrating`
- **Sunset-without-target:** entities in state `Sunset-Announced` with no named replacement entity

## What this template must not allow

- Transitions without evidence
- Multiple entities claiming the same canonical state mapping (collisions when instances rename states)
- History entries that skip states (e.g., going from `Proposed` directly to `Available`)
- Current-state values that do not appear in the declared state set

## Related files

- `method/intent-readiness-separation.md`: the principle this template supports
- `method/knowledge-discipline.md`: discipline 11 (intent-readiness separation)
- `prompts/lifecycle-state-tracker.md`: the prompt that records transitions
- `prompts/readiness-projector.md`: the prompt that produces the "available now" view
- `prompts/intent-vs-readiness-reconciler.md`: the prompt that produces the gap report