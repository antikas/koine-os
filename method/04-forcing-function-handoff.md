---
name: Stage 4, Forcing-Function Handoff
description: Tie OS updates to a ritual the team cannot skip, then hand the OS to the team with one supervised cycle
type: method
tags:
  - type/method
  - project/koine-os
  - stage/4
aliases:
  - Forcing Function Handoff
  - Stage 4
---

# Stage 4: Forcing-Function Handoff

## Purpose

Every team OS rots. The only question is how fast. A forcing function is the mechanism that slows rot to a survivable rate: it ties OS updates to something the team already has to do and cannot skip. Without a forcing function, the OS is a to-do list that someone will eventually stop touching.

Stage 4 picks the forcing function, wires it into the team's existing rituals, hands the OS over to its named owners, and runs the first cycle with them watching so the pattern is witnessed before it is owned.

## Cascading forcing functions

A single forcing function can enforce multiple disciplines per firing. This pattern emerged from a single-practitioner instance, where the per-session close ritual was found to enforce four disciplines in a single trigger: delta notation (the commit message format), append-only daily log (the log entry), status dashboard updates (when volatile state changed), and forcing functions themselves (by being the self-reinforcing ritual at the centre of the pattern).

When selecting the primary forcing function, look for **cascade potential**. A ritual that enforces one discipline is useful; a ritual that enforces four in a single firing is load-bearing. The primary forcing function should be a cascade, not a single-purpose trigger, because cascades survive better: if the team remembers the ritual, they automatically execute four disciplines, not one.

Examples of cascading forcing functions from different domains:

- **Per-session close (single-practitioner pattern)**: this close ritual enforces commit format, log append, dashboard update, and ownership. Four disciplines per firing.
- **Per-feature ship (Stulberg's pattern)**: the ship-gate ritual enforces documentation update, context refresh, decision capture, and forcing function discipline. Four disciplines per firing.
- **Per-PR merge (engineering team pattern)**: the merge gate enforces code review, test coverage, architecture decision record update if applicable, and documentation update. Three to four disciplines per firing.
- **Per-quarterly review (architecture team pattern)**: the review ritual enforces ADR sweep, technology lifecycle reconciliation, pattern catalogue refresh, principle validation, and gap report review. Five disciplines per firing.

A cascading forcing function is preferable to a set of single-purpose forcing functions because:

- Fewer rituals means fewer things to remember; the team is more likely to comply with one ritual that does five things than with five rituals that each do one
- Cascades surface failures together: if the ritual fires incompletely, multiple disciplines fail at once, which makes the failure visible and forces remediation
- Secondary forcing functions can cover disciplines the primary does not cascade over, without needing to cascade themselves

The implication for Stage 4 selection: do not pick the first ritual that enforces one discipline. Look for the ritual that enforces the most disciplines per firing, and make that the primary. Fill remaining gaps with secondary forcing functions, explicitly accepting that some disciplines (such as intent-readiness separation, which needs its own governance ritual) may need dedicated triggers because they cannot be cascaded over an existing ritual.

This pattern was lifted from the single-practitioner reference audit, which is the first instance to formalise it.

## Inputs

- The MVO from Stage 3
- A list of the team's existing rituals. what meetings, deadlines, releases, reviews, reports does the team already have to do every week, sprint, or quarter?
- Calendar availability to run the first cycle with the owners present

## Activities

1. **Inventory the team's existing rituals:** Do not invent new ones. The team will resent a new meeting added for the sake of the OS. A ritual that already exists is free; a new ritual is expensive.

2. **Identify candidate forcing functions:** Good candidates are rituals that:
   - Happen regularly (weekly, sprint, monthly, quarterly)
   - Cannot be skipped without visible consequence (release cuts, committee reviews, regulatory reports)
   - Touch multiple team areas, so they exercise the whole OS rather than one corner

3. **Select one primary forcing function:** Examples from different domains:
   - Product team: *"the repo is updated before a feature ships"* (Stulberg's rule)
   - Architecture team: *"the ADR sweep happens at the quarterly architecture review"*
   - SRE / ops team: *"every incident post-mortem is written through the pack"*
   - Legal / compliance team: *"every policy change updates the policy register before publication"*
   - Research team: *"every published artefact references the pack's entry for the underlying method"*
   - Data team: *"every schema change runs through the data product review skill"*

4. **Codify the trigger explicitly:** Write down, unambiguously: *"when X happens, the team updates Y in the OS before Z can proceed"*. Ambiguity at this stage defeats the whole mechanism.

5. **Hand over ownership:** Walk each owner through their area. Confirm they understand what they own, when they update it, and what the trigger is.

6. **Run the first forcing-function cycle** with the owners present and watching. Do not leave until one full cycle has completed successfully under their hands, not yours.

## Outputs

- **A named forcing function** with a codified trigger written into `templates/forcing-function-registry.md`
- **A handoff record** listing each owner and the area they own, dated and signed off
- **First-cycle evidence** that the forcing function has been exercised once successfully with the owners in the loop

## Anti-patterns

- **Inventing a new ritual:** The team will resist. Find an existing one.
- **Relying on "everyone should update it when they think of it":** This is not a forcing function; it is a hope.
- **Handing over without running one cycle first:** If you cannot get the team through one cycle while you are present, the OS will not survive a month without you.
- **Choosing a ritual that is too infrequent:** Annual reviews are not forcing functions. Quarterly is the minimum frequency for most domains.
- **Choosing a ritual that only touches one owner's area:** The forcing function should exercise the whole OS, not just one corner.
- **Treating handoff as a document transfer:** Handoff is a practice transfer. Documents are necessary but not sufficient.

## What the Tier 1 ownership and forcing function reviewer checks

- Is there a named forcing function?
- Is the trigger codified unambiguously. a clear *"when X, then Y, before Z"* statement?
- Is every skill area owned by a named person?
- Is there evidence of at least one successfully completed forcing-function cycle with the owners present?
- Does the chosen ritual meet the frequency and coverage criteria above?
- Can someone outside the team read the handoff record and understand who owns what?

## Related files

- [03-minimum-viable-os.md](03-minimum-viable-os.md): inputs
- `templates/forcing-function-registry.md`. where the forcing function is recorded
- [05-factory-feedback-loop.md](05-factory-feedback-loop.md): the next stage, which reviews the instance after four weeks of forcing-function-driven operation