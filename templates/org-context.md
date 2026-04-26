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

- **Team name:** *e.g. `<your team's name, however your org refers to it>`*
- **Team purpose (one line):** *e.g. `<one line stating the team's reason to exist>`*
- **Your role:** *e.g. `<your role title, lab lead, tech lead, principal practitioner, senior PM, or whatever fits>`*
- **Primary consumers:** *teams that consume this team's outputs*
- **Primary upstream producers:** *teams whose outputs this team depends on*

## Neighbouring teams

List the teams the owning team most often interacts with: upstream producers, downstream consumers, and peer teams. Three to six is typical. Add more if relevant.

| Team name | Relationship | Team purpose (one line) |
|-----------|--------------|--------------------------|
| *Upstream team A* | Upstream producer | *what they produce that flows into your work* |
| *Downstream team B* | Downstream consumer | *what they consume from your work* |
| *Peer team C* | Peer | *adjacent practice, occasional collaborator* |

## External counterparties (if relevant)

Internal customers, business platforms, vendors, regulators, or other named entities the pack's artefacts reference.

- *Customer-facing team or function relevant to the pack's outputs*
- *Central or shared-services function the pack interacts with*
- *Regulator, auditor, or compliance contact, if applicable*

## Governance forums

Where material decisions, escalations, and upward updates land. Pick the cadences and forum names that exist in your org; do not invent forums for the pack.

- *A peer-level review forum, monthly or sprint cadence*
- *An upward-facing steering forum, quarterly or as-needed*

## Systems of record

The systems the pack's artefacts reference but do not replace. List the ones an adopter actually uses; the examples below are common but not prescriptive.

- *Ticketing or work-tracking system*
- *Long-form documentation system*
- *Incident or change management system, if relevant*

## Notes

- This file is intentionally template content on first install. Edit it before running any skill.
- The example placeholders above are deliberately generic. They illustrate the shape of each section without implying any specific industry, employer, or org type. An adopter in any industry (asset management, retail, healthcare, manufacturing, public sector, research, etc.) replaces them with concrete values from their own context.
- The org-neutrality reviewer scans for hardcoded team names outside this file; if a team needs to be referenced in a skill, abstract the reference and put the concrete name here.
- Regardless of which employer or organisation this instance serves, this file is still the right mechanism. Repurpose the headings to match your context.
