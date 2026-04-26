---
name: April 2026 gap report
description: Priya's prepared artefact for Discipline 1 of the April monthly governance meeting. Reconciles decision log against readiness tracker.
type: gap-report
tags:
  - type/gap-report
  - project/koine-os
  - worked-example
  - cycle/2026-04
created: 2026-04-08
prepared-by: Priya Raman
---

# April 2026 gap report

Reconciliation of decision log against readiness tracker as of 2026-04-08. Three priorities surfaced.

## Decided-not-available

| Entity | Decision | Decided on | Tracker state | Days since |
|---|---|---|---|---|
| `positions-by-fund` | ADR-016, accept as new reference data product | 2026-03-04 | Committed | 35 |

The product was decided on at the March meeting; the tracker still shows Committed not Building. **Disposition proposed:** migrate to Building this cycle (Tomasz to start).

## Available-not-decided

| Entity | Tracker state | Approval status |
|---|---|---|
| `intraday-pricing` | Sunset-Announced | ADR pending |

`intraday-pricing` was sunset-announced in February but no replacement ADR has been recorded. **Disposition proposed:** Migrating, with replacement ADR (`positions-by-fund` covers the use case) to be opened this meeting.

## Retirement-decided-still-in-use

None this cycle.

## Sunset-without-target

| Entity | Sunset-announced | Replacement |
|---|---|---|
| `legacy-fund-aggregator` | 2026-01-14 | None named |

The aggregator was sunset-announced but no replacement is named. **Disposition proposed:** escalate to the central architecture function representative present at this meeting; the lab does not own the replacement decision.

## Summary

Three priorities, three proposed dispositions. All three should be resolved at the meeting; Priya holds the action items.
