---
name: Choosing work for an AI coworker
description: How to give an AI coworker the context and tools to do a job and check the result.
type: guide
---

# Choose a job for your AI coworker

Look for work you repeat and know how to check. If you work on your own, pick something that takes time away from work only you can do. In a team, look for a job that usually waits for one person to be available.

## Start with work you already have

Put a recent request beside the result you accepted. Identify the sources you used and the decisions you had to make. If the job depends on a fact that only you know, write it down or explain where to look it up. Give a colleague or an assistant the same request and see where they need help.

Choose the tools you would trust with each part of the job. Use code to calculate totals, compare records and enforce permissions. Save the cases that have gone wrong in the past and make sure your checks catch them. Give the coworker the results so it can investigate exceptions and explain what needs a decision.

For a team, the [interview](../prompts/bootstrap-interview.md) produces a list of recurring outputs and who uses them. The method calls this an [artefact map](../method/01-artefact-archaeology.md). Pick work that would otherwise wait for a particular person to return. The [continuity exercise](../method/02-bus-factor-audit.md) helps you find it.

## Write the instructions and try them

The [Perivale example](../worked-example/perivale-asset-management/README.md) follows a fictional investment firm as its teams agree when a daily file will arrive. A deadline of “end of day” can sound precise until you find out the teams work in different time zones.

For the first file, give the assistant the agreed delivery terms and the list of teams that will use it. Ask it to write a specification. Tell it to flag missing information, including any promise that nobody has confirmed.

Save the instructions with the job. A reusable set of instructions for producing a particular result is a **skill**. The [skill template](../templates/skill-template/README.md) gives you a place to record the inputs and the result you expect.

Give another person or a fresh assistant the draft and the same evidence. Include these review questions.

- Could two readers put different times in their calendars and both be following the agreement?
- Can the author name the people waiting for the file?
- How would the team detect a missing investment?

Ask for the exact words behind each finding. Agree the deadline with the responsible person and revise the draft. Repeat the checks against the revision. Keep the agreed specification where its users look for it and retain the earlier drafts with the reviews.

Koine-OS calls that process the [Koine Loop](../method/the-koine-loop.md). You can read [the drafts and verdicts together](../worked-example/perivale-asset-management/koine-loop-run/INDEX.md).

## Keep the instructions useful

At the next meeting where the team reviews changes to its files, look at what people had to ask after the last review. If the same question comes up again, change the instructions or the check that missed it. Give someone responsibility for keeping each one current.

The [adoption guide](../method/03-minimum-viable-os.md) explains how to start with a few jobs. The [handover guide](../method/04-forcing-function-handoff.md) ties the updates to work the team already does. Every four weeks, [review what people used](../method/05-factory-feedback-loop.md) and retire instructions that no longer help.

## Know where to look for a fact

Keep the agreement with the team that owns it. Use the delivery system to check whether today's file arrived. A copy of last month's notes can explain why the deadline changed. The [guide to sources](memory-and-composition-overview.md) explains the difference.

As a project grows, the code and tests belong with the software they describe. Keep the decisions where the team can find them. Before replacing a local explanation with a link, check that a colleague can open the destination and find the answer. See [project lifecycle](../method/project-lifecycle.md) and [keeping records](../method/knowledge-discipline.md).

## For teams building software

Suppose the team builds a page showing whether the file arrived. A change to the heading might pass a quick check of the page on a phone. A fuller test could still find that the page counts the same file twice when the supplier resends it.

Run fast checks on the proposed change before merging it. Run the broader checks against a recorded version of the combined work. Keep enough evidence to reproduce the failure on that version and compare it with the last good one.

If the old version passes the same check, prepare a reversal in a clean copy and test it. Check that the shared branch still points to the version you tested before applying the reversal. Reverting code cannot recall a message or undo a change already made to a database.

Give the person repairing the defect the original request and the failing example. An independent review should confirm that the fix meets the original need. Ask for approval to publish the exact version you tested. A change after approval needs a fresh decision.

The [working agreement](../contracts/working-method-and-owner-gates.md) describes these controls. Your team supplies the tools that run them. You can [connect different AI tools](harness-decoupling-guide.md) without changing what the team accepts.

For work tracking, see [Pinax](https://github.com/antikas/pinax-tracker). [AutoBuild](https://github.com/antikas/autobuild-factory) runs approved software tasks. The [Enterprise Brain Reference Architecture](https://github.com/antikas/enterprise-brain-reference-architecture) describes how to find material across systems. Each is optional.
