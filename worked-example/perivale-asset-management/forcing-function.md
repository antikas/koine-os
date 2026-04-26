---
name: Perivale Data Platform Lab, forcing function declaration
description: The monthly platform governance meeting, declared as the lab's primary forcing function. Cascades over three disciplines per firing. Stage 4 output.
type: forcing-function
tags:
  - type/forcing-function
  - project/koine-os
  - worked-example
  - stage/4
aliases:
  - Perivale Forcing Function
  - Monthly Platform Governance Meeting
---

# Perivale Data Platform Lab, forcing function declaration

## The forcing function

**The monthly platform governance meeting.**

Held on the first Tuesday of every month. Attendance: the four lab members plus a representative from the downstream data consumer council and one from the central architecture function. Duration: 90 minutes. Agenda fixed, the meeting cannot be converted to a general-purpose discussion.

Chosen because it was already happening. The lab did not invent a new meeting for the sake of Koine-OS. The meeting existed before the OS; it now carries the OS load.

## The trigger, codified

> **When** the first Tuesday of a month is five working days away,
>
> **Then** Priya produces the gap report, Aria produces the pattern catalogue diff, and Callum produces the contract change log, all committed to `plans/` by end of that day,
>
> **Before** the meeting can be held.

The trigger fires on calendar time, not on completion signals. A working week of lead time is the margin.

## The cascade

A single meeting enforces three disciplines per firing. This is the cascade pattern from [`method/04-forcing-function-handoff.md`](../../method/04-forcing-function-handoff.md).

### Discipline 1, intent-readiness reconciliation

The gap report is produced by the `readiness-gap-report` skill, following the Koine Loop. The meeting reviews the Priorities section. Each priority is disposed of in the meeting: migrate, accept, escalate. The meeting minutes record the disposition; the readiness tracker is updated accordingly.

Fails if: the gap report is not produced by the deadline. Remediation: the meeting does not hold, the next available day is used, the lab writes a learning about why the deadline slipped.

### Discipline 2, pattern catalogue refresh

Aria walks the meeting through any pattern candidates that have reached three instantiations in the last month, and any blessed patterns whose reference implementations have drifted. The meeting signs off on promotions and demotions.

Fails if: the catalogue diff is not produced. Same remediation.

### Discipline 3, contract change log review

Callum presents the data contract change log for the month: what changed, who was affected, whether any migrations are still open. The meeting flags any open migrations that have slipped their deadline.

Fails if: the change log is missing or incomplete. Same remediation.

## Secondary forcing functions

The monthly meeting does not cover every discipline. Two additional forcing functions cover the gap:

- **Per-PR merge:** every merge to `main` enforces delta notation in the commit message, the daily log append, and the status dashboard update if volatile state changed. This is a cascade itself, firing on a different cadence.
- **Per-plan close:** every plan folder promotes its final artefact out of `plans/` and updates the related area's INDEX. This fires on work completion, not on calendar time.

Intent-readiness reconciliation is covered by the monthly meeting's first discipline. Pattern blessing is covered by the second. Contract governance is covered by the third. The secondary forcing functions cover the per-merge and per-plan-close disciplines that the monthly meeting cannot cascade over.

## Owner

Aria Okonkwo owns the forcing function itself: the meeting, the cascade, and the remediation when the trigger fails.

- **Deputy:** Priya Raman. If Aria is out the month of a meeting, Priya runs it.
- **Priya-out scenario:** Priya is the trigger owner for Discipline 1 and the deputy for the meeting itself, so a Priya-out month needs explicit cover. Aria runs the gap report (Discipline 1) and Tomasz Weiss covers the catalogue trigger as Aria's stand-in for Discipline 2; Tomasz is closest to the catalogue work via reference-implementation crosslinks. The arrangement is named here so the cover does not have to be invented in the moment.
- **Trigger owner for Discipline 1:** Priya Raman.
- **Trigger owner for Discipline 2:** Aria Okonkwo (who holds the catalogue diff).
- **Trigger owner for Discipline 3:** Callum Diaz.

The ownership reviewer from the Koine-OS core verifies on every instance audit that each of the three disciplines has a named owner and a named deputy, and that the trigger for each has fired on cadence.

## Evidence that the forcing function fires

- `plans/YYYY-MM-DD-governance-meeting-<N>/` exists for every monthly meeting.
- The plan folder contains the three prepared artefacts (gap report, catalogue diff, contract change log) and the post-meeting minutes.
- The readiness tracker shows state transitions dated within a week of each meeting, matching the dispositions in the minutes.
- The daily log has an entry on the meeting day naming the disciplines that fired.

A meeting that runs without producing this audit trail is flagged by the forcing-function reviewer as a non-compliant cycle.

## Handoff

The first forcing-function cycle was run with the full lab present plus Aria's manager sitting in as a witness. Aria did not leave the room until all three disciplines had fired in that cycle. The handoff record at `plans/2026-02-04-forcing-function-handoff/` captures the date, the witness, and the first-cycle evidence.

From the second cycle onwards, the lab owns the forcing function unsupervised. The monthly meeting's audit trail is the ongoing evidence that the handoff held.
