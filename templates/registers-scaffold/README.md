---
name: Registers Scaffold Template
description: Scaffold for the registers convention. Required when the instance adopts the findability-by-register optional principle. Each artefact class produced by the pack gets a register subfolder containing CONVENTION.md (schema) and index.md (listing).
type: template
tags:
  - type/template
  - principle/findability-by-register
aliases:
  - Registers Scaffold
  - Findability Convention
---

# Registers Scaffold

Per-instance scaffold for the findability-by-register convention.

## What goes here

A `registers/` directory at the instance root with one subfolder per artefact class produced by the pack. Each subfolder contains:

- `CONVENTION.md` — the schema for entries in this register (required frontmatter fields, naming pattern, supersession rules)
- `index.md` — the listing, grouped by status or chronologically, with a one-line pointer per entry
- Individual entry files named `YYYY-MM-DD-<slug>.md`

A pack-level `registers/README.md` explains the convention to adopters.

## Why this exists

Systems of record like Jira, Jira Align, ServiceNow, and Confluence hold the authoritative record of most artefacts, but they are often not findable later. Search is poor; permissions are uneven; threads scroll past; meeting notes evaporate.

A register is a markdown index that:

- Sits in the repo where the pack already operates.
- Is grep-able, diff-able, and reviewable in pull requests.
- Links to the system-of-record identifier (Jira key, ServiceNow incident ID, Confluence URL).
- Survives reorganisations because it is declarative, not tool-coupled.

Registers do not replace systems of record. They make systems of record findable.

## Files in this template folder

- `README.md` (this file)
- `register-readme-template.md` — copy to `registers/README.md` in your instance, edit the artefact-class table
- `convention-template.md` — copy to `registers/<class>/CONVENTION.md` per artefact class, fill in the schema
- `index-template.md` — copy to `registers/<class>/index.md` per artefact class

## Skill integration

Every generator that produces a register-eligible artefact must:

1. Name the register destination in its specification.
2. Either write the artefact directly to the register, or write a draft and instruct the user to promote on review pass.
3. Update the register's `index.md` when an entry is added.

The findability-by-register Tier 1 reviewer checks all of the above.
