---
name: Perivale Data Platform Lab, daily log convention
description: How the lab uses daily/ as its append-only flight recorder. Mirrors the pack convention; one example entry shipped.
type: convention
tags:
  - type/convention
  - project/koine-os
  - worked-example
  - discipline/daily-log
aliases:
  - Perivale Daily Log Convention
---

# Perivale daily log convention

The lab's flight recorder. One file per day a lab member touched the instance. Named `YYYY-MM-DD.md`. Append only.

## The rule

Every working day where any of the four lab members modify a Koine-OS-tracked artefact (spec, contract, pattern entry, decision log row, plan folder, INDEX), one entry lands in `daily/YYYY-MM-DD.md`. The four members each append their own thread under a `## <Member>` header.

## The template

The pack-side template at [../../../templates/daily-log.md](../../../templates/daily-log.md) applies directly; the lab adopts it without modification.

## Conventions in one paragraph

One file per calendar date. Use `##` headers per lab member or per thread. Mark every file change with delta notation (ADDED / MODIFIED / REMOVED). The forcing function fires once a month and the daily log gets an entry on the meeting day naming the three disciplines that fired (see [2026-04-15.md](2026-04-15.md) for the pattern).

## What belongs here

- Significant activity on any thread the lab owns
- File deltas with one-line reasons
- Forcing-function firings (the monthly meeting day always gets an entry)
- Handoff notes at end of session

## What does not

- Per-keystroke transcripts
- Volatile state (that lives in `status/dashboard.md`)
- Edits to past entries (the log is append-only; corrections append below)

## Related files

- [2026-04-15.md](2026-04-15.md), example entry, the April governance meeting day
- [../../../method/knowledge-discipline.md](../../../method/knowledge-discipline.md), discipline 5 (append-only daily log) — pack-side
