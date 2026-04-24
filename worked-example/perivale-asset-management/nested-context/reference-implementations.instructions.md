---
applyTo: reference-implementations/**
description: Context loaded when editing files under reference-implementations/. Covers the SQL and dbt conventions, materialisation choices, and testing.
---

# reference-implementations/ nested context

Loads when the active file is under `reference-implementations/`.

## What lives here

- `CONVENTIONS.md`, the lab's SQL and dbt conventions.
- `TESTING.md`, the test conventions (required tests per model type, optional tests, how dbt tests map to the contract fields).
- `<product-name>/`, one folder per reference implementation. Contains the dbt models, the compiled SQL samples, the test set, and a short `README.md`.
- `INDEX.md`, the one-line-per-product index.

## SQL and dbt conventions

Core rules. Deviations land as learnings, not as silent exceptions.

- **Naming:** `stg_<source>__<entity>` for staging, `int_<entity>__<purpose>` for intermediate, `dim_<entity>` and `fct_<event>` for marts.
- **Source contract fields are carried through unchanged** from `stg_` onwards. Any transformation of a contract field happens in an `int_` model and is documented in the intermediate model's SQL header.
- **Materialisations:** `view` for staging, `ephemeral` for intermediate that is used in one place, `table` for intermediate reused more than twice, `incremental` for marts where the partition key is stable. The decision tree is in `CONVENTIONS.md`.
- **Timezones:** every timestamp field is UTC at the contract surface. Display conversions happen in reporting, not in the reference implementation.
- **Primary keys:** every `stg_` has a declared unique key test; every `dim_` has a surrogate key; every `fct_` has the natural event key declared.

## Testing conventions

Every model has:

- `not_null` tests on every contract-required field.
- A `unique` test on the primary key.
- A `relationships` test on every foreign key that points to a `dim_` model maintained by the lab.
- Custom tests where the contract declares invariants that standard tests cannot cover (for example, "sum of positions by portfolio equals the portfolio NAV").

Custom test SQL lives next to the model it tests, under `tests/`. The test's name matches the invariant it asserts.

## Pattern pairing

Every blessed pattern in [patterns/catalogue.md](../patterns/catalogue.md) has a paired reference implementation here. If a pattern is blessed without an implementation, the pattern reviewer flags the ADR as incomplete and the pattern is demoted to candidate status.

## Owner

Tomasz Weiss owns the reference implementations. Callum Diaz reviews for contract conformance. A reference implementation that lands without Callum's contract sign-off is flagged by the ownership reviewer.
