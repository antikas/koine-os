---
name: Archive Header Template
description: Provenance header prepended to any file moved to archive/, when, why, what replaced it, and who authorised the archive
type: template
tags:
  - type/template
  - project/koine-os
  - discipline/archive-not-delete
aliases:
  - Archive Header
  - Provenance Header
---

# Archive Header Template

## Purpose

Koine-OS discipline 2 is **archive-not-delete**: superseded content never gets deleted; it moves to `archive/` with a provenance header explaining why. The header makes the archived file self-describing so that anyone opening it years later understands its state without needing to reconstruct context from git blame.

## The header

Prepend this YAML-plus-prose block to any file moved to `archive/`. The original frontmatter is preserved after the archive header (not replaced).

```markdown
---
archived: true
archived-date: <YYYY-MM-DD>
archived-by: <person who authorised the archive>
archived-reason: <one paragraph: why this was archived>
superseded-by: <path to the file that replaced this, or "none, content no longer needed">
original-path: <the path this file had before being moved to archive/>
original-frontmatter-preserved: true
---

# ARCHIVED: <original file title>

**This file is archived:** Content below is preserved for historical reference but is no longer authoritative. Do not read this as current guidance.
- **Archived on:** `<YYYY-MM-DD>`
- **Archived by:** `<person>`
- **Reason:** `<one sentence>`
- **Current guidance:** `<link to superseded-by path or brief explanation if no replacement exists>`
- **Original path:** `<path>`

---

<Original file content begins here, including its original frontmatter if any>
```

## Rules

1. **Never delete:** If a file is no longer needed, move it to `archive/`, not to the bin.
2. **Never overwrite:** If a file is replaced by a new version, archive the old one first, then create the new one.
3. **Every archived file gets a header:** No exceptions. A bare file in `archive/` is a bug.
4. **The header is additive:** The original frontmatter is preserved below the archive header, not overwritten.
5. **The reason field is required:** "Outdated" is not a reason. Name what changed and why the new version is better.

## Directory layout in archive/

`archive/` mirrors the vault's original structure so archived content remains navigable by its original path:

```
archive/
├── CONVENTION.md                     # explains the archive-not-delete rule
├── projects/
│   └── example-series/
│       └── status.md                 # archived from projects/example-series/status.md
├── concepts/
│   └── <archived concept>.md
└── learnings/
    └── <archived learning>.md
```

## What the knowledge discipline reviewer checks

- Does `archive/CONVENTION.md` exist and point at this template?
- Does every file in `archive/` have a valid archive header?
- Are there recent file deletions in git log that should have been archives?
- Does every archived file have a `superseded-by` field (either a path or an explicit "none")?

## Example archived file

```markdown
---
archived: true
archived-date: 2026-02-26
archived-by: <archiver-name>
archived-reason: >
  Part 1 of the Example Series was published. The working folder is archived;
  future entries in the series live under the new published-series directory.
superseded-by: projects/published-series/example-series/
original-path: projects/example-series/status.md
original-frontmatter-preserved: true
---

# ARCHIVED: Example Series: Status

**This file is archived:** Content below is preserved for historical reference but is no longer authoritative.
- **Archived on:** 2026-02-26
- **Archived by:** <archiver-name>
- **Reason:** Part 1 published; series moved under the new published-series directory
- **Current guidance:** projects/published-series/example-series/
- **Original path:** projects/example-series/status.md

---

<original frontmatter and content preserved unchanged below>
```

## Related files

- `method/knowledge-discipline.md`: discipline 2 (archive-not-delete)
- `archive/CONVENTION.md` (in any instance). the convention file every instance ships with, pointing at this template