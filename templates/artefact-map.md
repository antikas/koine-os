---
name: Artefact Map Template
description: Template for the Stage 1 output, every recurring artefact the team produces with context sources, consumers, tacit holders, and gaps
type: template
tags:
  - type/template
  - project/koine-os
  - stage/1
aliases:
  - Artefact Map
---

# Artefact Map: `<TEAM NAME>`

**Produced:** `<YYYY-MM-DD>`
**Produced by:** `<bootstrap-interview invocation or manual compilation>`
**Interview source:** `<path to interview notes>`
**Real output sample reviewed:** `<paths or description of the 1-2 weeks of real output cross-checked against>`
**Tier 1 method reviewer verdict:** `<pending | pass | fail>`

## Artefact table

Every recurring artefact the team produces. Recurring means *more than twice*. One-off work does not belong here.

| # | Artefact | Producer | Consumer(s) | Frequency | Context source | Tacit holder | Gap? |
|---|----------|----------|-------------|-----------|----------------|--------------|------|
| 1 | `<name>` | `<person>` | `<people or group>` | `<cadence>` | `<file / system / person>` | `<person>` | `<Y/N>` |

### Column definitions

- **Artefact:** the output, named by what it *is*, not how it is made. *"Sprint retrospective"*, not *"retro template"*. *"Customer call synthesis"*, not *"zoom transcript"*.
- **Producer:** named person, not role.
- **Consumer(s):** named people or named groups who read it and act on it.
- **Frequency:** weekly, sprint, monthly, quarterly, ad-hoc.
- **Context source:** where the producer currently gets the context to produce it well. Files, systems, people, memory.
- **Tacit holder:** the person whose knowledge makes this artefact good. May or may not be the producer.
- **Gap?:** `Y` if the context lives only in the tacit holder's head; `N` otherwise.

## Per-artefact detail

For every artefact flagged `Y` or ranked high in the Stage 2 bus-factor audit, produce a detail section:

### `<Artefact name>`

- **Producer:** `<person>`
- **Consumers:** `<people>`
- **Current process:** 3-5 sentences describing how this artefact is produced today
- **What makes it good:** the tacit knowledge that separates a good version from a bad one
- **What would be lost:** if the tacit holder disappeared, what specifically would degrade
- **Candidate skill name:** proposed `<generator-name>` + `<reviewer-name>` pair
- **Priority:** `high | medium | low`. based on damage-on-loss, not nice-to-have

## Context gaps

Artefacts marked `Y`, with their tacit holders. These drive the Stage 2 bus-factor audit priority list.

- `<Artefact>`: held by `<person>`. damage on loss: `<high/medium/low>`

## Candidate skill list (unranked)

Rough list of generators suggested by the artefact table. This is NOT the MVO scope. Stage 3 prunes this to three to five.

1. `<candidate name>`
2. `<candidate name>`

## What this template must not contain

- A skill list produced *before* the artefacts were mapped (Stage 1 is archaeology, not invention)
- Artefacts copied from another team (every team has its own shape)
- Roles without named people
- Tooling ("we use Jira") instead of artefacts ("we write sprint retros every two weeks")

## Related files

- `method/01-artefact-archaeology.md`: the stage this template supports
- `prompts/bootstrap-interview.md`: the prompt that populates this template
- `templates/skill-candidate.md`: the Stage 2/3 candidate template