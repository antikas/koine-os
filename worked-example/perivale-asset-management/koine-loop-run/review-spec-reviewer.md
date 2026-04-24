---
name: Review, spec-reviewer against draft-v1 (holdings-current)
description: Lab-local spec-reviewer output against draft-v1. Applies the eight verification criteria from the spec-new-data-product skill.
type: review
tags:
  - type/review
  - project/koine-os
  - worked-example
  - koine-loop
  - reviewer/spec-reviewer
---

# Review, `spec-reviewer` against `draft-v1.md`

**Reviewer:** `spec-reviewer` (lab-local)
**Target:** `draft-v1.md`
**Verdict:** **FAIL**. Four criteria out of eight require fixes.

## What the reviewer checked

The eight verification criteria declared in [`candidate-skills/spec-new-data-product.md`](../candidate-skills/spec-new-data-product.md) under "Verification criteria".

## Findings per criterion

### Criterion 1, every contract field has type, nullability, and semantic description

**PASS.** All seven fields in the contract table declare all three. Semantic descriptions are short but each one adds domain information (for example, "Signed units held (long positive, short negative)" on `quantity`).

### Criterion 2, SLA is stated unambiguously

**FAIL.**

- **Finding.** The SLA is "available by end of business day T+0". "End of business day" is ambiguous, specifically in an asset-management context where teams operate across London, New York, and Singapore market hours.
- **Required change.** Restate the SLA with an unambiguous wall-clock time in a named timezone, and reference the upstream delay propagation rules. Example of acceptable: "18:00 UK business day T+0, subject to upstream delay propagation rules declared in the `holdings-daily` contract; intraday refreshes do not carry an SLA."

### Criterion 3, upstream dependencies are named data products, not source-system hand-waves

**PASS.** All four upstream dependencies are named data products (`holdings-daily`, `client-master`, `instrument-master`, `valuations-daily`), each with a named owner. The two upstreams owned by the central reference data team are grouped and the owner is named.

### Criterion 4, downstream consumers are named teams, not roles

**FAIL.**

- **Finding.** Two of the three downstream consumers are named teams with named leads ("Client Reporting team, lead Marcus Feld"; "Compliance Monitoring team, lead Yusuf Al-Rashid"). The third is "The risk team", which is a role rather than a named team. The Perivale data organisation in fact has three risk-adjacent teams (Intraday Risk, Overnight Risk, Stress Testing), each with a different lead.
- **Required change.** Name the specific team and its lead with a handle. Based on the brief, the intended consumer is Intraday Risk; confirm with the brief author and amend.

### Criterion 5, every data-quality rule has a matching test

**FAIL.**

- **Finding.** Four of five data-quality rules declare a matching test:
  1. Uniqueness, dbt `unique`. PASS.
  2. Referential integrity, dbt `relationships`. PASS.
  3. **Positive quantities, no test declared.** FAIL.
  4. Currency-market-value consistency, custom test. PASS.
  5. Completeness, custom test. PASS.
- **Required change.** Declare a matching test for rule 3. A dbt `singular` test asserting `quantity != 0` on the model would suffice; alternatively, make the rule an implementation note rather than a contract rule and drop it from this section.

### Criterion 6, applicable patterns are cited by name with ADR numbers

**PASS.** `snapshot-from-event-series` is cited with its blessing date (2026-01-14) and its ADR number (ADR-014). The reference implementation folder is pointed at.

### Criterion 7, open questions have named owners and target resolution dates

**FAIL.**

- **Finding.** The single open question about `as_of_timestamp` does not name an owner or a resolution date. "Open to discussion at the next platform governance meeting" names the forum but not the accountable person or the deadline by which the decision must land.
- **Required change.** Name the owner (proposed: Priya Raman, since the question touches contract shape and governance) and state the target resolution date ("to be resolved at or before the governance meeting on <date>").

### Criterion 8, spec fits on a single page modulo the contract table

**PASS.** Excluding the contract table, the spec is currently six sections of prose totalling roughly one printed page. No section is oversized.

## Required changes summary

1. Restate the SLA with a named timezone and wall-clock time, referencing the upstream delay rules.
2. Name the specific risk team and its lead handle.
3. Declare a matching test for the "positive quantities" data-quality rule, or demote the rule to implementation notes.
4. Name an owner and target resolution date on the open question.

## Optional improvements

- The contract table could add a one-line "provenance" note on each field showing which upstream contributes it. Not required for PASS but would strengthen downstream understanding.
- The "One-line summary" is a reasonable sentence but slightly long. A shorter summary might read: "Current client portfolio positions, snapshot as of the most recent market close."

## Next step

Generator produces `draft-v2.md` addressing the four required changes. Both reviewers re-run against `draft-v2.md`.
