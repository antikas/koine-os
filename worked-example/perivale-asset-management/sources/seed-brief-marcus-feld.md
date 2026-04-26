---
name: Seed brief, holdings-current data product
description: Raw brief from Marcus Feld (Client Reporting team lead) seeding the holdings-current spec. Captured verbatim; not yet compiled into the spec.
type: source
source-author: Marcus Feld, Client Reporting team lead
captured: 2026-04-06
tags:
  - type/source
  - project/koine-os
  - worked-example
  - domain/data-platform
---

# Seed brief, holdings-current

Verbatim brief, captured during a 30-minute conversation with Marcus Feld two weeks before the lab opened the bootstrap plan. Compiled into the spec via the `spec-new-data-product` skill at `plans/2026-04-20-holdings-current-bootstrap/`.

## What Marcus said

Client Reporting needs a single source for current portfolio positions per client. We currently stitch it together from `holdings-daily` plus same-day adjustments and we get it wrong about once a week. We want a snapshot that says "as of this minute, client X holds these positions at these market values". Daily refresh is fine. Intraday would be nice eventually but is not v1.

## Open questions Marcus raised

- Does client master include ISA/SIPP wrappers? (Yes, per `client-master.contract.md`.)
- Does instrument master cover OTC swaps? (No; out of scope for v1.)
- What is the SLA on EOD availability? (Marcus suggested 19:00 GMT; spec to confirm.)

## Status

Compiled into `plans/2026-04-20-holdings-current-bootstrap/draft-v1.md` on 2026-04-20. This source file remains as the audit trail of the original brief.
