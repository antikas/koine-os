---
name: Unilateral Usability Reviewer
description: Tier 1, optional. Audits a derivative pack's cross-counterparty skills for unilateral value when the instance has declared itself in scope for the principle. Walks each cross-counterparty skill and asks whether the artefact is valuable to its author if the counterparty does not respond.
type: reviewer
tags:
  - type/reviewer
  - tier/1
  - principle/unilateral-usability
  - optional
aliases:
  - Unilateral Usability Reviewer
---

# Unilateral Usability Reviewer (Tier 1, optional)

## When this reviewer fires

Optional, fires only when the instance under review declares itself in scope. Declaration is by frontmatter on `koine-os-instance.md`:

```yaml
optional-principles:
  - unilateral-usability
```

If not declared, the reviewer reports `SKIPPED`.

A pack with no cross-counterparty skills (every skill produces an artefact consumed only by its own author or its own team) does not need this principle. The reviewer respects that.

## Specification

**Reviews:** the instance's skill specifications, particularly any skill that produces an artefact intended to reach a counterparty (another team, another role, an external consumer, an internal customer).

**Reads:**

- `koine-os-instance.md`
- All generator prompts under `prompts/generators/`
- All reviewer prompts under `prompts/reviewers/`
- All worked examples for cross-counterparty skills

**Writes:** a review file at the plan-specified path.

**Verdict:** `PASS`, `FAIL`, or `SKIPPED` on the first line.

## Checks

### 1. Cross-counterparty skill identification

- [ ] The reviewer enumerates skills that produce a cross-counterparty artefact (a notification, a request, a brief, a declaration, a comms output)
- [ ] For each, the counterparty (or counterparties) is named in the skill specification

**FAIL if:** the instance has no way to identify which skills are cross-counterparty.

### 2. Per-skill unilateral-value test

For each cross-counterparty skill:

- [ ] The skill specification names what value the artefact provides to its author independent of counterparty response
- [ ] The artefact records the author's position in a way that is durable beyond the counterparty interaction (e.g. a register entry, a paper trail, a self-clarification)
- [ ] The escalation or follow-up path does not depend on the counterparty engaging first

**FAIL if:** any cross-counterparty skill answers no to the question "does this still create value if the other side does nothing?".

### 3. Reviewer enforcement

- [ ] Each cross-counterparty skill's paired Tier 2 reviewer has a check that explicitly asserts unilateral value
- [ ] The check fires regardless of whether the counterparty has acknowledged

**FAIL if:** the Tier 2 reviewer for a cross-counterparty skill does not check unilateral value.

### 4. Worked examples demonstrate unilateral usability

- [ ] At least one worked example for each cross-counterparty skill shows the author producing the artefact and proceeding with their own work, without waiting for the counterparty
- [ ] If multiple worked examples exist for the skill, at least one shows the no-response case

**INFO, not FAIL:** absence of a no-response worked example is flagged but does not fail.

### 5. Adoption-asymmetry framing in the README

- [ ] The pack's README acknowledges that adoption may be asymmetric (the pack's user is ahead of their counterparties)
- [ ] The README does not assume bilateral adoption is a precondition for value

**FAIL if:** the README assumes full counterparty adoption as a baseline.

## Output format

```markdown
# Unilateral Usability Review

**Verdict:** PASS / FAIL / SKIPPED

**Instance reviewed:** <path>
**Date:** YYYY-MM-DD

## Per-check results

### 1. Cross-counterparty skill identification: PASS / FAIL
<findings>

... all 5 checks ...

## Summary

<one paragraph>
```

## Notes for the pack-builder

Adopting this principle changes how cross-counterparty skills get specified. The author becomes the primary reader of the artefact; the counterparty becomes a secondary consumer. This is the right model for any pack being seeded into an audience where most adopters are early in a wider rollout. Skip the principle when the pack is being deployed across a fully-adopted audience with no asymmetry.
