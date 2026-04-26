---
name: Perivale Data Platform Lab, sources inbox
description: Raw material awaiting compilation. One example source stub shipped with the worked example.
type: convention
tags:
  - type/convention
  - project/koine-os
  - worked-example
  - discipline/sources-inbox
aliases:
  - Perivale Sources Inbox
---

# Perivale sources inbox

Raw material lands here awaiting compilation into refined artefacts. Sources are not read raw by working prompts; a compile step lifts the relevant signal first.

## What goes here in the lab

- Briefs from downstream consumer teams (e.g. Client Reporting), captured before they are spec'd
- Interview notes from architecture-function consultations
- External articles or papers cited in pattern blessings

## What does not

- The lab's own outputs (specs, contracts, decision log entries) — those have their own homes
- Working artefacts in progress — those live in `plans/<topic>/draft-v*.md`

## Layout

```
sources/
├── README.md                          # this file
└── seed-brief-marcus-feld.md          # example source, the brief that seeded holdings-current
```

Additional subfolders (`articles/`, `interviews/`) are added when the inbox grows enough to warrant them.

## The compile step

The lab compiles the inbox at each monthly governance meeting. Discipline 9 (sources inbox) is paired with the second-Tuesday meeting via the `extract-learning` skill: the meeting attendees walk the inbox, lift signal into the right home (learnings, method docs, plan folders), and clear the compiled items.

## Related files

- [seed-brief-marcus-feld.md](seed-brief-marcus-feld.md), example source referenced by `koine-loop-run/plan.md`
- [../../../method/knowledge-discipline.md](../../../method/knowledge-discipline.md), discipline 9 (sources inbox) — pack-side
