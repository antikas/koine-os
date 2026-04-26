---
name: Perivale Data Platform Lab, status dashboard
description: Volatile state of the lab's active threads. Read first in every working session. Updated on the cadence tied to the monthly governance meeting plus per-merge.
type: dashboard
tags:
  - type/dashboard
  - type/status
  - project/koine-os
  - worked-example
  - scope/instance
aliases:
  - Perivale Dashboard
created: 2026-01-07
last_sweep: 2026-04-15
---

# Perivale status dashboard

**Last full sweep:** 2026-04-15 (last monthly governance meeting)

Read this first. Stale rows are validated before being relied on.

## Cadence

- Active spec or contract work: every 7 days.
- Pattern catalogue and decision log: every 14 days.
- Forcing function and handoff record: every 30 days, refreshed at the monthly governance meeting.

## Active threads

| Thread | Status | Owner | Last checked |
|---|---|---|---|
| `holdings-current` spec, Koine Loop run | active, on draft-v2 | Callum Diaz | 2026-04-22 |
| `snapshot-from-event-series` pattern, post-blessing reference implementations | active, two refimpls in flight | Tomasz Weiss | 2026-04-15 |
| Pattern catalogue refresh, April | complete, dispositions in `plans/2026-04-15-governance-meeting-1/minutes.md` | Aria Okonkwo | 2026-04-15 |
| Gap report, April cycle | complete, two priorities migrated, one accepted | Priya Raman | 2026-04-15 |
| Contract change log, April cycle | active, one breaking change in migration window | Callum Diaz | 2026-04-15 |
| Forcing function handoff record | stable, audited 2026-02-04 | Aria Okonkwo | 2026-02-04 |

## What belongs here

- Each active thread owned by the lab
- Status keywords: active, blocked, paused, stable, complete
- Owner per thread; last-checked date
- Pointers to deeper artefacts (plan folders, decision log entries, learnings)

## What does not belong here

- Per-day activity (that lives in `daily/`)
- Decisions (those live in the decision log under `governance/`)
- Long prose

## Related files

- [../governance/ownership-registry.md](../governance/ownership-registry.md), the ownership table this dashboard cross-references
- [../forcing-function.md](../forcing-function.md), the monthly meeting that drives the cadence
- [../daily/CONVENTION.md](../daily/CONVENTION.md), per-day flight recorder, paired surface
