---
name: Findability by Register Reviewer
description: Tier 1, optional. Audits a derivative pack's artefact-class skills for the registers convention when the instance has declared itself in scope for the principle. Checks that each artefact class has a register, that the register has CONVENTION.md and index.md, and that promotion-to-register is named in the skill specification.
type: reviewer
tags:
  - type/reviewer
  - tier/1
  - principle/findability-by-register
  - optional
aliases:
  - Findability by Register Reviewer
---

# Findability by Register Reviewer (Tier 1, optional)

## When this reviewer fires

Optional, fires only when the instance under review declares itself in scope. Declaration is by frontmatter on `koine-os-instance.md`:

```yaml
optional-principles:
  - findability-by-register
```

If not declared, the reviewer reports `SKIPPED`.

A pack whose artefacts feed a system of record that is already trivially findable (a single canonical Git repository, a well-organised intranet site with stable URLs, a database with documented querying) does not need this principle. The reviewer respects that.

## Specification

**Reviews:** the instance's `registers/` directory and the artefact-class skills that feed it.

**Reads:**

- `koine-os-instance.md`
- `registers/` directory and all subfolders
- All generator prompts that produce artefacts intended for register entry
- The pack's `README.md` and `INDEX.md`

**Writes:** a review file at the plan-specified path.

**Verdict:** `PASS`, `FAIL`, or `SKIPPED` on the first line.

## Checks

### 1. Registers folder exists

- [ ] `registers/` exists at the instance root
- [ ] `registers/README.md` explains the findability convention

**FAIL if:** missing.

### 2. Per-artefact-class register

- [ ] Each artefact class produced by a generator has a corresponding register subfolder under `registers/`
- [ ] Each register subfolder contains `CONVENTION.md` (the schema) and `index.md` (the listing)

**FAIL if:** any artefact class lacks its register.

### 3. CONVENTION.md schema completeness

For each register's `CONVENTION.md`:

- [ ] Frontmatter schema is named with all required fields
- [ ] Naming pattern for entry files is declared (typically `YYYY-MM-DD-<slug>.md`)
- [ ] Rules for entry creation, supersession, and archival are stated

**FAIL if:** schema is incomplete or absent.

### 4. Generator promotes to register

- [ ] Each generator that produces a register-eligible artefact names register promotion as part of its specification
- [ ] The Copilot adapter wrapper and Claude Code skill wrapper carry the promotion path

**FAIL if:** any artefact-class generator omits register promotion.

### 5. Index linkage from README

- [ ] The pack's `README.md` references `registers/` as the findability convention
- [ ] `INDEX.md` lists the register subfolders explicitly

**FAIL if:** registers are present but not surfaced in the navigation files.

### 6. System-of-record pointer in entries

- [ ] Each register's `CONVENTION.md` requires entries to link to the system-of-record identifier (Jira key, ticket ID, document URL, or whatever the system of record uses)
- [ ] Entries are not expected to replace the system of record, only to index it

**FAIL if:** the convention treats register entries as the system of record rather than the index to it.

## Output format

```markdown
# Findability by Register Review

**Verdict:** PASS / FAIL / SKIPPED

**Instance reviewed:** <path>
**Date:** YYYY-MM-DD

## Per-check results

### 1. Registers folder exists: PASS / FAIL
<findings>

... all 6 checks ...

## Summary

<one paragraph>
```

## Notes for the pack-builder

Adopting this principle is a commitment to a register convention alongside whatever systems of record the team already uses. The convention adds a thin findability layer in the repository; it does not displace Jira, ServiceNow, Confluence, or any other authoritative store. Pick the principle when the pack's artefacts feed external systems with poor findability (Confluence pages no one can search, ticket queues that scroll off, meeting notes that disappear). Skip when the system of record is already findable enough that an in-repo register would be duplicate work.
