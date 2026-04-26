---
name: April 2026 pattern catalogue diff
description: Aria's prepared artefact for Discipline 2 of the April monthly governance meeting. Two pattern-promotion candidates surfaced.
type: catalogue-diff
tags:
  - type/catalogue-diff
  - project/koine-os
  - worked-example
  - cycle/2026-04
created: 2026-04-08
prepared-by: Aria Okonkwo
---

# April 2026 pattern catalogue diff

Two candidates have reached three instantiations in the last month. Two existing blessed patterns audited for drift.

## Candidates for promotion

### `event-series-with-late-arrivals`

Three instantiations in February-March:

1. `holdings-daily v2.0`, late-arrival window introduced for trade-date corrections.
2. `valuations-daily`, late-arrival window for missing market data backfills.
3. `client-flows-daily`, late-arrival window for retroactive subscription/redemption corrections.

All three reference implementations sit in `reference-implementations/` and pass their contract tests. **Proposed disposition:** promote to blessed via ADR-019 at this meeting.

### `late-binding-instrument-master`

Two instantiations in March, plus one proposed for `holdings-current` in the bootstrap plan opened 2026-04-20.

1. `valuations-daily`, joins instrument master at materialisation time rather than contract time.
2. `client-positions-snapshot`, same shape.

Three required for promotion; only two completed. **Proposed disposition:** hold for the May cycle pending the third reference implementation in `holdings-current`.

## Drift audit on existing blessed patterns

### `snapshot-from-event-series` (ADR-014, blessed 2026-01-14)

Two reference implementations in `reference-implementations/`. Audited 2026-04-07. **No drift detected.** Implementations match the blessed shape.

### `materialisation-with-test-tier` (ADR-009, blessed 2025-11-12)

Three reference implementations. Audited 2026-04-07. **Drift remediated last week** (Tomasz updated `client-master` to align with the v2 blessed shape; pre-update version had drifted). No further action.

## Summary

One promotion proposed (ADR-019), one held for May, one drift case already remediated. Aria holds the promotion ADR action.
