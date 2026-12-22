---
name: Copilot Prompt Wrapper Template
description: Canonical template for wrapping a Koine-OS neutral prompt as a Copilot prompt file in .github/prompts/<name>.prompt.md
type: template
tags:
  - type/template
  - project/koine-os
  - runtime/copilot
aliases:
  - Prompt Wrapper Template
---

# Copilot Prompt Wrapper Template

This template is dropped by the bootstrap skill (or manually by an instance owner) to wrap any Koine-OS neutral prompt as a Copilot prompt file. The wrapper is thin. It does not contain prompt content; it references the neutral prompt so that snapshot updates flow through cleanly.

## The template

Copy the block below into `.github/prompts/<name>.prompt.md`, replacing placeholders:

```markdown
---
agent: agent
description: <one-line description lifted from the neutral prompt's frontmatter>
---

# <Prompt Name>

Thin Copilot wrapper around a Koine-OS neutral prompt. The authoritative content lives in the source file below, do not duplicate it here.

**Source:** `koine-os/prompts/<prompt-name>.md`
**Paired reviewer(s):** `koine-os/prompts/reviewers/<reviewer-name>.md`
**Specification declared by:** the source prompt's frontmatter and body
**Output path convention:** `plans/${YYYY-MM-DD-topic}/draft-v${N}.md`

## Invocation

When this prompt is invoked via `/<prompt-name>`:

1. Read the source neutral prompt in full. Use `#file:koine-os/prompts/<prompt-name>.md` to load it.
2. Resolve required inputs from the request, the approved plan and its authorised sources. Reuse supplied values. Ask only for a missing or conflicting required fact that affects the result. Leave optional gaps open and never invent evidence.
3. Check the source prompt's conditions. Keep only the dependent step on hold until its requirements are met. Add no approval step in this wrapper.
4. Apply the prompt's transformation against the inputs.
5. Write to the declared output path. Reuse the approved plan for this task. If the workflow requires a plan and none exists, use `/koine-plan-first` to prepare it and await approval before execution.
6. Return a pointer to the output file and an invocation record for the plan file.
7. Do NOT invoke the paired reviewer automatically. the plan file names reviewers, not the wrapper.

## What this wrapper must not contain

- The prompt content (lives in the source file, loaded via `#file:`)
- Any runtime-specific syntax that would break if the source prompt were ported to another runtime
- Decision logic that belongs in the method or the prompt (wrappers carry no logic)
- Paired reviewer execution (the plan file orchestrates; wrappers do not)

## Versioning

This wrapper is versioned with its instance, not with the core. When the core is re-snapshotted, this wrapper file is left alone; it continues to reference `koine-os/prompts/<prompt-name>.md` which will contain the updated content after the snapshot. If the neutral prompt's name or path changes in a new core version, the wrapper must be updated manually.
```

## Copilot-specific frontmatter fields

- Use `agent: agent` for execution. A reviewer using `agent: ask` returns its critique to the executor for verbatim storage.
- `description:`: one-line description, shown in the prompt picker. Lift from the neutral prompt's frontmatter.
- Inherit the configured tools unless a specific list is required. Preserve intentional restrictions. See [VS Code prompt files](https://code.visualstudio.com/docs/agent-customization/prompt-files#_tool-list-priority).
- `model:`: optional. Koine-OS does not mandate a model; the instance chooses. Claude is a common choice where parity with a Claude Code instance is required.

## How the bootstrap skill uses this template

During instance bootstrap, the bootstrap skill reads `koine-os/prompts/` to discover every neutral prompt, reads each prompt's frontmatter, and emits one wrapper per prompt into the target instance's `.github/prompts/` directory using this template. The emission is mechanical: no human judgment required.

## What the runtime-neutrality Tier 1 reviewer checks in Copilot wrappers

- Every wrapper file's body is under 30 lines (content has not leaked into the wrapper)
- Every wrapper's `Source:` path resolves to an actual file in the instance's `koine-os/prompts/` snapshot
- Every generator wrapper names at least one paired reviewer in its `Paired reviewer(s):` line
- No wrapper body contains runtime-specific syntax (like `#codebase`) that would prevent its source prompt from being used by another adapter
- Frontmatter uses only valid Copilot fields
