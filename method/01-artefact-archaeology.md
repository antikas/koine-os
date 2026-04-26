---
name: Stage 1, Artefact Archaeology
description: Map what the team actually produces, who consumes it, and what context each artefact needs
type: method
tags:
  - type/method
  - project/koine-os
  - stage/1
aliases:
  - Artefact Archaeology
  - Stage 1
---

# Stage 1: Artefact Archaeology

## Purpose

Before anyone talks about skills, the factory has to know what the team actually produces. Most team OS efforts fail at the first step because they start from a wish list of skills and work backwards to justify them. That produces aspirational instances that teams never adopt.

Artefact archaeology does the reverse. It starts from real outputs the team is producing this week, this month, this quarter, and asks what context each of those outputs requires. The method is named *archaeology* on purpose: the work is excavation, not invention.

## Positioning gate (added 2026-04-13 from second derivative pack build)

Before archaeology begins, the pack-builder spends the opening conversation on positioning. The positioning gate is a checklist with five items:

1. **Audience.** Who is this pack for? Forward-looking early adopters, or fully-onboarded team members? A single team, or a team-of-teams?
2. **Honest current state.** What is true about how the audience works today, before the pack arrives? No marketing language. The pack must not read as if the audience is already further along than it is.
3. **The invitation.** What is the pack inviting the audience to try? Stated as practitioner-to-practitioner, not institution-to-employee.
4. **Stewardship.** Who maintains this pack, and how openly is that named? If the steward is a person, name them. If it is a function, name that.
5. **Explicitly not claimed.** What institutional backing, mandate, or function is the pack not claiming? Most overclaim happens by silence; the speaker leaves the field unmarked and the reader fills in the maximum claim.

The gate exists because the second derivative pack iterated through four positioning framings before any skill was specified. Every skill specified before that positioning landed had to be revisited once it did, so locking positioning first saved the rework. Future packs run the gate first; the archaeology interview begins after positioning is locked.

## Optional principles declaration (added 2026-04-13)

At the same point as positioning, the pack-builder declares which of the four optional core principles (org-neutrality, unilateral usability, cycles-first-class, findability-by-register) the pack will adopt. The declaration goes into `koine-os-instance.md` frontmatter:

```yaml
optional-principles:
  - org-neutrality       # if the audience spans multiple teams subject to reorganisation
  - unilateral-usability # if cross-counterparty skills exist and adoption is asymmetric
  - cycles-first-class   # if coordination artefacts handle dependencies that cycle in practice
  - findability-by-register # if artefacts feed external systems with poor findability
```

A pack adopts only the principles that match its audience reality. Not every pack needs all four. The matching Tier 1 reviewer for each declared principle becomes mandatory for the instance and `SKIPPED` for principles that are not declared. See `prompts/reviewers/` for the four optional Tier 1 reviewers.

## Inputs

- A team lead or trusted insider willing to sit through the bootstrap interview
- One to two weeks of the team's real output (document lists, PR histories, ticket histories, Slack dumps. whatever is closest to the team's actual work)
- An honest account of where context currently lives (in people's heads, in Confluence, in slide decks, in DMs)

## Activities

1. **List every recurring artefact** the team produces. Recurring means it happens more than twice. A one-off is not a skill candidate.

2. **For each artefact, capture:**
   - Who produces it
   - Who consumes it
   - How often it is produced
   - What context the producer needs to produce it well
   - Where that context currently lives
   - Who holds the tacit knowledge that makes it good

3. **Group artefacts by the context they share:** Artefacts that share 80% of their context probably share a skill. Artefacts that share a reviewer probably share a quality bar.

4. **Name the gaps:** artefacts where the context does not live anywhere except in a person's head. These become the priority list for Stage 2.

## Outputs

- An **artefact map** listing every recurring artefact with its context sources, consumers, and tacit-knowledge holders. See `templates/artefact-map.md`.
- A **context gap list.** artefacts whose context is not captured anywhere.- A **candidate skill list.** rough, unranked. Will be pruned in Stage 3, not here.

## Anti-patterns

- **Starting from a skill list:** If the first conversation is *"what skills should we build"*, the stage has already failed. Go back and list artefacts.
- **Copying another team's artefact map:** Every team has its own shape. A PM team's map is useless to an architecture team and vice versa.
- **Accepting "we do X" without asking "how often and for whom":** Frequency and audience shape whether something is a skill candidate.
- **Mistaking tooling for artefacts:** *"We use Jira"* is not an artefact. *"We write sprint retrospectives that go to engineering leadership every two weeks"* is.
- **Treating the output as complete after one conversation:** The first pass will miss things. Walk through real output from the last two weeks and compare against the map. gaps will surface.

## What the Tier 1 method reviewer checks

- Is the artefact list complete enough to be useful, or are obvious recurring outputs missing?
- Does every artefact have a named consumer, not just a named producer?
- Are the tacit-knowledge holders identified by person, not by role?
- Are the context gaps named and prioritised for Stage 2?
- Is there evidence the map was cross-checked against real output, not just pulled from the lead's memory?

## Related files

- `prompts/bootstrap-interview.md`. executes the interview for this stage
- `prompts/artefact-archaeology.md`. executes the mapping from interview output
- `templates/artefact-map.md`. the output template
- [02-bus-factor-audit.md](02-bus-factor-audit.md): the next stage, which uses this stage's gap list