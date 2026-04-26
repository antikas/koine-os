# Perivale Data Platform Lab, root context (Claude Code runtime)

Thin root context for the Perivale Data Platform Lab's Koine-OS instance. Sessions start here and drill into nested context as the work requires.

## The lab

Four-person data platform lab inside a larger data organisation at a UK-scale asset manager. The lab builds and maintains reference data products, runs the data contract review pipeline, and stewards the pattern catalogue the wider platform adopts.

### Members

- **Aria Okonkwo**, lab lead. Owns team context, method compliance, the monthly platform governance meeting. Handle: `@aria`.
- **Tomasz Weiss**, data engineer. Owns reference implementations, SQL and dbt conventions. Handle: `@tomasz`.
- **Priya Raman**, governance analyst. Owns pattern catalogue, decision log, readiness tracker. Handle: `@priya`.
- **Callum Diaz**, reference-implementation engineer. Owns data contracts register, data product specification template, consumer onboarding. Handle: `@callum`.

## Method

The lab runs Koine-OS. In a real instance, the pack lives at `koine-os/` as a snapshot, and the method documents resolve at `koine-os/method/`. The at-a-glance map is `koine-os/method/00-overview.md`; every significant artefact produced by the lab goes through the Koine Loop documented in `koine-os/method/the-koine-loop.md`. The paths above are how this file would resolve inside a populated instance, not within the public pack repository.

## Ownership

Skill and area ownership is recorded in [governance/ownership-registry.md](governance/ownership-registry.md). Every skill has a named owner and a named deputy. Owners are people, not roles.

## Status

Volatile lab state lives in [status/dashboard.md](status/dashboard.md). Read it first in every session. It names active threads, open blockers, recent significant changes, and the next forcing-function date.

## Domain areas

Nested context loads progressively as the work touches each area.

- **`data-contracts/`**, contract register, consumer register, breaking-change taxonomy, review pipeline pointers. See [data-contracts/CLAUDE.md](data-contracts/CLAUDE.md) when in this area.
- **`reference-implementations/`**, SQL and dbt conventions, materialisation decision tree, testing conventions. See [reference-implementations/CLAUDE.md](reference-implementations/CLAUDE.md) when in this area.
- **`governance/`**, decision log, readiness tracker, gap report, forcing function. See [governance/CLAUDE.md](governance/CLAUDE.md) when in this area.
- **`patterns/`**, promotion criteria, pattern ADR shape, migration conventions, reference-implementation pairing rule. See [patterns/CLAUDE.md](patterns/CLAUDE.md) when in this area.

## Conventions

- **Plans:** every significant output is produced inside a `plans/YYYY-MM-DD-<topic>/` folder following the [plans-folder-convention](koine-os/templates/plans-folder-convention.md). The plan file names the generator, the inputs, the reviewers. No generator runs without a plan file.
- **Daily log:** append-only at [daily/YYYY-MM-DD.md](daily/). One file per day the lab is touched.
- **Learnings:** cross-project and cross-session lessons go to [learnings/](learnings/) with their own INDEX.
- **Archive, not delete:** superseded content moves to [archive/](archive/) with a provenance header. See [koine-os/templates/archive-header.md](koine-os/templates/archive-header.md).
- **Delta notation:** every commit touching knowledge uses ADDED / MODIFIED / REMOVED with a one-line reason.

## Forcing function

The lab's primary forcing function is the **monthly platform governance meeting**, see [forcing-function.md](governance/forcing-function.md). The meeting cascades over three disciplines per firing: the gap report (intent-readiness reconciliation), the pattern catalogue refresh, and the contract change log review. Missing the meeting triggers the recovery protocol named in the forcing-function file.
