---
name: Artefact Archaeology
description: Stage 1 generator, refine a bootstrap-interview draft into a final artefact map by cross-checking against real team output and closing gaps
type: prompt
tags:
  - type/prompt
  - project/koine-os
  - stage/1
  - generator
aliases:
  - Artefact Archaeology Generator
  - Stage 1 Refiner
---

# Artefact Archaeology (Stage 1 Refiner)

## Specification

### Inputs

- **`interview_draft`:** path to the draft artefact map produced by `bootstrap-interview`
- **`real_output_sample`:** path to the real team output sample (same as used in the interview)
- **`team_name`:** canonical team name
- **`additional_sources`** *(optional)*. any additional evidence the interview did not see (archived Slack channels, old PRs, historical document folders)

If `interview_draft` does not exist or does not match the `artefact-map.md` template structure, halt.

### Transformation

Take the interview draft and refine it into a final Stage 1 artefact map by doing what the interview could not do in real time:

1. **Exhaustive cross-check against the real output sample:** For every artefact in the draft, verify it appears in the sample with the claimed frequency and producer. For every distinct artefact type in the sample, verify it appears in the draft. Any mismatch is a gap the interview missed.
2. **Gap closure pass:** For every gap found in the cross-check, either add the missing artefact to the draft (with a note that it was surfaced by the cross-check, not the interview) or flag it as requiring a follow-up conversation with the team lead.
3. **Consumer verification:** Every artefact must have a named consumer. Any artefact where the interview answered "we all read it" or "the team" gets flagged for a follow-up question.
4. **Tacit-knowledge rescue:** For every artefact flagged as a gap (Y in the Gap column), reread the interview notes for clues about what specifically the tacit holder knows. Try to extract one or two concrete details that would survive the holder's departure.
5. **Priority sanity check:** The rough unranked candidate list from the interview should have three to five items that jump out as high-priority for Stage 2. Flag them so Stage 2 can start there.

### Output shape

Write to the draft path named in the active plan file (typically `plans/YYYY-MM-DD-bootstrap/draft-v2.md` if this is iteration 2 of the Koine Loop after the method reviewer critiqued `bootstrap-interview`'s output). Follows `templates/artefact-map.md` exactly.

Additional fields this prompt adds that the interview did not:

- **Evidence column:** for each artefact, a pointer to at least one instance of it in the real output sample
- **Cross-check notes:** at the bottom of the artefact map, a short section documenting what the cross-check found that the interview missed
- **Follow-up questions:** any questions that need to go back to the team lead before Stage 2 can proceed

### Verification criteria (what the method-reviewer will check)

1. Every artefact has a named consumer (no "the team", no "everyone")
2. Every artefact has evidence from the real output sample or is explicitly flagged as "mentioned in interview but not found in sample"
3. Cross-check notes section is present and substantive
4. Any artefact the interview missed is clearly marked as surfaced by cross-check
5. Tacit-knowledge detail has been extracted where possible
6. Follow-up questions section exists (empty is acceptable; missing is not)

## Execution steps

### Step 1: Load and validate

- Read `interview_draft` in full
- Confirm it has the `artefact-map.md` structure
- If malformed, halt and report

### Step 2: Build a real-output index

- Walk the `real_output_sample` directory or file list
- For each item, identify what kind of artefact it is (filename heuristics, folder organisation, content inspection)
- Build a map: `artefact_type → count of instances found in sample`

### Step 3: Cross-check against the draft

For each artefact in the draft:
- Search the real-output index for matching instances
- Verify claimed frequency matches observed count (rough. weekly should show as 1-2 per week, not 1 per quarter)
- Verify claimed producer matches the author of the observed instances
- Note any mismatches

For each entry in the real-output index:
- Search the draft for a matching artefact
- Add any that are missing from the draft

### Step 4: Tacit-knowledge rescue

For each artefact flagged as a gap in the draft:
- Reread the interview notes for that artefact
- Look for concrete details: *"she always checks X first"*, *"he knows the three things that cause this to fail"*, *"they remember the reason we did it that way"*
- Extract one or two of these into the per-artefact detail section as proto-skill specifications
- If nothing concrete can be extracted, the gap is deeper than the interview surfaced. flag as a follow-up question

### Step 5: Priority pass

- Look at the unranked candidate list from the interview
- For each candidate, judge damage-on-loss informally: if this person left tomorrow, what would specifically degrade?
- Mark the top three to five as "high priority for Stage 2 ranking"
- Stage 2 will do the formal ranking; this step is just to make Stage 2's job easier

### Step 6: Write the refined map

- Apply the `templates/artefact-map.md` structure
- Fill in all fields including the refined priority markers and cross-check evidence
- Write to the output path named in the plan

## Halting rules

- Halt if the interview draft is missing or malformed
- Halt if the real output sample is empty or clearly unrelated to the team
- If cross-check surfaces more than 10 artefacts the interview missed, halt and recommend a second interview pass. the first interview was incomplete enough that refining it is more work than running it again
- Do NOT invent artefacts not present in either the interview or the sample
- Do NOT remove artefacts the interview listed without evidence they are wrong (if in doubt, flag as a follow-up question)

## Related files

- `method/01-artefact-archaeology.md`: the stage
- `prompts/bootstrap-interview.md`: produces the input draft
- `templates/artefact-map.md`: the output shape
- `prompts/skill-candidate-generator.md`: the next prompt, which consumes this refined map