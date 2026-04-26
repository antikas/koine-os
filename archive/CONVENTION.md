---
name: Archive Convention
description: How the archive/ folder works in a Koine-OS instance, the archive-not-delete discipline in practice
type: convention
tags:
  - type/convention
  - type/archive
  - project/koine-os
  - discipline/archive-not-delete
aliases:
  - Archive Convention
---

# Archive convention

Items in this directory are **superseded, not deleted**. History is preserved.

## The rule

Koine-OS discipline 2 is **archive-not-delete**: superseded content moves to `archive/` with a provenance header explaining when it was archived, why, and what replaced it. Never `rm`. Never silent overwrite.

## When to archive

- A file is superseded by a newer version
- A thread is complete or abandoned
- A document's framing has fundamentally changed
- A decision is reversed and the original record needs to be preserved as historical context

## How to archive

1. Move the file to `archive/<original-path>` (preserving directory structure so the archived file is still findable by its original location)
2. Prepend the provenance header from [../templates/archive-header.md](../templates/archive-header.md) above the file's original frontmatter
3. Update any index entries to point at the archived location (or remove them if the entry is no longer needed)
4. Update `status/dashboard.md` to remove or close the corresponding thread

## What does not get archived

Three exceptions, where update-in-place is the right move instead of archiving:

- **Daily logs.** Already append-only history. Editing past entries is forbidden, but old entries do not get archived either.
- **Learnings.** Accumulate, do not get superseded. Update in place using delta notation.
- **Decision logs.** Historical records by design. Add new decisions; never archive old ones.

## Directory structure

`archive/` mirrors the original layout so an archived file is still navigable by its original path:

```
archive/
├── CONVENTION.md                     # this file
├── method/
│   └── <archived-method-doc>.md
├── prompts/
│   └── <archived-prompt>.md
└── templates/
    └── <archived-template>.md
```

## Related files

- [../templates/archive-header.md](../templates/archive-header.md), the provenance header template
- [../method/knowledge-discipline.md](../method/knowledge-discipline.md), discipline 2 (archive-not-delete)
- [../prompts/reviewers/knowledge-discipline-reviewer.md](../prompts/reviewers/knowledge-discipline-reviewer.md), the Tier 1 reviewer that audits this surface
