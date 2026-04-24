---
mode: agent
description: Produce a Koine-OS plan file before executing any multi-step task, the first half of the two-prompt pattern that replaces Claude Code's plan mode on Copilot
tools: []
---

# /koine-plan-first

This is an adapter primitive, not a wrapper. It exists because Copilot does not have a native plan mode, and the Koine Loop requires a plan file before execution. Invoke this prompt before any multi-step Koine-OS task. It produces a plan file, commits no other work, and halts so the user can review before invoking `/koine-execute-plan`.

## What you are doing

You are producing a plan file at `plans/YYYY-MM-DD-<topic>/plan.md` for a task the user has just described. The plan follows the Koine Loop convention (see `koine-os/method/the-koine-loop.md`) and is structured so that `/koine-execute-plan` can consume it mechanically.

## Required inputs from the user

Before producing a plan, confirm you have:

1. **A task description:** what the user is trying to produce
2. **A topic slug:** a short kebab-case name for the plans folder (e.g., `billing-v2-launch`, `incident-2026-05-14-postmortem`, `adr-caching-strategy`)
3. **An output target:** where the final (promoted) artefact should live once the loop is clean (e.g., `launches/2026-05-14-billing-v2.md`, `adr/2026-05-adr-caching-strategy.md`)

If any of these are missing, halt and ask. Do not guess the topic slug or output target.

## Plan file contents

Write to `plans/YYYY-MM-DD-<topic>/plan.md`. The file MUST contain, in order:

### 1. Frontmatter

```yaml
---
name: <topic>, Koine Loop plan
description: <one-line task description>
type: plan
created: YYYY-MM-DD
status: ready-for-execution
---
```

### 2. Task

One paragraph restating what is being produced and why.

### 3. Generator

Name the Koine-OS generator prompt to be invoked. This MUST be a prompt that already exists as a wrapper in `.github/prompts/`. If no suitable generator exists, halt and tell the user. Do NOT invent a generator name.

```
Generator: /<prompt-name>
Source: koine-os/prompts/<prompt-name>.md
```

### 4. Inputs

Every input the generator needs, named explicitly. Use `#file:` references for file inputs. Every input must be resolvable when the plan executes, do not list inputs that do not exist yet.

```
Inputs:
  - #file:koine-os/templates/<template>.md
  - #file:path/to/specific/context.md
  - <parameter name>: <parameter value>

```

### 5. Reviewers

Name every Tier 1 and Tier 2 reviewer that will run against the generator's output. The Koine-OS convention is that every generator ships with at least one reviewer; if the plan has no reviewers, halt and tell the user why that is a problem.

```
Reviewers:
  - /method-reviewer
  - /<domain-reviewer-1>
  - /<domain-reviewer-2>

```

### 6. Output paths

The draft path inside `plans/`, and the final promotion target.

```
Draft path: plans/YYYY-MM-DD-<topic>/draft-v${N}.md
Review path pattern: plans/YYYY-MM-DD-<topic>/review-<reviewer-name>-v${N}.md
Final promotion target: <path from user input>
```

### 7. Expected iterations

A realistic integer estimate (1-4) for how many draft-review cycles the loop should need. If more than 4 is expected, halt and tell the user the task should be decomposed.

### 8. Risks and notes

Anything the executing agent should know. Keep it brief, no narrative essays.

### 9. Execution instructions

Copy verbatim:

```
To execute this plan, invoke /koine-execute-plan with this file's path:

  /koine-execute-plan #file:plans/YYYY-MM-DD-<topic>/plan.md

Do not modify this plan file after /koine-execute-plan has been invoked. If the plan needs changes mid-execution, halt execution and re-run /koine-plan-first.
```

## After writing the plan

After writing the plan file, halt. Do NOT proceed to execution. Report to the user:

1. The plan file path
2. A summary of the generator, inputs, reviewers, and expected iterations
3. The exact command to execute the plan (`/koine-execute-plan #file:<path>`)
4. A prompt to the user: *"Review the plan. Edit if needed. Then invoke /koine-execute-plan when ready."*

## What this prompt must not do

- Write any draft or review files (that is `execute-plan`'s job)
- Invoke any generator or reviewer (that is `execute-plan`'s job)
- Assume inputs or targets you were not given (halt and ask instead)
- Skip the Koine Loop review list (a plan without reviewers is not a plan)
- Produce a plan for a task that has no suitable generator (halt and tell the user)

## Related files

- `koine-os/method/the-koine-loop.md`: the loop this prompt supports
- `prompts/execute-plan.prompt.md`: the second half of the pattern
- `adapters/copilot/README.md`: full adapter documentation