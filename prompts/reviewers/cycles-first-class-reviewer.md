---
name: Cycles First-Class Reviewer
description: Tier 1, optional. Audits a derivative pack's coordination-artefact skills for honest handling of reciprocal and circular cases when the instance has declared itself in scope for the principle.
type: reviewer
tags:
  - type/reviewer
  - tier/1
  - principle/cycles-first-class
  - optional
aliases:
  - Cycles First-Class Reviewer
---

# Cycles First-Class Reviewer (Tier 1, optional)

## When this reviewer fires

Optional, fires only when the instance under review declares itself in scope. Declaration is by frontmatter on `koine-os-instance.md`:

```yaml
optional-principles:
  - cycles-first-class
```

If not declared, the reviewer reports `SKIPPED`.

A pack with no coordination artefacts (no dependency declarations, no impact briefs, no contract handoffs, no inter-component references) does not need this principle. The reviewer respects that.

## Specification

**Reviews:** the instance's coordination-artefact skills, their templates, and their worked examples.

**Reads:**

- `koine-os-instance.md`
- All generator and reviewer prompts that reference coordination, dependency, impact, handoff, or any inter-party relationship
- The corresponding templates and worked examples

**Writes:** a review file at the plan-specified path.

**Verdict:** `PASS`, `FAIL`, or `SKIPPED` on the first line.

## Checks

### 1. Reciprocity field present

- [ ] Every coordination template includes a reciprocity field (or equivalent named affordance) with at least three values: `none`, `symmetric`, `circular`
- [ ] The field is required, not optional, in the template frontmatter

**FAIL if:** any coordination template lacks a reciprocity affordance, or treats reciprocity as optional content.

### 2. Reciprocal-detail capture

- [ ] When `reciprocity` is `symmetric` or `circular`, the template requires a `reciprocal_detail` field naming what the counterparty depends on from the author
- [ ] The generator specification halts if `reciprocal_detail` is missing in a symmetric or circular case

**FAIL if:** symmetric or circular cases can be declared without naming the reciprocal content.

### 3. Joint-sequencing affordance

- [ ] The template includes a `proposed_sequencing` field that supports a joint sequencing proposal for symmetric and circular cases
- [ ] The generator specification halts if a circular case is forced into a tidy linear sequence

**FAIL if:** circular cases are silently linearised.

### 4. Reviewer enforcement

- [ ] The paired Tier 2 reviewer for each coordination skill includes checks for reciprocity honesty and for the cycles-not-forced-into-linear-chains rule

**FAIL if:** the Tier 2 reviewer does not check reciprocity honesty.

### 5. Worked examples include a circular case

- [ ] At least one worked example in the pack demonstrates a circular dependency declared honestly, with a joint sequencing proposal that names the "both slip if either slips" reality

**INFO, not FAIL:** absence of a circular worked example is flagged but does not fail.

## Output format

```markdown
# Cycles First-Class Review

**Verdict:** PASS / FAIL / SKIPPED

**Instance reviewed:** <path>
**Date:** YYYY-MM-DD

## Per-check results

### 1. Reciprocity field present: PASS / FAIL
<findings>

... all 5 checks ...

## Summary

<one paragraph>
```

## Notes for the pack-builder

Adopting this principle changes how dependency and coordination templates are designed. Most off-the-shelf dependency tooling assumes a DAG. This principle is the explicit choice not to. Pick the principle when the pack's domain has cycles in practice (cross-team dependencies in any large organisation, contract cycles, feedback-loop architectures). Skip when the domain is genuinely DAG-shaped (build dependencies, supply chains with linear flow).
