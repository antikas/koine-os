# Perivale Data Platform Lab - root context

This is the runtime-neutral root context for the fictional Perivale Koine-OS instance. Sessions start here and load narrower context only when needed.

## The lab

The four-person lab sits inside a larger data organisation at a fictional UK-scale asset manager. It builds reference data products, runs contract review, and stewards the shared pattern catalogue.

- Aria Okonkwo leads the lab and owns team context, method compliance, and monthly governance. Handle: `@aria`.
- Tomasz Weiss owns reference implementations, SQL, and dbt conventions. Handle: `@tomasz`.
- Priya Raman owns the pattern catalogue, decision log, and readiness tracker. Handle: `@priya`.
- Callum Diaz owns data contracts, the product specification template, and consumer onboarding. Handle: `@callum`.

## Method and ownership

The instance uses Koine-OS. Start with `koine-os/method/00-overview.md` and apply `koine-os/method/the-koine-loop.md` to significant artefacts.

`governance/ownership-registry.md` records a named owner and deputy for every skill. Ownership belongs to people.

## State and local context

Read `status/dashboard.md` at the start of an instance session. It owns volatile lab state, blockers, recent changes, and the next forcing-function date.

Load the relevant local context for `data-contracts/`, `reference-implementations/`, `governance/`, or `patterns/` only when work enters that area.

## Conventions

- Significant work uses `plans/YYYY-MM-DD-<topic>/` and names its generator, inputs, and reviewers.
- Daily activity appends to `daily/YYYY-MM-DD.md`.
- Durable cross-session lessons belong in `learnings/`.
- Superseded content moves to `archive/` with provenance.
- Knowledge commits use ADDED, MODIFIED, or REMOVED delta notation.

## Forcing function

The monthly platform governance meeting is the primary forcing function. It drives the gap report, pattern catalogue refresh, and contract change-log review.

Missing the meeting invokes the recovery protocol in `governance/forcing-function.md`.

## Supported runtimes

All four runtimes load this file as their single shared root context:

- **Claude Code:** loads this file through the thin `CLAUDE.md` shim (`@AGENTS.md`).
- **Codex:** reads `AGENTS.md` natively alongside its session-start hook and global router.
- **Antigravity:** loads `AGENTS.md` through its configured desktop app plugin rule or CLI rule.
- **GitHub Copilot:** is directed to this file by the thin `.github/copilot-instructions.md` pointer shim, paired with `applyTo:` scoped `.github/instructions/*.instructions.md` files.
