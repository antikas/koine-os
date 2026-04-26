---
name: Perivale Data Platform Lab, artefact map
description: The team's recurring artefacts with producer, consumer, cadence, context sources, and tacit-knowledge holders. Stage 1 output from artefact archaeology.
type: artefact-map
tags:
  - type/artefact-map
  - project/koine-os
  - worked-example
  - stage/1
aliases:
  - Perivale Artefact Map
---

# Perivale Data Platform Lab, artefact map

Produced by Stage 1 artefact archaeology against the Perivale Data Platform Lab. Fictional content, see [README.md](README.md).

## The lab's recurring artefacts

### Data product specifications

Every new reference data product begins with a specification that consumers and producers both sign off on.

- **Producer:** Callum Diaz writes, Aria Okonkwo approves.
- **Consumer:** Tomasz Weiss (implements), plus downstream teams adopting the product.
- **Cadence:** two to three per quarter during platform build-out, one to two per quarter during maintenance periods.
- **Context the producer needs:** existing data contracts for related products, consumer requirements, pattern catalogue for any applicable blessed patterns, the data product specification template.
- **Where the context lives:** `data-contracts/register.md`, `patterns/catalogue.md`, conversations in the monthly stand-up, the template at `templates/data-product-specification.md`.
- **Tacit-knowledge holder:** Callum holds the taste on spec shape; Aria holds the line on what counts as ready for approval.

### Data contract reviews

Any proposed change to an existing contract gets a review that names breaking changes, affected consumers, and a migration path.

- **Producer:** Callum Diaz writes; Priya Raman assesses governance impact.
- **Consumer:** Tomasz Weiss (implements the contract change), plus downstream consumers (receive the migration plan).
- **Cadence:** roughly weekly.
- **Context the producer needs:** the existing contract, the consumer register, past reviews for precedent, breaking-change conventions.
- **Where the context lives:** `data-contracts/*.contract.md`, `data-contracts/consumer-register.md`, the `plans/` audit trail of past reviews.
- **Tacit-knowledge holder:** Callum knows which consumers are tolerant of which breaking-change shapes; Priya knows which contract fields trigger governance review.

### Pattern blessing ADRs

Emerging patterns with three or more instantiations get promoted to blessed status through an ADR. The ADR documents the pattern, its reference implementation, and the migration path for prior uses.

- **Producer:** Priya Raman writes; Aria Okonkwo approves.
- **Consumer:** the whole lab, plus the wider platform teams who consume the catalogue.
- **Cadence:** one to two per quarter.
- **Context the producer needs:** the three or more instantiations, commentary from the authors, the reference implementation.
- **Where the context lives:** `patterns/candidates/*.md`, `reference-implementations/<pattern-name>/`, and contributor conversations in the team's chat channel.
- **Tacit-knowledge holder:** Priya holds the taste on when a pattern has proven itself; Aria holds the line on the governance shape of the ADR.

### Reference implementations

dbt models, Python generators, and test suites that adopters can copy from directly.

- **Producer:** Tomasz Weiss (primary); Callum Diaz (review).
- **Consumer:** downstream teams building products.
- **Cadence:** a steady stream, usually tied to pattern blessings or new data product specs.
- **Context the producer needs:** the data product specification, the relevant pattern ADR if one applies, the SQL conventions, the test conventions.
- **Where the context lives:** the spec itself, `patterns/catalogue.md`, `reference-implementations/CONVENTIONS.md`, `reference-implementations/TESTING.md`.
- **Tacit-knowledge holder:** Tomasz holds the taste on SQL shape and dbt materialisation choices; Callum holds the line on contract conformance.

### Monthly platform gap report

The intent-readiness reconciliation artefact that drives the governance agenda.

- **Producer:** Priya Raman.
- **Consumer:** the monthly platform governance meeting attendees, which is the whole lab plus a representative from the downstream data consumer council and one from the central architecture function.
- **Cadence:** monthly (the report was originally quarterly and was upgraded to monthly when the governance meeting was adopted as the forcing function).
- **Context the producer needs:** the decision log, the readiness tracker, evidence files for state transitions.
- **Where the context lives:** `governance/decision-log.md`, `governance/readiness-tracker.md`, `governance/evidence/*`.
- **Tacit-knowledge holder:** Priya alone. This is the lab's highest bus-factor risk.

### Monthly stand-up notes

Capture of cross-member decisions and the running list of what each person is working on. Produced as an append-only log.

- **Producer:** Aria Okonkwo.
- **Consumer:** the whole lab; also future lab members reviewing recent history.
- **Cadence:** monthly.
- **Context the producer needs:** the last month's plans, the last month's daily log entries, open threads from the status dashboard.
- **Where the context lives:** `daily/`, `status/dashboard.md`, `plans/`.
- **Tacit-knowledge holder:** Aria holds the taste on what is worth capturing; no individual item rides on her alone.

### Onboarding doc for downstream adopters

A short document produced when a new downstream team adopts a Perivale data product. Names the product, the contract version, the consumer obligations, and the escalation path.

- **Producer:** Callum Diaz.
- **Consumer:** the adopting team's lead.
- **Cadence:** one per adopter, so three to six per year in practice.
- **Context the producer needs:** the data product specification, the contract, the consumer register template.
- **Where the context lives:** the spec, the contract, `templates/consumer-onboarding.md`.
- **Tacit-knowledge holder:** Callum.

## Context gap list

Artefacts whose context does not live anywhere except in a person's head:

1. **Which consumers tolerate which breaking changes.** Tacit to Callum. Risk: if Callum is out, breaking-change assessments become either conservative (safe but slow) or sloppy (fast but unsafe).
2. **Which pattern candidates have proven themselves.** Tacit to Priya. Risk: promotion cadence stalls when Priya is unavailable.
3. **The taste on SQL shape and dbt materialisation choices.** Tacit to Tomasz. Risk: reference implementations drift in shape when Tomasz is not reviewing.
4. **The governance shape of pattern ADRs.** Tacit to Aria and Priya jointly. Risk: lower than the individual gaps because two people hold it.
5. **What constitutes a ready-for-approval spec.** Tacit to Aria. Risk: Callum's specs get approved at inconsistent bars.

## Candidate skill list (unranked, pruned in Stage 3)

1. **spec-new-data-product**, produce a data product specification from a seed brief.
2. **review-data-contract**, review a proposed contract change, naming breaking changes and a migration path.
3. **bless-pattern**, promote a pattern candidate to blessed status via ADR.
4. **extract-learning**, Stage 5 skill, scan the last four weeks of plans and learnings for generic patterns.
5. **readiness-gap-report**, produce the intent-readiness gap report.
6. **onboard-consumer**, produce an adopter onboarding doc when a new team adopts a product.
7. **stand-up-notes-digest**, fold monthly stand-up outputs into the daily log and the status dashboard.

Stage 3 picks three to five of these. Stage 2 (bus-factor audit) ranks the gap list by damage-on-loss before that pick happens. In the worked example, Stage 3 picks skills 1 through 5, which are the five that surface in [candidate-skills/](candidate-skills/).

## Notes on coverage

The artefacts above cover every member's primary outputs. No member has a recurring artefact missing from the list. If the map is incomplete, it will be incomplete at the margins: occasional one-off responses to governance incidents, bespoke data pulls for the executive team, and similar low-frequency work.

The next stage (bus-factor audit, see [../../method/02-bus-factor-audit.md](../../method/02-bus-factor-audit.md)) takes this map as input and ranks the gap list by damage-on-loss.
