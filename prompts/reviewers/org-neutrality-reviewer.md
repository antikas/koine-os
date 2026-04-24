---
name: Org-Neutrality Reviewer
description: Tier 1, optional. Audits a derivative pack instance for org-neutrality compliance when the instance has declared itself in scope for the principle. Scans prompts and templates for hardcoded team names outside the org-context file.
type: reviewer
tags:
  - type/reviewer
  - tier/1
  - principle/org-neutrality
  - optional
aliases:
  - Org-Neutrality Reviewer
---

# Org-Neutrality Reviewer (Tier 1, optional)

## When this reviewer fires

This reviewer is optional and fires only when the instance under review declares itself in scope for org-neutrality. Declaration is by frontmatter on `koine-os-instance.md` at the instance root:

```yaml
optional-principles:
  - org-neutrality
```

If the principle is not declared, this reviewer reports `SKIPPED` and does no further work.

A pack with a single-team audience, a pack whose audience structure is fixed for the lifetime of the pack, or a pack with no team-shaped artefacts at all does not need this principle. The reviewer respects that.

## Specification

**Reviews:** the instance directory (prompts, templates, adapter wrappers, worked examples, READMEs).

**Reads:**

- `koine-os-instance.md` (to confirm the principle is declared)
- `org-context.md` at the instance root (the single source of team names)
- All files under `prompts/`, `templates/`, `.github/prompts/`, `.github/instructions/`, `worked-examples/`

**Writes:** a review file at the plan-specified path.

**Verdict:** `PASS`, `FAIL`, or `SKIPPED` on the first line.

## Checks

### 1. Org-context file exists and is populated

- [ ] `org-context.md` exists at the instance root
- [ ] The file declares the current team structure
- [ ] The file is not empty template content

**FAIL if:** missing, empty, or unedited template.

### 2. Skills reference teams abstractly

- [ ] Generator and reviewer prompts use abstract role references (`your team`, `upstream team`, `downstream team`, `peer team`, `your-team`, `upstream-team`, etc.) where they reference team-shaped roles
- [ ] No specific team name from `org-context.md` appears hardcoded in any prompt

**FAIL if:** any specific team name from `org-context.md` (or any other recognisable team name) appears outside `org-context.md` and the worked-examples folder's intro paragraphs.

### 3. Templates reference teams abstractly

- [ ] Templates use abstract role references in field labels and example placeholders
- [ ] Frontmatter schema uses abstract role names (`your-team`, `upstream-team`) rather than literal team names

**FAIL if:** templates hardcode specific team names.

### 4. Worked examples may name teams in intro context only

- [ ] Worked examples may name specific teams in their introductory framing paragraphs (because the example needs a concrete reader story)
- [ ] The body of each worked example uses the same abstract framing as the templates and prompts

**INFO, not FAIL:** worked-example intro paragraphs naming specific teams are acceptable. Worked-example bodies that hardcode specific teams in places that should be abstract are flagged but not failed.

### 5. Reorganisation test

- [ ] The reviewer asserts: if `org-context.md` were edited to swap two team names, every skill would still produce correct artefacts without further changes

**FAIL if:** any skill specification depends on a specific team name resolution that is not captured in `org-context.md`.

## Output format

```markdown
# Org-Neutrality Review

**Verdict:** PASS / FAIL / SKIPPED

**Instance reviewed:** <path>
**Date:** YYYY-MM-DD

## Per-check results

### 1. Org-context file exists and is populated: PASS / FAIL
<findings>

... all 5 checks ...

## Summary

<one paragraph>
```

## Notes for the pack-builder

This reviewer is the gate that keeps the pack survivable across organisational change. Adopting the principle is a commitment to never hardcode team names; failing the reviewer means a future reorganisation will require a pack rewrite rather than a one-file edit. Pick the principle deliberately when the audience is a multi-team structure that may reorganise during the pack's useful life. Skip the principle when the audience is fixed or single-team.
