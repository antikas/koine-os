---
name: Daily Log Convention
description: How the daily/ folder works in a Koine-OS instance, the append-only flight recorder for cross-thread activity
type: convention
tags:
  - type/convention
  - project/koine-os
  - discipline/daily-log
aliases:
  - Daily Log Convention
---

# Daily log convention

The instance's flight recorder. One file per day the instance was touched, named `YYYY-MM-DD.md`. Append only. Past entries are immutable.

## The rule

Every day the instance is touched, `daily/YYYY-MM-DD.md` captures what happened: thread, activity, file deltas, decisions, status markers. Future readers (human or AI agent) reconstruct the day's story from this file alone.

## The template

The full file template lives at [../templates/daily-log.md](../templates/daily-log.md). Use it directly.

## Conventions in one paragraph

One file per calendar date. Use `##` headers for distinct threads within the day. Mark every file change with delta notation (ADDED / MODIFIED / REMOVED). End each thread with a status marker if a handoff is needed. Append corrections below the original entry, never edit it in place. Gaps of more than a week without entries signal that the instance may have stalled, the knowledge discipline reviewer flags this.

## What belongs here

- Significant activity on any thread the instance owns
- File deltas with one-line reasons
- Decisions taken and their context
- Handoff status at end of session

## What does not belong here

- Per-keystroke transcripts
- Volatile state, that lives in `status/dashboard.md`
- Edits to past entries, the log is append-only
- Credentials or sensitive data

## Related files

- [../templates/daily-log.md](../templates/daily-log.md), the canonical file template
- [../method/knowledge-discipline.md](../method/knowledge-discipline.md), discipline 5 (append-only daily log)
- [../prompts/reviewers/knowledge-discipline-reviewer.md](../prompts/reviewers/knowledge-discipline-reviewer.md), the Tier 1 reviewer that audits this folder
