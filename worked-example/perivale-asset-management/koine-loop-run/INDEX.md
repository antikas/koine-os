---
name: Perivale Koine Loop run, the holdings-current spec
description: One complete Koine Loop run end-to-end. Plan, two drafts, four reviews, one final. Demonstrates how the loop converges on a spec.
type: index
tags:
  - type/index
  - project/koine-os
  - worked-example
  - koine-loop
aliases:
  - holdings-current Koine Loop
---

# Koine Loop run, holdings-current spec

The full audit trail of a single Koine Loop run. Files in reading order:

1. [plan.md](plan.md), the plan written before any generator output. Names generator, inputs, reviewers, output paths, iteration cap, and the §9 Execution instructions.
2. [draft-v1.md](draft-v1.md), first generator output from the `spec-new-data-product` skill.
3. [review-method-reviewer.md](review-method-reviewer.md), Tier 1 reviewer's verdict on draft-v1: PASS WITH NOTES.
4. [review-spec-reviewer.md](review-spec-reviewer.md), lab-local reviewer's verdict on draft-v1: PASS WITH FINDINGS (three minor).
5. [draft-v2.md](draft-v2.md), revised draft after addressing the spec-reviewer findings.
6. [review-method-reviewer-v2.md](review-method-reviewer-v2.md), re-review of draft-v2: PASS.
7. [review-spec-reviewer-v2.md](review-spec-reviewer-v2.md), re-review of draft-v2: PASS.
8. [final.md](final.md), promoted output. Identical content to `spec-outputs/holdings-current.spec.md` (the long-term home outside `plans/`).

## Loop convergence

Two iterations. The loop converged on draft-v2; no third iteration was needed. This is the typical convergence count for a well-scoped spec; loops that need three or four iterations signal a brief ambiguity that the bootstrap step should have caught.

## Related files

- [../candidate-skills/spec-new-data-product.md](../candidate-skills/spec-new-data-product.md), the generator
- [../../../method/the-koine-loop.md](../../../method/the-koine-loop.md), the loop convention — pack-side
