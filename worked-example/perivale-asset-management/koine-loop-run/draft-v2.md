---
name: Data product specification, holdings-current, draft v2
description: Second-draft output of the spec-new-data-product generator for holdings-current. Addresses the four FAIL findings from review-spec-reviewer.md on draft-v1.
type: data-product-specification
tags:
  - type/data-product-specification
  - project/koine-os
  - worked-example
  - koine-loop
  - draft
---

# Data product specification, `holdings-current`

**Status:** Draft, Koine Loop iteration 2
**Author:** Callum Diaz (via `spec-new-data-product`)
**Date:** 2026-04-20

## Changes from draft-v1

Four revisions in response to `review-spec-reviewer.md` against draft-v1:

1. Callum confirmed the delivery time with Marcus and the team supplying the file. Aria approved 18:00 UK time on the same business day. This replaces the 19:00 GMT suggestion in the [original request](../sources/seed-brief-marcus-feld.md). UK time follows the local clock, including summer time.
2. Risk-team consumer named specifically (Intraday Risk).
3. Data-quality rule 3 (positive quantities) now has a declared matching test.
4. Open question has a named owner and a target resolution date.

`review-method-reviewer.md` was PASS on draft-v1; no method-level changes were required.

## One-line summary

The current snapshot of client portfolio positions, as of the most recent market close plus any intraday adjustments, refreshed once per business day.

## Contract

**Version:** v1.0

| Field | Type | Nullability | Description |
|---|---|---|---|
| `position_date` | `date` | not null | The market-close date the snapshot refers to. |
| `portfolio_id` | `varchar(32)` | not null | Portfolio identifier from `client-master`. |
| `instrument_id` | `varchar(32)` | not null | Instrument identifier from `instrument-master`. |
| `quantity` | `decimal(22,6)` | not null | Signed units held (long positive, short negative). |
| `market_value` | `decimal(22,6)` | not null | Market value in reporting currency. |
| `currency` | `char(3)` | not null | ISO 4217 currency code. |
| `asset_class` | `varchar(32)` | not null | Enum: `equity`, `fixed-income`, `fx`, `derivative`, `cash`, `other`. |

**Primary key:** `(position_date, portfolio_id, instrument_id)`

**SLA:** available by **18:00 UK business day T+0**, subject to upstream delay propagation rules declared in the `holdings-daily` contract. This version provides one daily delivery.

## Upstream dependencies

- **`holdings-daily`**, the historic event series; used to reconstruct the snapshot via the `snapshot-from-event-series` pattern. Owner: Tomasz Weiss.
- **`client-master`**, portfolio definitions. Owner: central platform reference data team.
- **`instrument-master`**, instrument definitions. Owner: central platform reference data team.
- **`valuations-daily`**, market-value calculation reference. Owner: Callum Diaz.

## Downstream consumers

- **Client Reporting team**, lead Marcus Feld (`@marcus`). Uses the product to produce daily client position statements. Target adoption: month of go-live.
- **Compliance Monitoring team**, lead Yusuf Al-Rashid (`@yusuf`). Uses the product for concentration and exposure-limit checks. Target adoption: month of go-live.
- **Intraday Risk team**, lead Elena Vasquez (`@elena`). Uses the daily positions as the starting point for the next business day's risk calculations. Target adoption: month of go-live. (Confirmed as the intended consumer by the brief author Marcus Feld; the Overnight Risk and Stress Testing teams are not in scope for v1.0.)

## Data-quality rules

1. **Uniqueness:** the primary key `(position_date, portfolio_id, instrument_id)` is unique. Test declared: `unique` on primary key (standard dbt test).
2. **Referential integrity:** every `portfolio_id` resolves to a `client-master` entry; every `instrument_id` resolves to an `instrument-master` entry. Tests declared: `relationships` on both foreign keys (standard dbt tests).
3. **Non-zero quantities:** quantities are non-zero for every row (zero-quantity positions are filtered out at the `stg_` stage). Test declared: dbt singular test `test_holdings_current_nonzero_quantity.sql` which selects rows where `quantity = 0`. The test passes when it finds no rows in the published data.
4. **Currency-market-value consistency:** `market_value` is denominated in `currency`. Reconciles against `valuations-daily` to within 0.01 of the rounded value on the same `position_date`. Test declared: custom test `test_holdings_current_valuation_reconcile.sql`.
5. **Completeness:** every portfolio in `client-master` that is marked `active` has at least one position row on any given `position_date` (catches upstream data outages). Test declared: custom test `test_holdings_current_completeness.sql`.

## Applicable patterns

- **`snapshot-from-event-series`** (blessed 2026-01-14, ADR-014). The `holdings-current` snapshot is reconstructed daily from the `holdings-daily` event series plus intraday movements. The fictional firm keeps the reference implementation in its own code library, outside this worked example.

## Open questions

- **Should the contract carry an `as_of_timestamp` field to distinguish intraday refreshes from the end-of-day snapshot, or should intraday be a separate product?** Owner: Priya Raman. Target resolution: the platform governance meeting on 13 May 2026. If not resolved by then, the spec lands at v1.0 without the field and intraday becomes a v2.0 consideration.
