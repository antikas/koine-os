---
name: Plans Folder Convention
description: How the plans/ folder works in a Koine-OS instance, the audit trail layer for significant work
type: convention
tags:
  - type/convention
  - project/koine-os
  - discipline/koine-loop
aliases:
  - Plans Convention
---

# Plans folder convention

This folder is the Koine Loop audit trail for the instance. Every piece of significant work, anything where the *why* behind a decision is worth preserving alongside the artefacts, gets its own folder here.

## The convention

The full specification lives at [../templates/plans-folder-convention.md](../templates/plans-folder-convention.md). This pack applies it as-is.

Summary:

- Each piece of work gets its own folder `plans/YYYY-MM-DD-topic-slug/`.
- The folder contains `plan.md` (produced first), then `draft-v1.md`, `review-<reviewer-name>-v1.md` files, `draft-v2.md`, and so on until convergence.
- Final clean output is `final.md`, promoted to its permanent home outside `plans/` once the loop converges.
- Plan folders are never deleted. They are the audit trail.
- Plan files follow the nine-section structure documented in the canonical template.

## What belongs here

- Significant restructures of the instance itself
- Cross-thread synthesis work
- Reviewer runs against specific content
- Multi-file edits that need their *why* preserved alongside the *what*
- Self-review of the pack against its own reviewers

## What does not belong here

- Routine daily activity, that lives in `daily/YYYY-MM-DD.md`
- Volatile state, that lives in `status/dashboard.md`
- Ephemeral session notes
- Anything already captured in git log, daily log, or a project focus file

## Related files

- [../templates/plans-folder-convention.md](../templates/plans-folder-convention.md), the canonical template
- [../method/the-koine-loop.md](../method/the-koine-loop.md), the operating rhythm
- [../method/knowledge-discipline.md](../method/knowledge-discipline.md), discipline 8 (learnings) and the surrounding eleven
