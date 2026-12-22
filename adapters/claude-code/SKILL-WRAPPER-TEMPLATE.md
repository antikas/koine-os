---
name: Claude Code Skill Wrapper Template
description: Canonical template for wrapping a Koine-OS neutral prompt as a Claude Code skill in .claude/skills/<name>/SKILL.md
type: template
tags:
  - type/template
  - project/koine-os
  - runtime/claude-code
aliases:
  - Skill Wrapper Template
---

# Claude Code Skill Wrapper Template

This template is dropped by the bootstrap skill (or manually by an instance owner) to wrap any Koine-OS neutral prompt as a Claude Code skill. The wrapper is deliberately thin. It does not contain prompt content; it references the neutral prompt by path so that snapshot updates flow through cleanly.

## The template

Copy the block below into `.claude/skills/<name>/SKILL.md`, replacing placeholders (the folder name `<name>` equals the wrapper's frontmatter `name`):

```markdown
---
name: <skill-name>
description: <one-line description lifted from the neutral prompt's frontmatter>
---

# <Skill Name>

Thin Claude Code wrapper around a Koine-OS neutral prompt. The authoritative content lives in the source file below, do not duplicate it here.

**Source:** `<path-to-instance-root>/koine-os/prompts/<prompt-name>.md`
**Paired reviewer(s):** `<path-to-instance-root>/koine-os/prompts/reviewers/<reviewer-name>.md`
**Specification declared by:** the source prompt's frontmatter and body
**Output path convention:** `plans/YYYY-MM-DD-<topic>/draft-v<N>.md`

## Invocation

When this skill is invoked (either by explicit `/skill-name` or by auto-invoke in plan mode):

1. Read the source neutral prompt in full
2. Resolve required inputs from the request, the approved plan and its authorised sources. Reuse supplied values. Ask only for a missing or conflicting required fact that affects the result. Leave optional gaps open and never invent evidence.
3. Check the source prompt's conditions. Keep only the dependent step on hold until its requirements are met. Add no approval step in this wrapper.
4. Apply the prompt's transformation against the inputs
5. Write output to the declared output path (not to chat)
6. Return a pointer to the output file, plus an invocation record for the plan file
7. Do NOT invoke the paired reviewer automatically. naming the reviewer is the plan file's job, not the skill's

## What this wrapper must not contain

- The prompt content (lives in the source file)
- Any runtime-specific syntax that would break if the source prompt were ported to another runtime
- Decision logic that belongs in the method or the prompt (wrappers carry no logic)
- Paired reviewer execution (the plan file orchestrates; wrappers do not)

## Versioning

This wrapper is versioned with its instance, not with the core. When the core is re-snapshotted, this wrapper file is left alone; it continues to reference `koine-os/prompts/<prompt-name>.md` which will contain the updated content after the snapshot. If the neutral prompt's name or path changes in a new core version, the wrapper must be updated manually, the adapter does not rename wrappers automatically.
```

## How the bootstrap skill uses this template

During adapter creation and instance bootstrap, the bootstrap skill reads the koine-os snapshot's `prompts/` directory to discover every neutral prompt, reads each prompt's frontmatter, and emits one `.claude/skills/<name>/SKILL.md` folder per prompt into the target instance's `.claude/skills/` directory using this template, with `<name>` equal to the wrapper's frontmatter `name`. The emission is mechanical: no human judgment required.

## What the runtime-neutrality Tier 1 reviewer checks in wrappers

- Every wrapper file is under 30 lines (content has not leaked into the wrapper)
- Every wrapper's `Source:` path resolves to an actual file in the instance's `koine-os/prompts/` snapshot
- Every generator wrapper names at least one paired reviewer in its `Paired reviewer(s):` line
- No wrapper contains runtime-specific syntax that would prevent its source prompt from being used by another adapter
