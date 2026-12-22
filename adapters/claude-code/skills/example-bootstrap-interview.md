---
name: koine-bootstrap-interview
description: Interview a team lead to produce an initial artefact map for a new Koine-OS instance, Stage 1 of the method
---

> Worked example wrapper body. Copy this file into `.claude/skills/koine-bootstrap-interview/SKILL.md` (`.claude/skills/<name>/SKILL.md`) in your instance.

# koine-bootstrap-interview

Thin Claude Code wrapper around the Koine-OS bootstrap-interview neutral prompt. The authoritative content lives in the source file below, do not duplicate it here.

**Source:** `koine-os/prompts/bootstrap-interview.md`
**Paired reviewer(s):** `koine-os/prompts/reviewers/method-reviewer.md`
**Specification declared by:** the source prompt's frontmatter and body
**Output path convention:** `plans/YYYY-MM-DD-bootstrap/draft-v<N>.md`
**Method stage:** Stage 1, Artefact Archaeology (see `koine-os/method/01-artefact-archaeology.md`)

## Invocation

When this skill is invoked:

1. Read the source neutral prompt in full
2. Confirm the invocation has the required inputs: team name, team lead identity, one to two weeks of real team output (document lists, PR histories, or similar)
3. Resolve required inputs from the request, approved plan and authorised sources. Ask only about a missing or ambiguous required fact. Keep independent steps moving.
4. Apply the prompt's transformation: conduct the structured interview, produce an artefact map
5. Write output to `plans/YYYY-MM-DD-bootstrap/draft-v1.md`
6. Return a pointer to the output file and an invocation record for the plan file
7. Do NOT invoke the method reviewer automatically. naming the reviewer is the plan file's job

## Example invocation (plan mode)

```
[plan mode activated]
Task: bootstrap a new Koine-OS instance for Team Billing
Generator: koine-bootstrap-interview
Inputs:
  - team name: Team Billing
  - team lead: <name>
  - real output sample: ./billing-team-last-fortnight/

Reviewers to invoke after generator: method-reviewer, context-architecture-reviewer
Output: plans/2026-05-14-team-billing-bootstrap/draft-v1.md
Iteration cap: 4
```

## This is a worked example

This file is one of several example wrappers shipped with the Claude Code adapter to show the wrapping pattern in practice. It references the neutral prompt `bootstrap-interview.md` in `koine-os/prompts/`.

The pattern it demonstrates is what every instance's `.claude/skills/` directory will look like: a thin wrapper per neutral prompt, each pointing at its source, each declaring its paired reviewer(s), each naming the Koine Loop output path convention.
