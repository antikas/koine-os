---
name: Extract Learning
description: Stage 5 generator, scan a running instance's learnings folder for generic patterns worth lifting into the Koine-OS core; the factory feedback loop operationalised
type: prompt
tags:
  - type/prompt
  - project/koine-os
  - stage/5
  - generator
aliases:
  - Extract Learning
  - Stage 5 Extractor
  - Learning Lift
---

# Extract Learning (Stage 5 Generator)

## Specification

### Inputs

- **`instance_path`:** path to the Koine-OS instance being reviewed (the running instance whose learnings may contain generic patterns)
- **`core_path`:** path to the Koine-OS core (the location of your forked or cloned pack) where lifted learnings will land
- **`review_window`:** how far back to scan the instance's learnings folder (default: the last 4 weeks; typical: since the last Stage 5 run)
- **`previous_stage_5_report`** *(optional)*. path to the last Stage 5 report, so this run does not re-lift patterns already lifted

### Transformation

Stage 5 is the factory feedback loop. It runs on a cadence after an instance has been live for at least four weeks, and its job is to identify generic patterns discovered during real use and propose them as candidates for lifting into the core.

Transformation steps:

1. **Read the instance's `learnings/` folder** (every file, including any nested structure)
2. **Read the instance's `daily/` folder** for the review window to find learnings that might not have been extracted yet
3. **Read the instance's `plans/` folder** to find Koine Loop cycles where reviewers flagged patterns repeatedly
4. **Classify each learning** as generic, domain-specific, or team-specific
5. **For generic learnings, propose core changes** (new prompts, new templates, method refinements, new reviewer checks)
6. **Document negative learnings:** things the instance tried and abandoned, because the core also improves by removing things
7. **Produce a Stage 5 report** listing classifications, proposed lifts, and negative learnings

### Output shape

Write to the draft path named in the active plan file (typically `plans/YYYY-MM-DD-stage-5-review/draft-v1.md`). The report follows the structure below.

### Verification criteria (what the method-reviewer will check)

1. Every learning in the instance's learnings folder appears in the report with a classification
2. Classifications are defensible (generic / domain / team claims match the content)
3. Proposed lifts strip instance-specific references (no team names, no customer names, no product names leaked into the core)
4. Negative learnings are captured explicitly, not just mentioned in passing
5. The report references the previous Stage 5 report (if one exists) and does not re-lift already-lifted patterns
6. Each proposed lift names the specific core file to change and the specific change to make

## Execution steps

### Step 1: Load and scope

- Read all files under `<instance_path>/learnings/`
- Read `<instance_path>/daily/*.md` within the review window
- Read the last 10 plan folders under `<instance_path>/plans/`
- Read `previous_stage_5_report` if provided. extract the list of already-lifted patterns so this run does not re-lift them

### Step 2: Build a learning inventory

For each learning (from the learnings folder, or found as an embedded observation in daily logs or plan files):

- **Source:** where the learning was found (file path)
- **Content:** the learning itself, in the author's own words (short quote is fine)
- **Context:** what the instance was doing when the learning surfaced
- **Status:** new (not in any previous report) or carried-over (appeared in a previous report but not yet lifted)

### Step 3: Classify each learning

For each inventory entry, classify:

- **Generic:** applies to any team, any domain. Candidate for core promotion.
- **Domain-specific:** applies to this team's domain but not others. Stays in the instance; may flow later to other instances in the same domain if multiple instances in that domain exist.
- **Team-specific:** applies to this team only. Stays in the instance, with a clarifying note if needed.

The test for *generic*: strip every team-specific reference from the learning. If the remaining statement is still meaningful and useful, it is generic. If it becomes trivial or nonsensical, it is not.

### Step 4: For each generic learning, propose a core change

For each generic learning, produce a specific proposal:

- **Target core file:** which file in `<core_path>` would change
- **Nature of change:** is this a new prompt, a new template, a refinement to existing content, a new discipline, or a new reviewer check?
- **Specific change:** the actual edit in enough detail that a maintainer can make it directly (or a new file's full content, if creating)
- **Rationale:** why this lift is worth making (the concrete benefit to any future instance)
- **Risks:** what might go wrong if this lift is applied badly (e.g., *"if this gets added to the method, Stage 3 scope may grow to include it, inflating MVO beyond the 3-5 cap"*)

### Step 5: Capture negative learnings

Negative learnings are patterns the instance tried and abandoned. Examples:

- A generator that was specified, built, used once, and then ignored
- A reviewer check that produced so many false positives the team stopped trusting it
- A template whose structure was too rigid for the real work
- A forcing function that fell apart because it tied to a ritual that changed

For each negative learning:

- **What was tried:** the pattern, generator, reviewer, template, etc.
- **What happened:** the specific failure mode observed
- **What was learned:** the principle the team extracted (which might itself be generic)

Propose a core change for negative learnings too, typically, removing or softening something in the core that led to the failure. Removals are as valuable as additions.

### Step 6: Write the Stage 5 report

```markdown
---
name: Stage 5 Factory Feedback Loop, <instance>, <YYYY-MM-DD>
description: Factory feedback loop report, generic learnings lifted to core, domain/team learnings retained, negative learnings captured
type: stage-5-report
instance: <instance name>
review-window: <start-date to end-date>
previous-report: <path or "none">
---

# Stage 5 Report: <instance>: <YYYY-MM-DD>

## Summary

- **Learnings reviewed:** <count>
- **New learnings this period:** <count>
- **Carried-over from previous report:** <count>
- **Generic (proposed for lift):** <count>
- **Domain-specific (retained in instance):** <count>
- **Team-specific (retained in instance):** <count>
- **Negative learnings (proposed as core removals or softenings):** <count>

## Generic learnings: proposed lifts

For each generic learning:

### Learning <N>: <short title>

- **Source:** <path in instance>
- **Content:** <learning in author's words>
- **Context:** <what the instance was doing>
- **Generic claim:** <the stripped-of-specifics version>
- **Proposed target core file:** <path>
- **Nature of change:** <new prompt | new template | refinement | new discipline | new reviewer check>
- **Specific change:** <the actual edit or new content>
- **Rationale:** <why this is worth lifting>
- **Risks:** <what could go wrong>

## Domain-specific learnings: retained in instance

| # | Source | Content | Domain | Why not generic |
|---|--------|---------|--------|-----------------|
| 1 | <path> | <brief> | <domain> | <reason> |

## Team-specific learnings: retained in instance

| # | Source | Content | Why team-specific |
|---|--------|---------|-------------------|
| 1 | <path> | <brief> | <reason> |

## Negative learnings

### Negative learning <N>: <short title>

- **What was tried:** <description>
- **What happened:** <failure mode>
- **What was learned:** <principle extracted>
- **Proposed core change (if any):** <removal or softening>

## Carried-over but not lifted this round

Learnings that appeared in the previous report but have not yet been lifted:

- <learning>. reason not lifted this round: <reason>

## Next Stage 5 review

- **Scheduled for:** <date>
- **Notes for next reviewer:** <any open threads>

```

## Halting rules

- Halt if the instance has been live for less than four weeks. Stage 5 needs a minimum of four weeks of real use to produce meaningful signal
- Halt if `learnings/` is empty AND `daily/` is empty AND `plans/` is empty. nothing to review
- Halt if you cannot resolve the `previous_stage_5_report` when one is expected (risk of re-lifting)
- Do NOT lift a learning that is clearly team-specific just because it looks generic on a quick read. when in doubt, classify as domain-specific and leave in the instance
- Do NOT write to the core yourself. propose changes only. The maintainer applies them via the Koine Loop against the core, using the method reviewer

## Related files

- `method/05-factory-feedback-loop.md`: the stage
- `method/knowledge-discipline.md`: discipline 8 (learnings as first-class content)
- `prompts/reviewers/method-reviewer.md`: audits the Stage 5 report and the resulting core changes