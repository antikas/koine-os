---
name: Learnings Index
description: Index of cross-cutting learnings discovered while operating this instance, lessons, anti-patterns, generalisable insights
type: index
tags:
  - type/index
  - project/koine-os
  - discipline/learnings
aliases:
  - Learnings Index
---

# Learnings

Cross-cutting patterns discovered while operating the instance. Lessons learned, anti-patterns spotted, insights that apply across more than one thread of work.

This file is the index. Each learning lives in its own file under `learnings/<slug>.md` and gets a one-line entry below.

## Entries

*(none yet, this is a fresh instance)*

## When to write a learning

Write a learning file when a pattern surfaces that:

- Applies to more than one current or future piece of work
- Would prevent a recurrence of a recent failure if remembered
- Captures a useful generalisation that is not obvious from the code or the artefacts
- Is the kind of thing a new team member or a fresh AI session should know early

Do not write a learning for:

- One-off bug fixes (use the commit message)
- Decisions specific to a single artefact (use the artefact itself, or a plan file)
- Information that already lives in a method document or a reviewer prompt

## Format

Each learning is a single markdown file with frontmatter:

```yaml
---
name: <one-line title>
description: <one-line description for the index>
type: learning
tags:
  - type/learning
  - <domain tag, e.g. domain/data-platform, domain/agent-workflow>
aliases:
  - <alternate names>
created: YYYY-MM-DD
---
```

The body has at minimum:

- **The pattern.** What was observed.
- **The context.** Where it applies and where it does not.
- **What to do.** The concrete guidance.
- **Source.** What surfaced this (a project, a review, an incident).

Update in place using delta notation rather than archiving, learnings accumulate, they do not get superseded.

## Related files

- [../method/knowledge-discipline.md](../method/knowledge-discipline.md), discipline 8 (learnings as first-class content)
- [../method/05-factory-feedback-loop.md](../method/05-factory-feedback-loop.md), how learnings can be lifted into the Koine-OS core
- [../prompts/reviewers/knowledge-discipline-reviewer.md](../prompts/reviewers/knowledge-discipline-reviewer.md), the Tier 1 reviewer that audits this folder
