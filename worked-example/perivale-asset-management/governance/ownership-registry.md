---
name: Perivale Data Platform Lab, ownership registry
description: Consolidated ownership table across the lab. Areas, primary owners, deputies, last-reviewed dates. The single place a reader looks to ask "who owns what".
type: ownership-registry
tags:
  - type/ownership-registry
  - project/koine-os
  - worked-example
  - discipline/forcing-function
created: 2026-01-07
last_reviewed: 2026-04-15
---

# Perivale ownership registry

The lab's consolidated ownership view. Each row names an area, its primary owner, the deputy (if a true step-in role exists), and when ownership was last reviewed. Reviewed at every monthly governance meeting.

## How to read this

- **Primary owner.** The named human accountable for the area's correctness, completeness, and review cadence. The person flagged when something goes wrong.
- **Deputy.** Steps in if the primary is out for an extended period (a sprint, a holiday, a leave). Distinct from "approver" or "reviewer", which are second-pair-of-eyes roles, not step-in roles.
- **Approver / reviewer.** A named role that is required for sign-off but does not step in if the primary is out. Documented in the area's nested-context file's "## Owner" section. Listed in the *Notes* column here where relevant.
- **Last reviewed.** The most recent date the row was sanity-checked at the monthly meeting. Older than three months without review is flagged.

## The registry

| Area | Primary owner | Deputy | Last reviewed | Notes |
|---|---|---|---|---|
| `governance/` (decision log, readiness tracker, gap report) | Priya Raman | None | 2026-04-15 | Aria Okonkwo approves ADRs and signs off the gap report. Approver, not deputy. |
| `data-contracts/` (contracts register) | Callum Diaz | None | 2026-04-15 | Priya Raman governance-assesses contract changes. Approver, not deputy. |
| `pattern-catalogue/` (blessed patterns, ADRs) | Priya Raman | None | 2026-04-15 | Aria Okonkwo approves ADRs. Tomasz Weiss and Callum Diaz contribute reference implementations. |
| `reference-implementations/` (dbt models, materialisations, tests) | Tomasz Weiss | None | 2026-04-15 | Callum Diaz reviews for contract conformance. Reviewer, not deputy. |
| `status/dashboard.md` | Aria Okonkwo | Priya Raman | 2026-04-15 | The lab lead owns the volatile-state surface. |
| `learnings/` | Aria Okonkwo | Priya Raman | 2026-04-15 | Quarterly learnings sweep is a lab-lead responsibility. |
| `sources/` (inbox) | Priya Raman | Aria Okonkwo | 2026-04-15 | Inbox is part of governance hygiene. |
| `daily/` (append-only log) | shared, by author | None | 2026-04-15 | Each lab member appends their own threads. No single primary; the file itself is the source of truth. |
| Forcing function (monthly governance meeting) | Aria Okonkwo | Priya Raman | 2026-04-15 | If Aria is out, Priya runs the meeting. If Priya is out, Aria runs the gap report and Tomasz covers the catalogue trigger. |

## Why some rows have no deputy

The four nested-context areas (governance, data-contracts, pattern-catalogue, reference-implementations) have a **primary plus approver** shape, not a primary plus deputy shape. The approver does not step in for the primary; they sign off on changes the primary proposes. If the primary is out, the area's work pauses; it does not transfer to the approver.

This is a deliberate design choice for a four-person lab. A team large enough to have true deputies for every area would name them. A team this size names step-in roles only for the surfaces where pause-and-resume is unacceptable: the dashboard (always current), learnings (quarterly cadence), sources (inbox cannot back up), and the forcing function (the meeting must hold).

## Ownership reviewer

The pack's `ownership-forcing-function-reviewer` audits this file at every instance audit. Specifically:

- Every row has a primary owner.
- Every row's primary owner appears in `koine-os-instance.md` as a known lab member.
- Rows where pause-and-resume is unacceptable carry a deputy.
- The forcing-function row aligns with the deputy declaration in `forcing-function.md`.
- The `last_reviewed` date is no older than three months.

## Related files

- [../forcing-function.md](../forcing-function.md), the lab's primary forcing function and its deputy declaration
- [../nested-context/governance.instructions.md](../nested-context/governance.instructions.md), governance area Owner section
- [../nested-context/data-contracts.instructions.md](../nested-context/data-contracts.instructions.md), data-contracts area Owner section
- [../nested-context/pattern-catalogue.instructions.md](../nested-context/pattern-catalogue.instructions.md), pattern catalogue Owner section
- [../nested-context/reference-implementations.instructions.md](../nested-context/reference-implementations.instructions.md), reference implementations Owner section
- [../status/dashboard.md](../status/dashboard.md), the volatile-state surface this registry cross-references
