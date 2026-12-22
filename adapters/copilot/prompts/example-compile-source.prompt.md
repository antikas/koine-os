---
agent: agent
description: Read raw material from an instance's sources inbox, propose refined artefacts with provenance, register them in the nearest INDEX, archive the source on apply. Reference implementation of Discipline 9.
---

# /koine-compile-source

Thin Copilot wrapper around the Koine-OS compile-source neutral prompt. The authoritative content lives in the source file below, do not duplicate it here.

**Source:** `koine-os/prompts/compile-source.md`
**Paired reviewer(s):** `koine-os/prompts/reviewers/compile-source-reviewer.md`
**Specification declared by:** the source prompt's frontmatter and body
**Output path convention:** `plans/YYYY-MM-DD-<topic>/draft-v${N}.md`
**Discipline:** Discipline 9, Sources Inbox (see `koine-os/method/knowledge-discipline.md`)

## Invocation

When this prompt is invoked via `/koine-compile-source`:

1. Read the source neutral prompt in full. Use `#file:koine-os/prompts/compile-source.md` to load it.
2. Confirm the invocation has the required inputs: `sources_root`, `index_resolution`, `archive_root`, `destination_taxonomy`, `provenance_format`. Optional inputs take their defaults if not named.
3. Resolve required inputs from the request, approved plan and authorised sources. Ask only about a missing or ambiguous required fact. Keep independent steps moving.
4. Apply the prompt's transformation: enumerate the inbox, read and split, determine destinations, draft proposals, present together, check explicit approval for each proposal, apply only the approved proposals.
5. Write the proposal block (and any plan-folder draft) to the path named in the active plan file. Reuse an approved plan. If a required plan is missing, prepare it and obtain the required approval before execution.
6. Return a pointer to the output file and an invocation record for the plan file.
7. Do NOT invoke the compile-source-reviewer automatically. the plan file names reviewers, not this wrapper.

## Example plan-first invocation that would precede this

```
/koine-plan-first
Task: monthly source-inbox compile for the data-platform-team instance
Topic slug: monthly-source-compile
Output target: per-proposal destinations in destination_taxonomy below
Inputs:
  - sources_root: sources/
  - index_resolution: nearest
  - archive_root: archive/sources/
  - destination_taxonomy:
      learnings/: transferable lessons
      registers/decisions/: decisions captured in working groups
      registers/architecture-reviews/: architecture review meeting notes
  - provenance_format: "Source: [{relative_path}]({relative_path}) (captured {YYYY-MM-DD})"
```

This produces `plans/2026-MM-DD-monthly-source-compile/plan.md` naming `/koine-compile-source` as the generator and `/compile-source-reviewer` + `/knowledge-discipline-reviewer` as the reviewers. The user reviews the plan, then invokes:

```
/koine-execute-plan #file:plans/2026-MM-DD-monthly-source-compile/plan.md
```

Which runs this prompt as the generator, then the two reviewers, and iterates until clean.

## This is a worked example

This file is one of the example wrappers shipped with the Copilot adapter to show the wrapping pattern in practice. It references the neutral prompt `compile-source.md` in `koine-os/prompts/`.

The pattern it demonstrates is what every Copilot instance's `.github/prompts/` directory will look like (alongside the `plan-first.prompt.md` and `execute-plan.prompt.md` adapter primitives): thin wrappers, each pointing at a source neutral prompt, each declaring its paired reviewer(s), each relying on the two-prompt pattern for orchestration.
