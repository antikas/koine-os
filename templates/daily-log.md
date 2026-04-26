---
name: Daily Log Template
description: The append-only activity log template for a Koine-OS instance, date header, entry structure, delta notation
type: template
tags:
  - type/template
  - project/koine-os
  - discipline/daily-log
aliases:
  - Daily Log Template
---

# Daily Log Template

## The rule

Koine-OS discipline 5 is **append-only daily log**. Every day the instance is touched, a `daily/YYYY-MM-DD.md` file captures what happened. Append only, never edit past entries.

## File naming

- One file per day, named `daily/YYYY-MM-DD.md`
- ISO date format, zero-padded (`2026-04-10`, not `2026-4-10`)
- Past entries are immutable; new entries are new files or appended sections to the current day's file

## Minimum file structure

```markdown
---
name: <YYYY-MM-DD Daily Log>
description: Cross-area activity log for <YYYY-MM-DD>
type: daily
tags:
  - type/daily
  - project/<team-or-vault-name>

aliases: []
---

# <YYYY-MM-DD>

<One-line summary of the day's main thread, if one exists>

## <Thread or section name>

<What happened, who was involved, what changed. Use delta notation for file changes.>

- ADDED: `<path>`, `<brief>`
- MODIFIED: `<path>`, `<brief>`
- REMOVED: `<path>`, `<brief, but remember: archive-not-delete>`

## Previously logged

Append-only, never rewrite. If earlier entries in the day need correction, append a correction note below them, do not edit them in place.
```

## Entry conventions

### One file per day

Each calendar date has exactly one file. If the day has multiple threads of activity, use `##` headers within the file for each thread. Do not split into multiple files per day.

### Append only

Past entries are immutable. Corrections go below the original with a correction note, not as inline edits. This is the same rule as git commit history: the log is the history, not a scratchpad.

### Delta notation

Every file change mentioned in the log uses the ADDED / MODIFIED / REMOVED convention from discipline 3:

- **ADDED:** new file
- **MODIFIED:** existing file changed
- **REMOVED:** file removed (remember: archive-not-delete means most removals are archives)

This makes the daily log parseable as a change history without needing to open git.

### Thread structure

Use `##` headers for distinct threads of work. A day might have:

```markdown
## Data platform instance: contract review

- ADDED: <files>
- MODIFIED: <files>

## Architecture team instance: pattern review

- ADDED: <files>

## Cross-project

- MODIFIED: VAULT_INDEX.md. new section```

### Delta summaries per thread

Each thread section can optionally end with a delta summary listing what changed, which makes the file scannable.

### Status markers

Threads can end with a status marker that summarises where the work stands at day's end:

```
STATUS: Session E complete. Session F pending. Awaiting approval before continuing.
```

Future readers scan status markers to find the handoff state at day's end.

## Cadence and coverage

- **Minimum:** one entry per day the instance was touched
- **Gaps:** days with no activity do not need entries; gaps of more than a week without entries are flagged by the knowledge discipline reviewer as a signal the instance may have stalled
- **Completeness:** the daily log is not an exhaustive log of every keystroke; it captures the significant activity, decisions, and file changes a future reader would need to reconstruct the day's story

## What the knowledge discipline reviewer checks

- Is `daily/` present and populated?
- Are recent entries present (not more than a week since the last entry, unless the instance is intentionally idle)?
- Are past entries append-only (no git diff shows edits to historical entries)?
- Do recent entries use delta notation for file changes?
- Do significant activities (Koine Loop cycles, forcing function firings, core back-fills) appear in the log?

## What the daily log must not contain

- Per-keystroke logs (the log is for significant activity, not a transcript)
- Edits to past entries (append-only)
- Credential or sensitive data (the log is committed)
- Ephemeral task state that belongs in `status/dashboard.md` instead

## Related files

- `method/knowledge-discipline.md`: discipline 5 (append-only daily log)
- `method/knowledge-discipline.md` discipline 3: the canonical source for delta notation convention in this pack
- `prompts/reviewers/knowledge-discipline-reviewer.md`: the Tier 1 reviewer that audits daily logs