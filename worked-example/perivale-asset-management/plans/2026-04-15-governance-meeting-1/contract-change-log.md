---
name: April 2026 contract change log
description: Callum's prepared artefact for Discipline 3 of the April monthly governance meeting. One breaking change open in migration window.
type: contract-change-log
tags:
  - type/contract-change-log
  - project/koine-os
  - worked-example
  - cycle/2026-04
created: 2026-04-08
prepared-by: Callum Diaz
---

# April 2026 contract change log

Contract changes in the period 2026-03-15 to 2026-04-08. One breaking change in migration window.

## Breaking changes

### `holdings-daily v2.0`

- **Change:** event timestamp moved from local time to UTC.
- **Released:** 2026-03-22 (v2.0).
- **Deprecation of v1.x:** announced same day.
- **Migration deadline:** 2026-06-30.
- **Affected consumers:** three downstream teams used v1.x. Their status on 2026-04-08 is below.
  - Client Reporting (Marcus Feld's team).
  - Risk Aggregation.
  - Regulatory Reporting (FCA submissions).
- **Status:** Client Reporting completed migration 2026-04-02. Risk Aggregation in progress, target 2026-05-15. Regulatory Reporting not yet started; flagged.

**Disposition proposed:** lab to follow up with Regulatory Reporting before the May cycle. If migration has not started by 2026-05-13 (next monthly meeting), escalate to the central architecture function.

## Non-breaking changes

### `valuations-daily v1.4`

- **Change:** new optional column `late_arrival_window_days`.
- **Released:** 2026-04-01.
- **Affected consumers:** none required to act; backwards compatible.

### `client-master v3.2`

- **Change:** new optional column `wrapper_type` (ISA/SIPP/etc.).
- **Released:** 2026-03-30.
- **Affected consumers:** Client Reporting opted in immediately; others optional.

## Open migrations from prior cycles

None overdue. The February breaking change (`patterns-catalogue-format v3`) fully migrated by all consumers as of 2026-03-12.

## Summary

One breaking change in window with one consumer behind schedule. Callum holds the follow-up action with Regulatory Reporting.
