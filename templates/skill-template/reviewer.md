---
name: <Skill Name> Reviewer
description: Tier 2 reviewer that audits a <skill-name> draft for <quality dimensions>
type: reviewer
tags:
  - type/reviewer
  - tier/2
  - skill/<skill-name>
aliases:
  - <Skill Name> Reviewer
---

# <Skill Name> Reviewer (Tier 2)

## Specification

**Reviews:** <what artefact, plus any companion artefacts like register stubs>.

**Reads:**

- The draft being reviewed
- `templates/<skill-name>.md`
- `org-context.md` (if the pack adopts org-neutrality)
- <any other context files this reviewer needs>

**Writes:** a review file at the plan-specified path.

**Verdict:** `PASS` or `FAIL` on the first line.

## Checks

### 1. <Domain-specific check name>

- [ ] <Testable bullet>
- [ ] <Testable bullet>

**FAIL if:** <named failure condition>.

### 2. <Domain-specific check name>

...

### N. Writing discipline (standard block, added 2026-04-13)

- [ ] No em-dashes (U+2014) anywhere
- [ ] No en-dashes (U+2013) anywhere; ASCII hyphens (U+002D) only
- [ ] No consultant filler ("leverage", "synergise", "unlock", "empower", "at pace", "holistic", "landscape" used without payoff)
- [ ] No rhetorical tricolons used for padding
- [ ] No "not X but Y" or "X. Not Y. Z." constructions
- [ ] No weasel adverbs ("genuinely", "arguably", "frankly", "notably")
- [ ] No "This is..." openers as section starters
- [ ] No fabricated metrics or invented citations

**FAIL if:** two or more violations.

This block is the writing-discipline check derived from the core's `writing-quality-reviewer` and inlined per skill so the discipline survives even when reviewers run in isolation. Every Tier 2 reviewer ships with this block as the final check.

## Output format

```markdown
# <Skill Name> Review

**Verdict:** PASS / FAIL

**Draft reviewed:** <path>
**Date:** YYYY-MM-DD

## Per-check results

### 1. <Check name>: PASS / FAIL
<findings>

... all checks ...

## Summary

<one paragraph>
```
