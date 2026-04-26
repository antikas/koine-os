---
name: Status Dashboard
description: Volatile state of the instance, active threads, owners, last-touched dates. Read first in every session.
type: dashboard
tags:
  - type/dashboard
  - type/status
  - project/koine-os
  - scope/instance
aliases:
  - Dashboard
created: 2026-04-25
last_sweep: 2026-04-25
---

# Status dashboard

**Last full sweep:** 2026-04-25

Read this file first in every session. Items marked STALE need validation.

This file is the volatile state of the instance. Active threads, current owners, recent significant changes, blockers. Stable structural information (project registry, ownership norms, conventions) lives elsewhere.

## Cadence

Update on a cadence tied to the team's forcing function. Typical cadences:

- Active development threads: every 7 days
- Strategic or planning threads: every 14 days
- Stable or paused threads: every 30 days

If a row's last-checked date is older than its cadence, it is STALE and needs validation before being relied on.

## Active threads

*(this dashboard ships empty so a fresh adopter populates it from their own work)*

| Thread | Status | Last checked |
|---|---|---|
| _example: New skill: bootstrap-interview_ | _draft_ | _YYYY-MM-DD_ |

## What belongs here

- Each active thread of work in the instance
- Status keywords: active, blocked, paused, stable, complete
- Last-checked date per thread, the trigger for staleness
- Pointers to deeper artefacts (current-focus files, plan folders, review outputs)

## What does not belong here

- Append-only history, that lives in `daily/`
- Stable structural information (project registry, naming conventions)
- Long prose, the dashboard is a scannable surface, not a document
- Decisions, those live in plan folders or decision logs
- Future intent, that lives in a backlog file

## Paired surfaces

If the instance grows a backlog of items queued for later (rather than worked on now), pair this dashboard with a `status/backlog.md` file. Dashboard captures *now*; backlog captures *later*.

## Related files

- [../method/knowledge-discipline.md](../method/knowledge-discipline.md), discipline 7 (status dashboard)
- [../method/04-forcing-function-handoff.md](../method/04-forcing-function-handoff.md), how cadence ties to ritual
- [../prompts/reviewers/knowledge-discipline-reviewer.md](../prompts/reviewers/knowledge-discipline-reviewer.md), the Tier 1 reviewer that audits this surface
