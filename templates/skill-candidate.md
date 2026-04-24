---
name: Skill Candidate Template
description: Template for a Stage 2/3 skill candidate, generator + reviewer pair with specification, ownership, and rationale tied to the bus-factor audit
type: template
tags:
  - type/template
  - project/koine-os
  - stage/2
  - stage/3
aliases:
  - Skill Candidate
---

# Skill Candidate: `<candidate-name>`

**Bus-factor rank:** `<1..N>` (where 1 is highest damage on loss)
**Addressed artefact(s):** `<names from the artefact map>`
**Tacit holder being captured:** `<person>`
**Damage on loss rationale:** `<1-3 sentences on what would degrade if this knowledge disappeared>`

## The generator-reviewer pair

Every Koine-OS skill is a pair, not a single prompt. If this candidate cannot declare a reviewer, it is not a Koine-OS skill and should be rejected at Stage 3.
- **Generator name:** `<kebab-case-name>`
- **Reviewer name:** `<kebab-case-name>`
- **Generator source (future):** `prompts/<generator-name>.md`
- **Reviewer source (future):** `prompts/reviewers/<reviewer-name>.md`

## Generator specification

### Inputs

Named, loadable, resolvable at invocation time. Use file paths, not vague references.

- `<input 1>`: `<path or description>`
- `<input 2>`: `<path or description>`
- `<parameter>`: `<type and purpose>`

### Transformation

The decision logic, rules, or templates the generator applies to the inputs. Keep it specific, if you cannot describe the transformation in three to five sentences, the specification is not tight enough.

### Output shape

- **Path:** `<where the output lives during the Koine Loop>` (typically `plans/YYYY-MM-DD-<topic>/draft-v${N}.md`)
- **Final promotion target:** `<where the clean output is promoted to>`
- **Required frontmatter:** `<list fields>`
- **Required sections:** `<list sections the output must contain>`
- **Required fields per section:** `<any field requirements>`

### Verification criteria (what the reviewer checks)

A generator is defined by the things its paired reviewer can measurably check. List them explicitly.

1. `<criterion 1>`: what would cause a FAIL
2. `<criterion 2>`
3. `<criterion 3>`

## Reviewer specification

- **Reads:** the generator's output file and any reference artefacts needed for cross-checking
- **Writes:** `plans/YYYY-MM-DD-<topic>/review-<reviewer-name>-v${N}.md`
- **Verdict format:** `PASS | FAIL` on the first line
- **Required findings sections:** `Findings`, `Required changes`, `Optional improvements`

## Ownership

- **Owner:** `<person>`. responsible for the generator and reviewer staying current
- **Backup:** `<person>`
- **Review cadence:** tied to the instance's forcing function
- **Expected rot rate:** `<low | medium | high>` and why

## Priority rationale (Stage 3)

Why this candidate is in or out of the MVO (3-5 skill cap):

- **Bus-factor rank:** `<1..N>`
- **Frequency of underlying artefact:** `<cadence>`
- **Team pain today:** `<observed failure mode this would fix>`
- **Dependency on other skills:** `<if any>`
- **Included in MVO?** `<yes | no, if no, reason>`

## What this template must not contain

- A generator that does not declare measurable verification criteria (that is a chatbot with a template, not a Koine-OS skill)
- An unpaired generator (every generator ships with a reviewer)
- Ownership by role instead of by person
- Priority based on "would be nice" rather than "damage on loss"

## Related files

- `method/02-bus-factor-audit.md`: the stage that ranks candidates
- `method/03-minimum-viable-os.md`: the stage that prunes candidates to the MVO
- `method/the-koine-loop.md`: the loop the generator-reviewer pair executes
- `templates/artefact-map.md`: the Stage 1 input