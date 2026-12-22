---
agent: agent
description: Interview a team lead to produce an initial artefact map for a new Koine-OS instance, Stage 1 of the method
---

# /koine-bootstrap-interview

Thin Copilot wrapper around the Koine-OS bootstrap-interview neutral prompt. The authoritative content lives in the source file below, do not duplicate it here.

**Source:** `koine-os/prompts/bootstrap-interview.md`**Paired reviewer(s):** `koine-os/prompts/reviewers/method-reviewer.md`**Specification declared by:** the source prompt's frontmatter and body
**Output path convention:** `plans/YYYY-MM-DD-bootstrap/draft-v${N}.md`
**Method stage:** Stage 1, Artefact Archaeology (see `koine-os/method/01-artefact-archaeology.md`)

## Invocation

When this prompt is invoked via `/koine-bootstrap-interview`:

1. Read the source neutral prompt in full. Use `#file:koine-os/prompts/bootstrap-interview.md` to load it.
2. Confirm the invocation has the required inputs: team name, team lead identity, one to two weeks of real team output (document lists, PR histories, or similar as `#file:` references).
3. Resolve inputs from the request, approved plan and authorised sources. Ask the team lead only for facts that remain missing or ambiguous.
4. Apply the prompt's transformation: conduct the structured interview, produce an artefact map.
5. Write output to the draft path named in the active plan file. Reuse an approved plan. If a required plan is missing, prepare it and obtain the required approval before execution.
6. Return a pointer to the output file and an invocation record for the plan file.
7. Do NOT invoke the method reviewer automatically. the plan file names reviewers, not this wrapper.

## Example plan-first invocation that would precede this

```
/koine-plan-first
Task: bootstrap a new Koine-OS instance for Team Billing
Topic slug: team-billing-bootstrap
Output target: team-context/team-billing-artefact-map.md
```

This produces `plans/2026-MM-DD-team-billing-bootstrap/plan.md` naming `/koine-bootstrap-interview` as the generator and `/method-reviewer` + `/context-architecture-reviewer` as the reviewers. The user reviews the plan, then invokes:

```
/koine-execute-plan #file:plans/2026-MM-DD-team-billing-bootstrap/plan.md
```

Which runs this prompt as the generator, then the two reviewers, and iterates until clean.

## This is a worked example

This file is one of the example wrappers shipped with the Copilot adapter to show the wrapping pattern in practice. It references the neutral prompt `bootstrap-interview.md` in `koine-os/prompts/`.

The pattern it demonstrates is what every Copilot instance's `.github/prompts/` directory will look like (alongside the `plan-first.prompt.md` and `execute-plan.prompt.md` adapter primitives): thin wrappers, each pointing at a source neutral prompt, each declaring its paired reviewer(s), each relying on the two-prompt pattern for orchestration.

Use only the authorised team sources and destinations. Do not send interview material to an external tool without the required permission.
