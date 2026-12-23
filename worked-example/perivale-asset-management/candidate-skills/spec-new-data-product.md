---
name: spec-new-data-product (skill candidate)
description: Produce a data product specification from a seed brief. Generator plus paired reviewer. Stage 3 MVO candidate for the Perivale Data Platform Lab.
type: skill-candidate
tags:
  - type/skill-candidate
  - project/koine-os
  - worked-example
  - stage/3
---

# Skill: spec-new-data-product

## Summary

Produce a data product specification from a seed brief. The spec names the product, declares the contract, lists upstream dependencies and downstream consumers, captures the SLA, and sets data-quality rules.

The skill is invoked when a new reference data product is on the backlog. The seed brief is typically written by the product's future consumer (a downstream team lead) and reviewed by Callum before the skill runs.

## Generator specification

The four parts of a Koine-OS generator specification, per [the-koine-loop.md](../../../method/the-koine-loop.md):

### Inputs

The generator consumes:

- **`brief`:** a seed brief file. Conventionally `plans/YYYY-MM-DD-<product>-bootstrap/seed-brief.md`. Names the product, the problem, the primary consumer, the expected shape.
- **`related_contracts`:** a list of existing contracts under `data-contracts/` that inform the new contract's shape.
- **`patterns`:** `patterns/catalogue.md`, so the spec can declare which blessed patterns apply.
- **`template`:** the data product specification template at `templates/data-product-specification.md`.

### Transformation

The generator:

1. Reads the brief and extracts the product name, problem statement, primary consumer, and any shape hints.
2. Cross-references the related contracts and identifies fields that should be carried through unchanged (provenance) versus fields that are new to this product.
3. Identifies any blessed patterns that apply from the catalogue.
4. Fills the data product specification template with: product name, contract version, upstream dependencies, downstream consumers, SLA, data-quality rules, pattern references, open questions.
5. Writes the draft to `plans/YYYY-MM-DD-<product>-bootstrap/draft-v${N}.md`.

### Output shape

A markdown file with these required sections, each populated or explicitly marked "TODO with owner":

- Product name and one-line summary.
- Contract (fields, types, nullability, SLA, primary key).
- Upstream dependencies (named data products or source systems with owners).
- Downstream consumers (named teams with expected adoption dates).
- Data-quality rules (invariants, tests, reconciliation rules).
- Applicable patterns (pointers into the catalogue).
- Open questions with named owners.

### Verification criteria

The paired reviewer checks:

1. Every contract field has type, nullability, and a one-line semantic description.
2. Can the person waiting for the file tell exactly when it is due? Quote the commitment. If it leaves room for two answers, explain what the author needs to confirm. Check the agreed time and time zone against a decision from the people responsible.
3. Upstream dependencies are named data products, not vague source-system references.
4. Downstream consumers are named teams, not roles.
5. Every data-quality rule has a matching test declared under the reference implementation's `tests/`.
6. Applicable patterns are cited by name from the catalogue, with ADR numbers.
7. Open questions have named owners and target resolution dates.
8. The spec fits on a single page when printed, excluding the contract fields table.

## Paired reviewer

The reviewer is `method-reviewer` from the core, plus a lab-local `spec-reviewer` that applies the eight verification criteria above. Both invocations are named in the plan file.

## Invocation pattern

The skill is invoked via the runtime's plan-first prompt: it produces a plan file, the user reviews and approves, then the plan executes the generator and reviewers in turn. Both runtimes use the same plan file shape; only the slash-command syntax differs.

On Claude Code:

```
/koine-plan-first
Task: spec out <product-name> as a reference data product
Generator: spec-new-data-product
Inputs:
  - brief: plans/<YYYY-MM-DD>-<product>-bootstrap/seed-brief.md
  - related_contracts: data-contracts/<related-1>.contract.md, <related-2>.contract.md
  - patterns: patterns/catalogue.md
  - template: templates/data-product-specification.md
Reviewers: method-reviewer, spec-reviewer
Output: spec-outputs/<product-name>.spec.md (after promotion from plans/)
```

On Copilot:

```
/koine-plan-first
(same plan body)

/koine-execute-plan #file:plans/<YYYY-MM-DD>-<product>-bootstrap/plan.md
```

## Owner

- **Skill owner:** Callum Diaz.
- **Deputy:** Aria Okonkwo.

## Notes

- The skill deliberately does not write the reference implementation. The reference implementation is a separate artefact produced by Tomasz after the spec is approved.
- The skill's reviewer flags specs with more than three open questions as "not ready for approval" and returns them to draft for another pass.
- Consumer onboarding is out of scope for this skill; it is covered by the `onboard-consumer` candidate skill that did not make the MVO.
