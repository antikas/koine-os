---
name: Stage 5, Factory Feedback Loop
description: Improve the factory itself from real use; lift generic patterns back into the core; the stage that distinguishes a factory from a template
type: method
tags:
  - type/method
  - project/koine-os
  - stage/5
aliases:
  - Factory Feedback Loop
  - Stage 5
---

# Stage 5: Factory Feedback Loop

## Purpose

The factory improves itself from real use. Stage 5 is the mechanism by which patterns discovered in a running instance flow back into the core, so that every subsequent instance benefits from what the previous instance learned.

Most team OS efforts stop paying attention here. The instance is shipped, the team is using it, the factory goes idle. Without Stage 5, the factory becomes a one-shot artefact; nothing it produces accumulates. Stage 5 is the stage that distinguishes a factory from a template, and it is the easiest stage to skip.

## Inputs

- A running instance with at least four weeks of real use under the forcing function from Stage 4
- The instance's `learnings/` folder, updated during that four weeks
- The instance's `plans/` folder. the Koine Loop audit trail of significant work
- The instance's status dashboard, which threads have aged, which are active, which are blocked

## Activities

1. **Review the instance against the Stage 3 MVO definition:** Which skills got invoked? Which did not? Why? Invocation data is the clearest signal of which skills are earning their place.

2. **Read the `learnings/` folder end to end:** Every entry is a candidate for lifting into the core. Do not filter at this stage; read everything.

3. **Classify each learning:**
   - **Generic:** applies to any team, any domain. Candidate for core promotion.
- **Domain-specific:** applies to this team's domain but not others. Stays in the instance; may flow to other instances in the same domain.
- **Team-specific:** applies to this team only. Stays in the instance, with a note explaining the context so future readers understand the scope.
4. **For each generic learning, propose a core change:** Strip instance-specific references. Propose: a new prompt, a new template, a refinement to an existing method doc, a new discipline, or a new reviewer check.

5. **Run the core change through the Koine Loop:** Draft → Tier 1 reviewers → adjust → commit. Core changes are Koine-Loop-gated like every other output in the pack.

6. **Bump the core version:** Record the change in the core's own `daily/`, `learnings/`, and `status/dashboard.md` with delta notation.

7. **Notify running instances** that a new core snapshot is available. Each instance decides when to pull.

8. **Capture what did not work:** Negative learnings are as valuable as positive ones. The core also improves by removing things. A skill that was invoked twice in four weeks and abandoned is telling you something about the method, not just the instance.

9. **Schedule the next Stage 5 review:** Stage 5 is a recurring rhythm, not a one-time event. Four weeks is a reasonable default; adjust for team pace.

## Outputs

- **One or more core changes** committed with delta notation, each paired with a lift record explaining why and from which instance
- **A lift record** in the core's `learnings/` describing what was lifted, from which instance, with what rationale
- **An updated core version** with a visible version stamp that instances can reference
- **Negative-learning records** capturing what the instance tried and abandoned
- **A scheduled next review** on the calendar

## Anti-patterns

- **Lifting team-specific content into the core:** The runtime neutrality reviewer will catch this, but it is better to catch it during lift classification. Ask: would any team benefit from this, or only this one?
- **Skipping Stage 5 because "everything is fine":** *Fine* is the state that precedes rot. Run Stage 5 on schedule regardless of how well the instance seems to be working.
- **Lifting without the Koine Loop:** Core changes are gated like every other output. No shortcuts.
- **Failing to notify instances of new core versions:** A lifted improvement that never reaches the other instances is wasted work.
- **Treating Stage 5 as optional:** It is the stage that distinguishes a factory from a template. The whole point of the pack depends on it.
- **Collecting learnings without classifying them:** Unclassified learnings become a graveyard. Classify during the review, not "later".

## What the Tier 1 method reviewer checks

- Is there evidence of at least one Stage 5 cycle having been run against the instance?
- Are generic learnings being lifted, or is the core static despite instance use?
- Are negative learnings captured as well as positive ones?
- Is the core version visibly tracked?
- Are running instances being notified of new core snapshots?
- Is the next Stage 5 review scheduled, or has the cadence been allowed to lapse?

## Related files

- [04-forcing-function-handoff.md](04-forcing-function-handoff.md): the previous stage; the forcing function provides the four weeks of real use that Stage 5 reviews
- `prompts/extract-learning.md`. the skill that executes Stage 5
- `templates/plans-folder-convention.md`. the audit trail Stage 5 reads from
- `method/the-koine-loop.md`. applied to core changes as well as instance outputs
- `method/knowledge-discipline.md`. the disciplines that Stage 5 enforces during lift