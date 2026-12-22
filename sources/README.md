---
name: Sources Inbox
description: How the sources/ folder works in a Koine-OS instance, raw material awaiting compilation into refined artefacts
type: convention
tags:
  - type/convention
  - project/koine-os
  - discipline/sources-inbox
aliases:
  - Sources Inbox
  - Sources README
---

# Sources inbox

Raw material lands here awaiting compilation. Sources are not read raw by working prompts. They are compiled into refined artefacts first.

## The rule

Koine-OS discipline 9 is **sources inbox**: raw material (interviews, research, external articles, meeting notes, transcripts) lands in `sources/` and stays there until a compile step (a skill or a ritual) lifts the relevant signal into a refined artefact under `learnings/`, a method document, a plan, or somewhere else where it earns its place by being compiled.

## Why this matters

Raw material has a different shelf life and different trustworthiness than compiled artefacts. Mixing them corrupts the signal. A team that reads its own meeting notes as if they were policy makes bad decisions. A team that treats external articles as team knowledge builds on sand.

## What goes here

- Interview transcripts and verbatim notes
- External articles, papers, and references
- Meeting notes captured raw
- Conversation transcripts
- Anything else that needs to be processed before it can be referenced as team knowledge

## What does not go here

- Compiled artefacts, those live elsewhere (learnings, method docs, plans)
- Working artefacts in progress (use `plans/<topic>/draft-v1.md`)
- The instance's own outputs (those have their own homes)

## Suggested layout

```
sources/
├── README.md                       # this file
├── articles/
│   └── <slug>.md
├── interviews/
│   └── <YYYY-MM-DD>-<slug>.md
└── notes/
    └── <YYYY-MM-DD>-<slug>.md
```

Each source file carries minimal frontmatter (`name`, `description`, `type: source`, `source-url`, `captured: YYYY-MM-DD`) and the raw material as the body. Annotation in the source is fine; refinement is not, that happens in the compile step.

## The compile step

Define a ritual or a skill that compiles sources into refined artefacts on a cadence. Typical patterns:

- A `/compile-sources` skill that walks the inbox, proposes candidate compiled entries, and asks for confirmation
- A weekly or monthly ritual where the inbox is reviewed and signal is lifted into the right home
- An ad-hoc pull when a new piece of work needs the raw material's signal compiled

The pack ships `prompts/compile-source.md` (paired with `prompts/reviewers/compile-source-reviewer.md`) as the default skill-shaped enactment, runtime-wrapped by `adapters/claude-code/skills/example-compile-source.md` and `adapters/copilot/prompts/example-compile-source.prompt.md`. An instance may compile via a meeting ritual instead; both paths satisfy the discipline.

The point is that the compile step is a named ritual, not a vague intention. Discipline 10 (forcing functions) ties the compile step to a calendar trigger.

## Related files

- [../method/knowledge-discipline.md](../method/knowledge-discipline.md), discipline 9 (sources inbox)
- [../method/04-forcing-function-handoff.md](../method/04-forcing-function-handoff.md), how rituals trigger discipline
- [../prompts/compile-source.md](../prompts/compile-source.md), the default skill-shaped enactment of this discipline
- [../prompts/reviewers/compile-source-reviewer.md](../prompts/reviewers/compile-source-reviewer.md), the paired Tier 2 reviewer for compile-source
- [../prompts/reviewers/knowledge-discipline-reviewer.md](../prompts/reviewers/knowledge-discipline-reviewer.md), the Tier 1 reviewer that audits this surface
