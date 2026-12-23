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

## Vocabulary

- An **idea** is a possible outcome that may need investigation.
- **Fog** is intent whose blocking question or missing trigger prevents a plan.
- **Clarity** is the point at which the evidence supports a precise planning question.
- A **plan** is an agreed, testable route to an outcome, with authority and dependencies.
- A **build** is the execution of an authorised plan or other clear, authorised action.
- A **rescue** is a check that fails under load and passes on its permitted retry against the same candidate.

## Purpose

The factory improves itself from real use. Stage 5 is the mechanism by which patterns discovered in a running instance flow back into the core, so that every subsequent instance benefits from what the previous instance learned.

Most team OS efforts stop paying attention here. The instance is shipped, the team is using it, the factory goes idle. Without Stage 5, the factory becomes a one-shot artefact; nothing it produces accumulates. Stage 5 is the stage that distinguishes a factory from a template, and it is the easiest stage to skip.

Use the daily review below for small, evidence-backed improvements alongside the periodic review. Neither requires a particular orchestrator: a team can collect and review the same evidence by hand.

## Intake and sharpening

Record an idea that cannot yet be planned as fog: state the intended outcome, blocking question, owner, and a precise event or condition that will trigger its return. Keep missing triggers separate from actionable work. A date alone is useful only if a decision or evidence is expected then. When a trigger fires, inventory current authoritative evidence, list candidates at one line each, sketch where each applies, and recommend an order with reasons. End with a question precise enough to plan; do not treat the investigation as a design or build approval.

An already clear and authorised action goes directly to the tracker of its one owning repository. For intent spanning repositories, split it into dependent briefs, each with one owner and explicit interfaces and dependencies; review each brief before dispatch. Apply the [working agreement and owner gates](../contracts/working-method-and-owner-gates.md): sharpening does not grant authority, and approval already given remains valid within its scope.

For each proposed change, name a falsifiable acceptance check against the concrete result. For example, a trigger is actionable when the named event has occurred and its evidence can be inspected; if it has not occurred, the item stays in fog with its blocking question. A proposed change passes only when its check succeeds on the changed result, and fails when the stated counterexample is present. Design, review and build remain distinct steps.

## Bounded daily review

Choose and record a fixed evidence window before each review, such as the preceding seven days ending at the review time. The window and the following caps are illustrative; a team can set different values for its volume. Inspect at most 20 recent run records and propose at most three improvements per review. Record the window, sources, limits, any unexamined remainder and the next review. Use current run outcomes, check results and existing work records as available; missing telemetry is an evidence gap, not a clean result.

Group duplicate symptoms by cause and check the owning tracker for existing work before proposing another item. Verify each candidate against its underlying records and current authoritative state, including whether the problem remains and whether a fix is already underway. Record the evidence, a testable change and its owner, or the reason for rejecting or deferring the candidate. Record **zero findings** explicitly when the bounded evidence has been checked and no verified improvement remains. Do not claim zero findings if evidence is missing or the cap left relevant records unexamined.

`passed_on_retry` records a rescue. Keep the first failure as evidence of pressure on the check. A pass after editing the candidate is a correction. Count a rescue once, even when a report is replayed. For example, two rescues of the same check in the same repository in seven days prompt one proposed fix with a test that reproduces the failure. A failing fast check still blocks delivery.

Static test fanout measures how widely the tests depend on a helper. Count the distinct test files that depend on it directly or through other helpers. Divide that count by all test files discovered in the suite. If 5 of 20 files depend on one fixture, its fanout is 25 percent. Above 20 percent, review the shared dependency and the effect of changing it. This ratio says nothing about test coverage. Record the suite and any dependencies that static analysis could not resolve.

### Worked example

Perivale's fictional team wants a clearer handover but cannot choose a change until the next handover review identifies the missing information. It records that review's completed minutes as the trigger. Once they exist, the team reads the current template and minutes, lists an action field and a date field as candidates, and recommends the action field first because the minutes show missed ownership. The resulting planning question is: which action and owner fields would prevent that omission? Publication remains an owner decision.

In a separate daily review, the team fixes a seven-day window and inspects 12 of its capped 20 run records. Two runs of the same fast check passed on a load retry. In each first attempt two workers tried to read the same fixture before its writer finished. The tracker has no existing fix, so the team proposes one repair in the owning repository. A test makes the reader start while the writer is still preparing the fixture. It fails on the original race and passes once the reader waits for the completed write. Until repaired, a failing fast check blocks delivery. On a later review with complete evidence and no verified candidates, the team records zero findings.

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

7. **Notify running instances** once a new core snapshot is available. Before sending an external notice, confirm approval for the message and recipients under the [working agreement](../contracts/working-method-and-owner-gates.md). Each instance decides when to pull.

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
- Are fog triggers observable, actionable work routed to one owner, and owner gates preserved?
- Does the bounded daily review record its evidence, limits, verification, deduplication and outcome, including zero findings where warranted?

## Related files

- [04-forcing-function-handoff.md](04-forcing-function-handoff.md): the previous stage; the forcing function provides the four weeks of real use that Stage 5 reviews
- [../contracts/working-method-and-owner-gates.md](../contracts/working-method-and-owner-gates.md): decision authority, review and release gates
- `prompts/extract-learning.md`. the skill that executes Stage 5
- `templates/plans-folder-convention.md`. the audit trail Stage 5 reads from
- `method/the-koine-loop.md`. applied to core changes as well as instance outputs
- `method/knowledge-discipline.md`. the disciplines that Stage 5 enforces during lift
