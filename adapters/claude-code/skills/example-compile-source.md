---
name: koine-compile-source
description: Read raw material from an instance's sources inbox, propose refined artefacts with provenance, register them in the nearest INDEX, archive the source on apply. Reference implementation of Discipline 9.
---

> Worked example wrapper body. Copy this file into `.claude/skills/koine-compile-source/SKILL.md` (`.claude/skills/<name>/SKILL.md`) in your instance.

# koine-compile-source

Thin Claude Code wrapper around the Koine-OS compile-source neutral prompt. The authoritative content lives in the source file below, do not duplicate it here.

**Source:** `koine-os/prompts/compile-source.md`
**Paired reviewer(s):** `koine-os/prompts/reviewers/compile-source-reviewer.md`
**Specification declared by:** the source prompt's frontmatter and body
**Output path convention:** `plans/YYYY-MM-DD-<topic>/draft-v<N>.md`
**Discipline:** Discipline 9, Sources Inbox (see `koine-os/method/knowledge-discipline.md`)

## Invocation

When this skill is invoked:

1. Read the source neutral prompt in full
2. Confirm the invocation has the required inputs: `sources_root`, `index_resolution`, `archive_root`, `destination_taxonomy`, `provenance_format`. Optional inputs (`input_formats_accepted`, `commit_policy`, `delta_notation_required`, `previous_compile_log`) take their defaults if not named.
3. Resolve required inputs from the request, approved plan and authorised sources. Ask only about a missing or ambiguous required fact. Keep independent steps moving.
4. Apply the prompt's transformation: enumerate the inbox, read and split, determine destinations, draft proposals, present together, check explicit approval for each proposal, apply only the approved proposals (write artefact, register in INDEX, archive source, commit)
5. Write the proposal block (and any plan-folder draft) to the path named in the active plan file
6. Return a pointer to the output file and an invocation record for the plan file
7. Do NOT invoke the compile-source-reviewer automatically. naming the reviewer is the plan file's job, not this skill's

## Example invocation (plan mode)

```
[plan mode activated]
Task: monthly source-inbox compile for the data-platform-team instance
Generator: koine-compile-source
Inputs:
  - sources_root: ./sources/
  - index_resolution: nearest
  - archive_root: ./archive/sources/
  - destination_taxonomy:
      learnings/: transferable lessons
      registers/decisions/: decisions captured in working groups
      registers/architecture-reviews/: architecture review meeting notes
  - provenance_format: "Source: [{relative_path}]({relative_path}) (captured {YYYY-MM-DD})"

Reviewers to invoke after generator: compile-source-reviewer, knowledge-discipline-reviewer
Output: plans/2026-05-14-monthly-source-compile/draft-v1.md
Iteration cap: 3
```

## This is a worked example

This file is one of the example wrappers shipped with the Claude Code adapter. It references the neutral prompt `compile-source.md` in `koine-os/prompts/` and demonstrates the pattern every instance's `.claude/skills/` directory uses: a thin wrapper per neutral prompt, each pointing at its source, each declaring its paired reviewer(s), each naming the Koine Loop output path convention.
