---
name: Org Context Template
description: Per-instance file declaring the current organisational structure relevant to the pack. Required when the instance adopts the org-neutrality optional principle. Skills reference this file abstractly; reorg becomes a one-file edit.
type: template
tags:
  - type/template
  - principle/org-neutrality
aliases:
  - Org Context
---

# Org Context

This file declares the current organisational structure relevant to this instance. Skills and templates reference this file rather than hardcoding team names. When the organisation reorganises, edit this file and the skills keep working.

## How to use this file

1. On first adoption of the pack: edit the **Your team** section and the **Neighbouring teams** section below.
2. On reorganisation: edit the sections. Do not edit skill prompts or templates; they reference this file abstractly.
3. Keep entries short. This file is context for generators, not documentation for humans.

## Your team

Fill in the team that owns this instance.

- **Team name:** *e.g. Data and AI Architecture*
- **Team purpose (one line):** *e.g. owns the architecture practice for the data and AI platform*
- **Your role:** *e.g. Principal Architect*
- **Primary consumers:** *teams that consume this team's outputs*
- **Primary upstream producers:** *teams whose outputs this team depends on*

## Neighbouring teams

List the teams the owning team most often interacts with: upstream producers, downstream consumers, and peer teams. Three to six is typical. Add more if relevant.

| Team name | Relationship | Team purpose (one line) |
|-----------|--------------|--------------------------|
| *e.g. Platform Operations* | Upstream producer | *owns the underlying platform infrastructure* |
| *e.g. Insurance Engineering* | Downstream consumer | *consumes architecture guidance for insurance products* |

## External counterparties (if relevant)

Internal customers, business platforms, vendors, regulators, or other named entities the pack's artefacts reference.

- *e.g. Retail Banking platform team*
- *e.g. Group Risk*

## Governance forums

Where material decisions, escalations, and upward updates land.

- *e.g. Architecture Review Board, monthly*
- *e.g. Steering Committee, quarterly*

## Systems of record

The systems the pack's artefacts reference but do not replace.

- *e.g. Jira for ticket tracking*
- *e.g. ServiceNow for incidents*
- *e.g. Confluence for long-form documentation*

## Notes

- This file is intentionally template content on first install. Edit it before running any skill.
- The org-neutrality reviewer scans for hardcoded team names outside this file; if a team needs to be referenced in a skill, abstract the reference and put the concrete name here.
- Regardless of which employer or organisation this instance serves, this file is still the right mechanism. Repurpose the headings to match your context.
