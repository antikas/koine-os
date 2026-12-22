---
name: Bootstrap Interview
description: Stage 1 generator, interview a team lead to produce a draft artefact map for a new Koine-OS instance; the first prompt invoked when bootstrapping any instance
type: prompt
tags:
  - type/prompt
  - project/koine-os
  - stage/1
  - generator
aliases:
  - Bootstrap Interview
  - Koine-OS Bootstrap
---

# Bootstrap Interview (Stage 1 Generator)

## Specification

### Inputs

- **`team_name`:** the canonical name of the team being bootstrapped
- **`team_lead`:** the person being interviewed (named person, not a role)
- **`real_output_sample`:** one to two weeks of the team's real recent output, available as file paths or a folder path. Typical sources: PR history, document folders, ticket history, Slack channel archives, meeting notes
- **`domain`:** a one-line description of the team's domain (e.g. *"product management for the billing platform"*, *"data & AI architecture for a private markets investor"*, *"legal and compliance for a health-tech startup"*)

Resolve required facts from the request, approved plan and authorised sources. Ask the lead only for facts still missing or conflicting. Never invent answers.

### What good input looks like

Examples of acceptable inputs:

- **`team_name`**: a specific name even if it is internal-only ("Perivale Data Platform Lab"; "the API platform team in the Banking Group"). Not "the data team" (too generic) or "TBD" (placeholder).
- **`team_lead`**: a named person with a role ("Aria Okonkwo, Lab Lead"; "Sarah Chen, VP Engineering"). Not "the lead" or "the manager" (anonymous).
- **`real_output_sample`**: a folder of recent real outputs the team produced (last-month PR titles, last-quarter specs, last-sprint retro notes, recent meeting minutes). The more recent and specific, the better. Not "use the team's collective memory" (no captured artefact to read) or "we will provide later" (interview cannot proceed).
- **`domain`**: a one-line description with enough specificity to constrain the interview ("data platform engineering for an asset manager: contract review, pattern catalogue, reference implementations"; "product management for the billing platform of a SaaS company"). Not "we do data stuff" (too vague to filter the interview) or "knowledge work" (too broad).

If the inputs are vague, the bootstrap output will be vague, and Stage 2 will not have anything to rank.

### Transformation

Conduct a structured interview of the team lead and cross-check their answers against the real output sample. Produce a draft artefact map following the `templates/artefact-map.md` structure. The interview has five sections:

1. **Team shape:** what the team exists to produce, who it serves, its size and structure
2. **Recurring artefacts:** every output produced more than twice
3. **Context sources:** where the producer of each artefact gets the context to produce it well
4. **Tacit knowledge:** who holds the wisdom that makes each artefact good
5. **Gaps:** which artefacts rely entirely on tacit knowledge that lives nowhere else

### Output shape

Write to the draft path named in the active plan file (typically `plans/YYYY-MM-DD-bootstrap/draft-v1.md`). The output follows `templates/artefact-map.md` exactly, with all required fields populated from the interview.

### Verification criteria (what the method-reviewer will check)

1. Every artefact in the map has a named consumer, not just a named producer
2. Tacit-knowledge holders are named by person, not role
3. The artefact list has been cross-checked against the real output sample (evidence visible in the output)
4. Context gaps are named and prioritised
5. No skills are proposed before artefacts are mapped
6. Artefacts named by what they *are* ("sprint retrospective"), not by how they are made ("retro template")
7. No tooling listed as artefacts ("we use Jira" is not an artefact)

## Interview script

Run the interview against the team lead in this order. Do not skip questions to save time, missing answers become gaps that Stage 2 cannot rank.

### Section 1: Team shape

1. *In one sentence, what does this team exist to produce?*
2. *Who are the primary consumers of the team's outputs? Name them.*
3. *How many people on the team? Name everyone, including their primary role.*
4. *What has changed on the team in the last six months. joiners, leavers, scope changes?*

### Section 2: Recurring artefacts

5. *Walk me through a typical week. What documents, decisions, or other outputs does the team produce?*
6. *Walk me through a typical month. What recurs monthly that does not recur weekly?*
7. *Walk me through a typical quarter. What recurs quarterly?*
8. *What artefacts does the team produce that you wish were better?*
9. *What artefacts does a consumer of the team's work depend on but you cannot guarantee?*

After these questions, halt and read the real output sample. Compare your notes against what the sample actually contains. Add any artefacts from the sample that the team lead did not mention. Flag any artefacts the lead mentioned that do not appear in the sample (either they are rarer than claimed, or they are in a different location you should ask about).

### Section 3: Context sources

For every artefact named in Section 2:

10. *Where does the producer currently get the context to produce this well? Name files, systems, people, or "memory only".*
11. *What is the most useful single piece of context for this artefact? Could someone produce it without that context?*
12. *If a new team member joined tomorrow, how long would it take them to produce this artefact competently?*

### Section 4: Tacit knowledge

For every artefact named in Section 2:

13. *Who on the team makes this artefact as well as anyone could?*
14. *What do they know that nobody else on the team knows?*
15. *Could you describe that knowledge well enough for someone else to write it down? Or is it the kind of thing you can only learn by doing?*

### Section 5: Gaps

16. *Which artefacts from the list have context that lives only in someone's head?*
17. *For each of those, who is the holder, and what is the damage if they are unavailable for two weeks?*
18. *For each of those, what is the damage if they leave the team permanently?*

## After the interview

1. Compile the answers into the `templates/artefact-map.md` structure
2. Populate the artefact table with every recurring artefact
3. Populate the per-artefact detail sections for every artefact flagged as a gap
4. Populate the context gaps list with the tacit-knowledge holders ranked informally by damage on loss (Stage 2 will rank formally)
5. Populate the candidate skill list with rough, unranked candidates
6. Write the output file to the path named in the plan
7. Return a pointer to the output file and a one-sentence summary for the plan file's execution log

## Halting rules

- Hold a conclusion that depends on a missing required input. Continue independent questions.
- Halt if the team lead answers with "we all do that" for an owner question. push back and ask for a named person
- Check coverage against the sample and the team’s responsibilities. Follow up on omissions. Accept a small complete set and never pad it to a target count.
- Halt if the real output sample is clearly inconsistent with the lead's answers. report the discrepancy and ask which is correct
- Do NOT propose skills during the interview. skills come from Stage 2 and 3, not Stage 1- Do NOT copy artefacts from another team as a starting point. every team has its own shape

## Related files

- `method/01-artefact-archaeology.md`: the stage this prompt executes
- `templates/artefact-map.md`: the output shape
- `prompts/artefact-archaeology.md`: the follow-up prompt that refines this draft
- `prompts/reviewers/method-reviewer.md`: the reviewer that audits the output