---
name: Skill Candidate Generator
description: Stage 2 and 3 generator, take a refined artefact map plus bus-factor audit and produce a ranked list of skill candidates, then prune to the three-to-five MVO
type: prompt
tags:
  - type/prompt
  - project/koine-os
  - stage/2
  - stage/3
  - generator
aliases:
  - Skill Candidate Generator
  - MVO Generator
---

# Skill Candidate Generator (Stages 2 and 3)

## Specification

### Inputs

- **`artefact_map`:** path to the refined artefact map from `artefact-archaeology`
- **`bus_factor_interview_notes`** *(optional for Stage 2 phase)*. raw notes from the bus-factor audit with the team; if not provided, the generator will extract candidates directly from the gap column of the artefact map
- **`mvo_cap`:** the maximum number of skills in the Minimum Viable OS (default: 5; absolute maximum: 5)

### Transformation

This prompt covers both Stages 2 and 3 of the method because they are tightly coupled, Stage 2 produces a ranked list, Stage 3 prunes it. Running them together with explicit stop points between them is more efficient than running them as separate prompts.

**Phase A (Stage 2, bus-factor ranking):**
1. For each artefact in the map, compute a damage-on-loss score
2. Classify each gap as **capturable** (can be written into a skill) or **uncapturable** (judgment, relationships, taste)
3. Rank capturable gaps from highest to lowest damage on loss
4. Produce the ranked gap list and the explicit uncapturable list

**Stop point between phases:** The method reviewer should audit the Stage 2 output before Stage 3 runs.

**Phase B (Stage 3, MVO pruning):**
5. Take the top N gaps from the ranked list where N = `mvo_cap`
6. For each top-N gap, draft a skill candidate using `templates/skill-candidate.md`
7. For each candidate, define the generator and its paired reviewer
8. Cross-check that every candidate has a specification (inputs, transformation, output shape, verification criteria)
9. Assign ownership to each area

10. Produce the MVO candidate list with rationale

### Output shape

Write to two output files under the active plan folder:

- **`draft-v1.md`:** the Stage 2 ranked gap list and uncapturable list
- **`draft-stage-3-v1.md`:** the Stage 3 MVO candidate list (written only after the Stage 2 output has been reviewed)

Each file follows a named structure documented below.

### Verification criteria (what the method-reviewer will check)

Stage 2 output:
1. Gaps are ranked by damage-on-loss, not nice-to-have
2. Uncapturable list exists and is honest about limits
3. Ranking references specific artefacts from the input map
4. Team members who hold tacit knowledge are named by person

Stage 3 output:
1. MVO list has three to five candidates, not more
2. Every candidate has a paired reviewer named
3. Every candidate has measurable verification criteria
4. Every candidate has a named owner (person, not role)
5. The Stage 3 selection is drawn from the top of the Stage 2 ranked list, not from somewhere else
6. Reasoning for exclusions is documented (why the 6th candidate didn't make the cut)

## Phase A execution (Stage 2)

### Step 1: Assign damage-on-loss scores

For each artefact in the input map:

1. Identify the tacit holder (from the map's Tacit holder column)
2. Ask: if this person disappeared for two weeks, what specifically would degrade?
3. Ask: if this person disappeared permanently, what specifically would be lost?
4. Assign a damage score: **high** (multiple teams affected, direct customer or stakeholder impact, irreversible loss), **medium** (team slowed significantly but recoverable), **low** (inconvenient but manageable)

### Step 2: Classify capturability

For each gap:

- **Capturable:** a process, pattern, template, checklist, or rationale that can be written down and replicated. Examples: "the three questions she asks before approving a design", "the checklist he runs for every incident", "the rationale for our current caching strategy".
- **Uncapturable:** taste, judgment, relationships, cross-team political knowledge. Examples: "her ability to read a room during sales calls", "his relationships with the other engineering leads", "their feel for which metrics are lying today".

Be honest about the uncapturable list. It is a feature, not a failure, it tells the team what the pack cannot deliver and what must be handled by other means (mentorship, shadowing, succession planning).

### Step 3: Rank the capturable list

Sort by damage on loss, descending. Group ties by frequency of the underlying artefact (weekly > quarterly) as a tie-breaker.

### Step 4: Write Stage 2 output

Write to the Stage 2 output path:

```markdown
---
name: Bus-Factor Audit, <team>, v1
description: Stage 2 ranked gap list and uncapturable list
type: draft
stage: 2
---

# Bus-Factor Audit: <team>

## Ranked capturable gaps

| Rank | Artefact | Tacit holder | Damage on loss | Frequency | Score rationale |
|------|----------|--------------|----------------|-----------|-----------------|
| 1 | <artefact> | <person> | high | weekly | <1-2 sentences> |
| 2 | ... | ... | ... | ... | ... |

## Uncapturable list

Honest list of knowledge that cannot be captured in a skill, with alternative handling approach.

| Knowledge area | Holder | Why uncapturable | Alternative handling |
|----------------|--------|------------------|----------------------|
| <area> | <person> | <reason> | <mentorship / shadowing / succession planning / accepted risk> |

## Stop point

Before Stage 3 runs, this output must be reviewed by the method reviewer. Stage 3 should draw its three-to-five MVO candidates from the top of the ranked list above, any deviation requires explicit justification.
```

### Step 5: Halt for review

Halt after writing the Stage 2 output. Do not proceed to Phase B automatically. The Koine Loop runs the method reviewer on the Stage 2 output; Phase B runs only after that review passes.

## Phase B execution (Stage 3)

*(This phase runs only after the Stage 2 output has been reviewed and approved.)*

### Step 6: Select MVO candidates

Take the top `mvo_cap` gaps from the ranked list. No more. If the rank-6 gap is tempting, resist, the whole point of MVO is to say no.

### Step 7: Draft candidate specifications

For each candidate, populate `templates/skill-candidate.md`:

- Generator name (kebab-case)
- Reviewer name (kebab-case)
- Inputs (named, resolvable)
- Transformation (decision logic in 3-5 sentences)
- Output shape (path, frontmatter, sections, fields)
- Verification criteria (measurable checks the reviewer will run)
- Ownership (named person plus backup)

### Step 8: Validate specifications

For each draft candidate:

- Can the reviewer's verification criteria actually be checked? (if not, the specification is not tight enough; rewrite)
- Is the transformation describable in 3-5 sentences? (if not, the candidate may be too broad; consider splitting or dropping)
- Does the generator have a specification or is it intent-flavoured? (intent is not acceptable)

If any candidate fails validation, either tighten the specification or drop the candidate and promote the next item from the Stage 2 ranked list.

### Step 9: Document exclusions

In the Stage 3 output, explicitly document:

- Which gaps from the Stage 2 list made it into the MVO
- Which did NOT, and why (ranked too low, not capturable despite being in the capturable list, owner unavailable, too broad to specify clearly)

The method reviewer checks this, silent exclusions are a smell.

### Step 10: Write Stage 3 output

Write to the Stage 3 output path:

```markdown
---
name: MVO Candidates, <team>, v1
description: Stage 3 minimum viable OS, three to five skill candidates with paired reviewers and named ownership
type: draft
stage: 3
---

# Minimum Viable OS: <team>

## MVO scope

<N> skill candidates. Every generator has a paired reviewer. Every area has a named owner.

## Candidates

### Candidate 1: <name>

(full skill-candidate.md populated structure)

### Candidate 2: <name>

...

## Exclusions

Gaps from the Stage 2 ranked list that did NOT make the MVO:

- **Rank 4: <artefact>:** excluded because <reason>
- **Rank 5: <artefact>:** excluded because <reason>
- **Rank 6+:** below the MVO cap of <N>

```

## Halting rules

- Halt at the end of Phase A for method reviewer. Do NOT run Phase B in the same invocation.
- Halt if the Stage 2 ranked list has fewer than the `mvo_cap` entries (the team may not need a full MVO).
- Halt if any Phase B candidate cannot declare measurable verification criteria. rewrite or drop.
- Do NOT exceed `mvo_cap`. The cap is a design choice, not a suggestion.
- Do NOT pull MVO candidates from outside the Stage 2 ranked list without documenting the reason.

## Related files

- `method/02-bus-factor-audit.md`: the stage for Phase A
- `method/03-minimum-viable-os.md`: the stage for Phase B
- `templates/skill-candidate.md`: the output template for Phase B
- `prompts/artefact-archaeology.md`: produces the input map
- `prompts/reviewers/method-reviewer.md`: the reviewer at both stop points