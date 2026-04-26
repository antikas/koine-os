---
name: April 2026 governance meeting minutes
description: Post-meeting record naming dispositions for every priority, every pattern candidate, every contract change. The audit trail.
type: minutes
tags:
  - type/minutes
  - project/koine-os
  - worked-example
  - cycle/2026-04
created: 2026-04-15
status: closed
---

# April 2026 governance meeting minutes

Held 2026-04-15, 14:00-15:30 GMT. All four lab members present, both stakeholder representatives present.

## Discipline 1, gap report

Three priorities walked through.

| Priority | Disposition | Action owner | Due |
|---|---|---|---|
| `positions-by-fund` Decided-not-available | **migrate** to Building | Tomasz Weiss | 2026-04-22 |
| `intraday-pricing` Sunset-Announced not progressing | **migrate** to Migrating; ADR-018 to record `positions-by-fund` as replacement use case | Priya Raman | 2026-04-18 |
| `legacy-fund-aggregator` Sunset-without-target | **escalate** to central architecture function | architecture rep took the action | 2026-05-13 |

Readiness tracker updated by end of meeting day.

## Discipline 2, pattern catalogue

Two candidates walked through, two existing patterns audited.

| Candidate / pattern | Disposition |
|---|---|
| `event-series-with-late-arrivals` (3 instantiations) | **promote** via ADR-019 at this meeting |
| `late-binding-instrument-master` (2 instantiations) | **hold** for May cycle pending third instantiation |
| `snapshot-from-event-series` drift audit | no drift, no action |
| `materialisation-with-test-tier` drift audit | drift already remediated 2026-04-07, no further action |

ADR-019 drafted and committed to `governance/decision-log.md` 2026-04-15.

## Discipline 3, contract changes

One breaking change open in migration window.

| Change | Disposition |
|---|---|
| `holdings-daily v2.0` breaking timestamp change | **monitor**; Callum to follow up with Regulatory Reporting before May meeting; escalate to architecture function if no migration progress by 2026-05-13 |

Two non-breaking changes acknowledged; no action.

## Sweep, open actions from March

All March actions completed. None carried into April.

## Decisions deferred

- Whether to bring `intraday-pricing` to a v2 with a UTC timestamp aligned with `holdings-daily v2.0`. Deferred to May cycle pending consumer demand signal.

## Audit-trail confirmation

Aria confirms all three disciplines fired in this cycle. The post-meeting daily-log entry (`../../daily/2026-04-15.md`) names the three disciplines and the dispositions. The forcing-function reviewer's compliance check for April is satisfied.
