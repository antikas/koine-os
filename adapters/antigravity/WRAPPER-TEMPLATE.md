---
name: Antigravity Skill Wrapper Template
description: Canonical template for wrapping a Koine-OS neutral prompt as an Antigravity plugin skill in skills/<name>/SKILL.md
type: template
tags:
  - type/template
  - project/koine-os
  - runtime/antigravity
aliases:
  - Antigravity Wrapper Template
---

# Antigravity Skill Wrapper Template

Use this template to wrap any Koine-OS neutral prompt as a thin Antigravity plugin skill in `skills/<name>/SKILL.md`. The wrapper contains no prompt prose; it points at the neutral prompt in the instance's `koine-os/prompts/` snapshot so snapshot updates flow through cleanly.

## The template

Copy the block below into `skills/<name>/SKILL.md`, replacing placeholders:

```markdown
---
name: <skill-name>
description: <one-line description lifted from the neutral prompt's frontmatter>
---

# <Skill Name>

Thin Antigravity wrapper around a Koine-OS neutral prompt. The authoritative content lives in the source file below; do not duplicate it here.

**Source:** `<path-to-instance-root>/koine-os/prompts/<prompt-name>.md`
**Paired reviewer(s):** `<path-to-instance-root>/koine-os/prompts/reviewers/<reviewer-name>.md`
**Specification declared by:** the source prompt's frontmatter and body
**Output path convention:** `plans/YYYY-MM-DD-<topic>/draft-v<N>.md`

## Invocation

When this skill is invoked:

1. Read the source neutral prompt in full.
2. Resolve required inputs from the request, the approved plan, and its authorised sources. Reuse supplied values. Ask only for a missing or conflicting required fact that affects the result. Leave optional gaps open and never invent evidence.
3. Check the source prompt's conditions. Keep only the dependent step on hold until its requirements are met. Add no extra approval step in this wrapper.
4. Apply the prompt's transformation against the inputs.
5. Write output to the declared output path (not to chat).
6. Return a pointer to the output file plus an invocation record for the plan file.
7. Do not invoke the paired reviewer automatically; naming and scheduling reviewers is the plan file's job.

## What this wrapper must not contain

- The prompt content (lives in the source file)
- Any runtime-specific syntax that would break if the source prompt were used by another adapter
- Decision logic that belongs in the method or the prompt
- Paired reviewer execution (the plan file orchestrates; wrappers do not)

## Versioning

This wrapper is versioned with its instance or plugin, not with the core. When the core is re-snapshotted, this wrapper stays in place and continues to reference `koine-os/prompts/<prompt-name>.md`. If a neutral prompt's name or path changes in a new core version, update the `Source:` path manually.
```

## How the bootstrap skill uses this template

During plugin or instance setup, read the instance's `koine-os/prompts/` directory, extract `name` and `description` from each neutral prompt's frontmatter, and emit one wrapper per adopted prompt into `skills/<name>/SKILL.md` (or link into the shared `.agents/skills/` tree).

## What the runtime-neutrality Tier 1 reviewer checks in wrappers

- Every wrapper file stays thin (under 30 lines of wrapper body, no leaked prompt content).
- Every wrapper's `Source:` path resolves to a file in the instance's `koine-os/prompts/` snapshot.
- Every generator wrapper names at least one paired reviewer in its `Paired reviewer(s):` line.
- No wrapper introduces runtime-specific syntax into the neutral prompt it wraps.
