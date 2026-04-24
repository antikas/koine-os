---
name: Forcing Function Registry Template
description: Template for the Stage 4 output, the forcing function that keeps the instance alive, with trigger, owners, and first-cycle evidence
type: template
tags:
  - type/template
  - project/koine-os
  - stage/4
aliases:
  - Forcing Function Registry
---

# Forcing Function Registry: `<TEAM NAME>`

**Declared:** `<YYYY-MM-DD>`
**Owner of the forcing function itself:** `<person>`
**Review cadence:** `<when the forcing function's health is itself reviewed>`
**Tier 1 ownership-and-forcing-function reviewer verdict:** `<pending | pass | fail>`

## The primary forcing function

**Name:** `<short name, e.g. "feature-launch-gate", "quarterly-adr-sweep">`
**Tied to ritual:** `<existing team ritual, weekly sync, sprint review, release cut, quarterly committee, etc.>`
**Frequency:** `<weekly | sprint | monthly | quarterly>` (minimum quarterly for most domains)

### Trigger (codified unambiguously)

> **When** `<EVENT>`, **the team** `<ACTION>` **before** `<DOWNSTREAM GATE CAN PROCEED>`.

Example patterns:
- Product: *When a feature is marked ready to ship, the team updates the repo before the feature can be marked shipped in the tracker.*
- Architecture: *When the quarterly architecture review happens, the team runs the ADR schedule sweep before the meeting can close.*
- Legal: *When a policy is approved, the team updates the policy register and training materials before the policy can be published to the intranet.*
- SRE: *When an incident post-mortem is written, it is written through the pack before the incident can be marked closed.*
- Data: *When a schema change is merged, it runs through the data product review skill before the PR can be approved.*

The trigger must be enforceable. "Everyone should update it" is not a forcing function; it is a hope.

### Coverage

Does this forcing function exercise the whole instance or just one corner? A good forcing function touches multiple team areas on each firing.
- **Areas exercised:** `<list of areas from the context hierarchy>`
- **Areas NOT exercised by the primary forcing function:** `<any gaps that need a secondary forcing function>`

## Secondary forcing functions (if any)

If the primary cannot cover every area, declare secondaries. Do not invent rituals, find existing ones.

| Name | Ritual | Areas exercised | Owner |
|------|--------|-----------------|-------|
| `<name>` | `<existing ritual>` | `<areas>` | `<person>` |

## Ownership registry

Every skill area from the MVO has a named owner with a backup. Unowned areas rot fastest.

| Area | Primary owner | Backup | Last reviewed |
|------|---------------|--------|---------------|
| `<area 1>` | `<person>` | `<person>` | `<YYYY-MM-DD>` |
| `<area 2>` | `<person>` | `<person>` | `<YYYY-MM-DD>` |

## First-cycle evidence

Stage 4 is not complete until one forcing-function cycle has been exercised successfully with the owners present. Record the evidence here.
- **First cycle date:** `<YYYY-MM-DD>`
- **What was updated:** `<which files, which areas>`
- **Who was present:** `<people>`
- **Issues encountered:** `<what did not go smoothly>`
- **Actions taken:** `<what was adjusted based on the first cycle>`

## Recent firings

Append-only log of every forcing function firing. The Tier 1 reviewer reads this to check that the forcing function is not theoretical.

| Date | Fired | Owner on duty | Outcome | Issues |
|------|-------|---------------|---------|--------|
| `<YYYY-MM-DD>` | `<primary | secondary>` | `<person>` | `<clean | issues | missed>` | `<brief>` |

## Anti-patterns

- **Inventing a new ritual:** The team will resist. Use an existing one.
- **Choosing a ritual that is too infrequent:** Annual reviews are not forcing functions. Quarterly is the minimum for most domains; weekly or sprint is better.
- **Choosing a ritual that only touches one corner of the instance:** Coverage matters.
- **"Everyone should" wording:** Not a trigger. Rewrite until the trigger names a specific event, a specific action, and a specific downstream gate.
- **No first-cycle evidence:** An unfired forcing function is not a forcing function.
- **Owners by role, not by person:** Roles rotate; names do not.

## Related files

- `method/04-forcing-function-handoff.md`: the stage that produces this registry
- `method/knowledge-discipline.md`: discipline 10 (forcing functions) is enforced via this registry
- `prompts/reviewers/ownership-forcing-function-reviewer.md`: the Tier 1 reviewer that audits this file