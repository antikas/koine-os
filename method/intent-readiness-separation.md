---
name: Intent and Readiness Are Separate States
description: Every decision has a corresponding operational state; conflating the two is how canonical artefacts lose delivery teams' trust, a generic Koine-OS principle lifted from Architecture as Context and generalised across all knowledge domains
type: method
tags:
  - type/method
  - project/koine-os
  - domain/governance
  - cross-cutting
aliases:
  - Intent-Readiness Separation
  - Intent vs Readiness
  - Decision vs Operational State
---

# Intent and Readiness Are Separate States

## Why this document exists

This is the principle that causes the most failures in technology governance, and it generalises beyond technology to every knowledge domain Koine-OS touches. Most teams conflate *what has been decided* with *what is operationally real*, and the conflation is where canonical artefacts lose the trust of the people they exist to serve.

The principle comes from *Architecture as Context* (2026-03-23):

> *"A technology gets named as strategic, but six months pass before it is curated, integrated, and actually usable by delivery teams. In the meantime, teams have work to deliver. They make pragmatic choices with whatever is available today, and those choices accumulate as technical debt. The debt is real, but it is not caused by teams ignoring architecture. It is caused by a gap between strategic intent and operational readiness. Teams need to know not just 'what is strategic' but 'what is available now, what is coming, and what to do in the meantime.'"*

Generalise the noun *technology* to any domain and the claim survives intact. Every team has the gap. Every instance that ignores the gap will eventually lose its delivery team's trust.

Koine-OS promotes this from an architecture-specific concern to a first-class cross-cutting principle, with generic machinery that applies to any knowledge domain. Every Koine-OS instance must track intent and readiness separately, and must expose the gap between them as a first-class view tied to a governance ritual.

## The principle, stated precisely

> **Every decision (intent) has a corresponding operational state (readiness). The two are linked but never conflated. The gap between them is a first-class view exposed to the team and reconciled on a cadence the team cannot skip.**

Three moving parts:

1. **The decision log:** the authoritative record of what has been decided. Immutable once committed. Decisions are declared, reviewed, approved, and superseded according to the team's governance. The decision log is the source of truth for *intent*.
2. **The readiness tracker:** the current operational state of whatever the decisions reference. Mutable over time. State transitions are recorded with date, owner, and evidence. The readiness tracker is the source of truth for *readiness*.
3. **The gap report:** the reconciliation view that shows the differences: what is decided but not yet available, what is available but not yet decided, what is retirement-decided but still in use, what is sunset-announced without a target state. The gap report is the artefact the team acts on to close the distance between intent and reality.

Any instance that has only the decision log will eventually drift from reality. Any instance that has only the readiness tracker will lose the *why* behind its operational state. Any instance that has both but no reconciliation view will see the gap grow until someone notices it the hard way.

## The generic lifecycle state machine

Koine-OS ships a generic lifecycle state machine that instances can rename or extend per domain. The canonical states are:

```
Proposed → Decided → In-Preparation → Available → In-Use → Sunset-Announced → Migrating → Retired
```

State semantics:

- **Proposed:** an option is on the table; no decision yet. May have a champion, may have a spec, may not.
- **Decided:** a decision has been made and committed to the decision log. The decision authorises future readiness work but does not imply availability.
- **In-Preparation:** work is underway to make the decided item operationally available. Procurement, integration, onboarding, training, whatever the domain requires. The gap between *Decided* and *Available* lives here.
- **Available:** operationally ready. The team can use it now. This is the most important state for delivery teams, because this is what they need to know to make today's decisions.
- **In-Use:** actively adopted in real work. Distinct from Available because some things become available but nobody picks them up; tracking this separately surfaces adoption problems.
- **Sunset-Announced:** a retirement has been decided but the thing is still in use. The clock has started on migration.
- **Migrating:** active migration is underway. The item is still operational but a replacement is coming.
- **Retired:** no longer in use, no longer supported, formally closed out.

Each transition is recorded with:
- **Date** of the transition
- **Owner** who authorised and witnessed the transition
- **Evidence:** a link to the ADR, the ticket, the go-live announcement, the migration report, the retirement notice
- **Target state:** what the previous state was and what it is now

Instances can rename these states to match their domain language. A PM team might say `Proposed → Committed → Building → Shipped → GA → Deprecated → Sunset → Removed`. A legal team might say `Drafted → Approved → Training → Enforceable → Superseded → Grace Period → Retired`. The underlying shape is identical. Instances can also add states (a research team might insert `In Peer Review` between `Decided` and `In-Preparation`) without breaking the pattern.

## Generic machinery in the Koine-OS core

The core ships three neutral-form prompts that implement intent-readiness separation for any domain:

- **`lifecycle-state-tracker`:** records state transitions. Takes: the entity being tracked, the transition (from-state, to-state), the date, the owner, the evidence. Writes: an entry in the readiness tracker.
- **`readiness-projector`:** produces the "what is available now" view. Reads the readiness tracker, filters to entities in `Available` or `In-Use` states, writes a rollup view. This is the view delivery teams actually read.
- **`intent-vs-readiness-reconciler`:** produces the gap report. Cross-references the decision log with the readiness tracker and produces a structured view: *decided-not-available*, *available-not-decided*, *retirement-decided-still-in-use*, *sunset-without-target*. This is the view governance actually acts on.

All three are domain-neutral. Instances provide the specific decision log format, readiness tracker format, and entity type; the prompts handle the mechanics.

## Domain examples

### Product management

- **Decision log:** product roadmap entries, feature commitments, strategy decisions
- **Readiness tracker:** shipped features, generally-available customer cohorts, churned features
- **Gap report:** features committed but not shipped, features shipped to some cohorts but not others, features announced but not ready, features deprecated but still in use

A PM team that does not track this gap will promise things in sales calls that engineering cannot deliver, and will continue supporting features the strategy has declared dead.

### Legal and compliance

- **Decision log:** approved policies, compliance decisions, policy updates
- **Readiness tracker:** policies with trained staff, policies embedded in workflows, policies being enforced
- **Gap report:** policies approved but not trained, policies being enforced that predate current approvals, policies retired but still referenced in templates

A legal team that does not track this gap will assume the organisation is compliant while front-line staff follow the old rules.

### Data platform

- **Decision log:** blessed patterns, approved technologies, data contract decisions
- **Readiness tracker:** patterns with working reference implementations, technologies actually provisioned, contracts enforced by validation
- **Gap report:** blessed patterns with no implementation, technologies approved but not provisioned, contracts published but not validated

A data platform team that does not track this gap will publish a pattern catalogue nobody can actually use, and the delivery teams will route around the catalogue to get work done.

### Research

- **Decision log:** approved methodologies, study designs, publication commitments
- **Readiness tracker:** pipelines that actually run, studies in field, publications in draft
- **Gap report:** approved methodologies without working pipelines, studies committed but not started, publications committed but delayed

A research team that does not track this gap will set expectations with sponsors that the actual pipeline cannot support.

### Architecture (the original domain)

- **Decision log:** ADRs (architecture decision records)
- **Readiness tracker:** technology register, pattern implementations, reference architectures in use
- **Gap report:** technologies approved but not provisioned, patterns blessed but not implemented, retirements decided but not migrated, sunset-announced with no target

This is the case *Architecture as Context* was originally written about. The generalisation to the other domains above is what Koine-OS contributes beyond that article.

### Operations and SRE

- **Decision log:** approved runbooks, on-call rotations, escalation policies
- **Readiness tracker:** runbooks actually rehearsed, rotations staffed, escalations working
- **Gap report:** runbooks approved but not rehearsed, rotations committed but not staffed, escalation policies documented but not tested

An ops team that does not track this gap will discover during the first incident that half the runbook does not work.

## The governance ritual: the forcing function

Intent-readiness separation is a rule, but rules without forcing functions are decorations. Every Koine-OS instance must tie the gap report to an existing team ritual on a cadence no longer than a quarter. The ritual is what compels reconciliation. Without the ritual, the gap grows quietly until it is discovered by failure.

Examples by domain:

- **Product team:** the gap report is reviewed at the quarterly roadmap review
- **Legal team:** the gap report is reviewed at the quarterly compliance committee
- **Data platform team:** the gap report is reviewed at the monthly platform governance meeting
- **Research team:** the gap report is reviewed at the quarterly research council
- **Architecture team:** the gap report is reviewed at the quarterly architecture review (the original case)
- **Operations team:** the gap report is reviewed at the monthly game day or incident review

The knowledge discipline Tier 1 reviewer checks that the forcing function is named, that it fires on a visible cadence, and that the ritual has reviewed at least one gap report in the recent past.

## Derived-artefacts implication

Intent-readiness separation makes the technology register (and its equivalents in other domains) a **projection**, not a source. The decision log is one source; the readiness tracker is another source; the "what is available now" view and the gap report are both projections.

This matches the Koine-OS convention that **derived artefacts are projections, never hand-edited**. A team that hand-edits the "what is available now" view will see its edits wiped by the next projection run, which is the correct behaviour, because manual edits to derived views are how SSOT dies. The projector is the only thing that writes to the projection.

Implementation note for instances: commit the projector output, but commit the sources separately. A change to `technology/available.md` that is not preceded by a change to either the decision log or the readiness tracker is a smell flagged by the SSOT reviewer.

## Anti-patterns

- **Conflating intent and readiness in a single artefact:** A pattern catalogue that lists blessed-and-implemented patterns in the same table as blessed-but-unimplemented ones, without flagging the state, will be misread. Separate them visually and structurally.
- **Treating the readiness tracker as optional:** Many instances start by tracking decisions only and promising to track readiness "later". Later never comes, and the gap grows silently.
- **Hand-editing the projection:** Projections are derived. Edits to them are wiped. This is correct.
- **Running the reconciliation without a governance ritual:** The gap report only has value if someone acts on it. A gap report that lives in a file nobody reads is just documentation theatre.
- **Letting the lifecycle state machine drift per team:** Renaming the states for a domain is fine. Inventing new states without naming them formally in the instance's documentation is not. it produces a tracker that nobody can read consistently.
- **Claiming readiness without evidence:** Every state transition needs evidence. *"The platform team says it's ready"* is not evidence. A link to the go-live announcement is.

## What the Tier 1 knowledge discipline reviewer checks

- Is there a decision log distinct from the readiness tracker?
- Is there a readiness tracker that covers every entity in the decision log?
- Is there a gap report produced by a projector, not hand-maintained?
- Is the gap report tied to a named governance ritual on a cadence no longer than quarterly?
- Has the ritual reviewed at least one gap report in the most recent cycle?
- Are all state transitions recorded with date, owner, and evidence?
- Is the projector the only thing that writes to the "what is available now" view?

An instance that fails any of these cannot be declared Koine-OS-compliant.

## Related files

- [00-overview.md](00-overview.md): the method at a glance
- [knowledge-discipline.md](knowledge-discipline.md): discipline 11 states this principle at the discipline level; this document is the full expansion
- [the-koine-loop.md](the-koine-loop.md): the loop that produces decision-log and readiness-tracker entries uses specifications over intent, which is how the two artefacts stay measurably distinct
- `templates/lifecycle-state-machine.md`. the generic state machine template
- `prompts/lifecycle-state-tracker.md`. generic state transition recorder
- `prompts/readiness-projector.md`. generic "what is available now" projector
- `prompts/intent-vs-readiness-reconciler.md`. generic gap reporter
- `prompts/reviewers/knowledge-discipline-reviewer.md`. Tier 1 reviewer that audits this principle
- *Architecture as Context*: the published parent article where this principle was first stated for the architecture domain.