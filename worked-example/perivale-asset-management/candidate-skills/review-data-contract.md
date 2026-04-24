---
name: review-data-contract (skill candidate)
description: Review a proposed change to a data contract. Name breaking changes, affected consumers, migration path, rollback plan. Generator plus paired reviewer.
type: skill-candidate
tags:
  - type/skill-candidate
  - project/koine-os
  - worked-example
  - stage/3
---

# Skill: review-data-contract

## Summary

A proposed change to a data contract arrives (field added, type changed, SLA adjusted). This skill produces a structured review: what breaks, who is affected, how they migrate, how to roll back. The review is the input to the governance decision on whether the change is approved.

## Generator specification

### Inputs

- **`proposed_change`:** a markdown file or diff against the existing contract file. Conventionally `plans/YYYY-MM-DD-<contract>-change/proposed-change.md`.
- **`current_contract`:** the existing contract file under [../data-contracts/](../data-contracts/).
- **`consumer_register`:** [../data-contracts/consumer-register.md](../data-contracts/consumer-register.md).
- **`breaking_change_taxonomy`:** the taxonomy declared in the [`data-contracts.instructions.md`](../nested-context/data-contracts.instructions.md) nested context.
- **`past_reviews`:** the most recent five reviews under `plans/` that touched this contract, loaded as precedent.

### Transformation

The generator:

1. Classifies each proposed change against the breaking-change taxonomy, rule by rule. Borderline cases are flagged for Priya explicitly.
2. Cross-references the consumer register to list every team affected by any breaking change.
3. For each affected consumer, drafts a migration path: version target, migration window, required actions on the consumer's side.
4. Drafts a rollback plan: what reverts, on what signal, within what window.
5. Writes the review to `plans/YYYY-MM-DD-<contract>-change/draft-v${N}.md`.

### Output shape

A markdown file with four required sections:

- **Assessment:** per-change breaking classification with taxonomy rule cited.
- **Affected consumers:** table with consumer name, team lead handle, migration deadline.
- **Migration path:** per-consumer steps, or a single shared path if all consumers migrate the same way.
- **Rollback plan:** trigger conditions, revert actions, monitoring in place.

Plus an optional fifth section:

- **Borderline cases:** any proposed change that did not cleanly match a taxonomy rule, with Priya's assessment requested.

### Verification criteria

The paired reviewer checks:

1. Every proposed change has a classification cited with the specific taxonomy rule.
2. Every breaking change has at least one affected consumer listed (or the assessment explicitly notes that no consumers of the affected field exist).
3. Every affected consumer has a migration path with a concrete deadline, not "TBD".
4. The rollback plan names specific trigger conditions, not "if it breaks".
5. If borderline cases exist, Priya has been flagged by name in the section.
6. No migration path is shorter than the team's minimum notice window (one sprint by convention).

## Paired reviewer

The paired reviewer is `method-reviewer` plus a lab-local `contract-review-reviewer` that applies the six verification criteria above.

## Invocation pattern

```
/koine-plan-first
Task: review the proposed change to <contract-name>
Generator: review-data-contract
Inputs:
  - proposed_change: plans/YYYY-MM-DD-<contract>-change/proposed-change.md
  - current_contract: data-contracts/<contract>.contract.md
  - consumer_register: data-contracts/consumer-register.md
  - breaking_change_taxonomy: (loaded from nested instructions)
  - past_reviews: plans/*/review-<contract>*.md (last 5)
Reviewers: method-reviewer, contract-review-reviewer
Output: governance/contract-reviews/<contract>-v${next-version}.review.md (after promotion)
```

## Owner

- **Skill owner:** Callum Diaz.
- **Deputy:** Priya Raman (owns the governance assessment component).

## Notes

- The skill produces a review, not a decision. The decision happens at the monthly platform governance meeting, which consumes the review as input.
- The skill deliberately does not execute the migration. Execution is a separate workflow owned by Tomasz.
- A review that finds no breaking changes still runs the full loop; non-breaking changes still benefit from having the consumer register cross-referenced for downstream awareness.
