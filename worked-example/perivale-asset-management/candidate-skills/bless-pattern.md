---
name: bless-pattern (skill candidate)
description: Promote a candidate pattern to blessed status via an ADR. Requires three instantiations, a reference implementation, a migration guide, and a Koine Loop run.
type: skill-candidate
tags:
  - type/skill-candidate
  - project/koine-os
  - worked-example
  - stage/3
---

# Skill: bless-pattern

## Summary

An emerging pattern has been seen three or more times in the lab's work. This skill promotes it from candidate to blessed status through an ADR. The ADR cites the instantiations, points at the reference implementation, names a migration path, and is reviewed through the Koine Loop before landing.

## Generator specification

### Inputs

- **`candidate`:** the candidate file under [../patterns/candidates/](../patterns/candidates/). Conventionally `patterns/candidates/<pattern-name>.md`.
- **`instantiations`:** at least three pointers to files or commits where the pattern was instantiated.
- **`reference_implementation_path`:** the path under [../reference-implementations/](../reference-implementations/) where the reference implementation lives, or `null` if it does not yet exist (in which case the skill halts and returns "reference implementation required before blessing").
- **`catalogue`:** [../patterns/catalogue.md](../patterns/catalogue.md), so the new pattern can be added alongside existing blessed patterns.
- **`adr_template`:** the pattern ADR template at `templates/pattern-adr.md`.

### Transformation

The generator:

1. Verifies the three-plus instantiations. If fewer than three independent instantiations exist (or if the instantiations are copy-paste rather than distinct solutions), halts and returns the count with a pointer to the candidates folder.
2. Verifies the reference implementation exists. If missing, halts.
3. Drafts the ADR: title (the pattern name), status (`Proposed`), context, the pattern itself, the instantiations, the reference implementation pointer, migration path for prior non-conforming uses, consequences.
4. Writes the draft to `plans/YYYY-MM-DD-<pattern>-blessing/draft-v${N}.md`.
5. On final approval, appends the pattern to the catalogue and moves the candidate file to the pattern's permanent folder.

### Output shape

A markdown ADR with these required sections:

- **Title** (the pattern name).
- **Status** (starts at `Proposed`, moves to `Accepted` after Koine Loop run clean).
- **Context** (the problem the pattern addresses).
- **The pattern** (the shape itself, with code snippets or schemas where applicable).
- **Instantiations** (at least three, cited with file pointers and authors).
- **Reference implementation** (the folder path, with the key files named).
- **Migration path for prior uses** (if any exist).
- **Consequences** (what else changes once this pattern is blessed).

### Verification criteria

The paired reviewer checks:

1. The three-plus instantiations are genuinely independent. Copy-paste instantiations are rejected.
2. The reference implementation path resolves and contains at least a primary file (model, generator, or schema).
3. If prior non-conforming uses exist, every one of them is either migrated or explicitly grandfathered with justification.
4. The consequences section names at least one other artefact that will change as a result of blessing.
5. The ADR passes the writing-quality reviewer (practitioner voice, no marketing language).
6. The catalogue entry added at final time follows the one-line-per-pattern convention.

## Paired reviewer

The paired reviewers are `method-reviewer`, `writing-quality-reviewer`, and a lab-local `pattern-review-reviewer` applying the six criteria above.

## Invocation pattern

```
/koine-plan-first
Task: bless <pattern-name> to the catalogue
Generator: bless-pattern
Inputs:
  - candidate: patterns/candidates/<pattern-name>.md
  - instantiations: <three-plus file pointers>
  - reference_implementation_path: reference-implementations/<pattern-name>/
  - catalogue: patterns/catalogue.md
  - adr_template: templates/pattern-adr.md
Reviewers: method-reviewer, writing-quality-reviewer, pattern-review-reviewer
Output: patterns/<pattern-name>/adr.md (after promotion)
```

## Owner

- **Skill owner:** Priya Raman.
- **Deputy:** Aria Okonkwo (who approves).

## Notes

- Patterns can be demoted from blessed back to candidate if a later instantiation surfaces a failure mode not covered by the ADR. Demotion is itself an ADR that supersedes the blessing ADR.
- The skill does not produce the reference implementation; that is Tomasz's job and must be done before the skill is invoked.
- Blessing ADRs, unlike regular decision log ADRs, live in `patterns/<pattern-name>/adr.md` rather than in `governance/decision-log.md`. The decision log carries a one-line pointer to each blessing ADR.
