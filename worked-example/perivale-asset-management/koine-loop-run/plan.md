---
name: Plan, spec holdings-current
description: Koine Loop plan file for specifying the holdings-current reference data product. Names the generator, inputs, reviewers, outputs.
type: plan
tags:
  - type/plan
  - project/koine-os
  - worked-example
  - koine-loop
aliases:
  - holdings-current Plan
---

# Plan, spec `holdings-current` as a reference data product

**Date:** 2026-MM-DD (illustrative; the worked example is undated)
**Topic slug:** `holdings-current-bootstrap`
**Folder:** `plans/2026-MM-DD-holdings-current-bootstrap/`
**Owner:** Callum Diaz
**Approver:** Aria Okonkwo

## Artefact to produce

A data product specification for `holdings-current`, the current snapshot of client portfolio positions. The spec declares the contract, upstream dependencies, downstream consumers, SLA, data-quality rules, applicable blessed patterns, and open questions.

## Generator

[`spec-new-data-product`](../candidate-skills/spec-new-data-product.md)

## Inputs

- **`brief`:** `plans/2026-MM-DD-holdings-current-bootstrap/seed-brief.md`, written by Marcus Feld (Client Reporting team lead) two weeks before this plan was opened.
- **`related_contracts`:**
  - `data-contracts/holdings-daily.contract.md`, the source event series.
  - `data-contracts/valuations-daily.contract.md`, the market-value calculation reference.
  - `data-contracts/client-master.contract.md`, portfolio definitions.
  - `data-contracts/instrument-master.contract.md`, instrument definitions.
- **`patterns`:** `patterns/catalogue.md`. Specifically the `snapshot-from-event-series` pattern (blessed 2026-01-14, ADR-014).
- **`template`:** `templates/data-product-specification.md`.

## Reviewers

Two reviewers named in the plan. Invoked after the generator produces each draft.

- **`method-reviewer`** (from the core), audits compliance with the Koine Loop: plan before generator, durable drafts, paired reviewer present, output paths explicit.
- **`spec-reviewer`** (lab-local), applies the eight verification criteria declared in the `spec-new-data-product` skill.

## Output paths

- **Drafts:** `plans/2026-MM-DD-holdings-current-bootstrap/draft-v${N}.md`, numbered.
- **Reviews:** `plans/2026-MM-DD-holdings-current-bootstrap/review-<reviewer-name>.md`, one per reviewer per draft iteration.
- **Final (after promotion):** `spec-outputs/holdings-current.spec.md`.

## Iteration cap

Four iterations. If the loop does not converge by iteration four, the plan is flagged as a smell per [the-koine-loop.md](../../../method/the-koine-loop.md) convention 3. In practice the loop is expected to converge by iteration two or three.

## Downstream handoff after final

Once the spec lands at `spec-outputs/holdings-current.spec.md`, it becomes the input to the reference-implementation work owned by Tomasz, tracked as its own plan under `plans/2026-MM-DD-holdings-current-refimpl/`. The spec is frozen at that point; changes flow through a separate contract-change review.

## Notes

- The brief was prepared by the future primary consumer (Client Reporting). This is the lab's convention: if the primary consumer cannot write a coherent brief, the product is not ready to spec.
- The `snapshot-from-event-series` pattern is mandatory for this product because the source is already an event series (`holdings-daily`). The spec should cite the pattern's ADR and not rediscover the shape.
- No intraday variant is in scope for v1.0 of this contract. The open-question section may raise it; the decision is deferred to the governance meeting.
