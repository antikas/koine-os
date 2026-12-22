---
agent: agent
description: Prepare a Koine document loop plan and hand it to the executor when authorised.
---

# /koine-plan-first

Use this planning stage for a document loop. A plan-only request ends at the plan. Reuse the approved plan when one covers this task. The number of steps alone does not require a document loop.

## What you are doing

You are producing a plan file at `plans/YYYY-MM-DD-<topic>/plan.md` for a task the user has just described. The plan follows the Koine Loop convention (see `koine-os/method/the-koine-loop.md`) and is structured so that `/koine-execute-plan` can consume it mechanically.

## Required inputs

Before producing a plan, confirm you have:

1. **A task description:** what the user is trying to produce
2. **A topic slug:** a short kebab-case name for the plans folder (e.g., `billing-v2-launch`, `incident-2026-05-14-postmortem`, `adr-caching-strategy`)
3. **An output target:** where the final (promoted) artefact should live once the loop is clean (e.g., `launches/2026-05-14-billing-v2.md`, `adr/2026-05-adr-caching-strategy.md`)

Read the request and authorised context first. Derive a descriptive, unused folder name from the task if needed. Use a target fixed by the request or repository convention. Ask only about unresolved choices that affect the work. Never overwrite an existing plan.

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

Name the generator from the approved pack or installed prompts. Resolve and repair a missing wrapper within scope. If no suitable generator exists, identify the gap and hold that output. Never invent a generator name.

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

Name every applicable Tier 1 and Tier 2 reviewer. Resolve the generator’s paired reviewer from the pack. If none exists, identify the missing review before running that generator.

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

Record the estimate separately from the approved round limit. Use the project limit or the default in the plans convention. A smaller estimate does not stop the loop.

### 8. Risks and notes

Anything the executing agent should know. Keep it brief, no narrative essays.

### 9. Execution instructions

Copy verbatim:

```
To execute this plan, invoke /koine-execute-plan with this file's path:

  /koine-execute-plan #file:plans/YYYY-MM-DD-<topic>/plan.md

Keep the approved scope fixed. Append execution evidence and update status as work proceeds. If scope changes, preserve the original plan and seek approval for the revision.
```

## After writing the plan

Return the plan path, inputs, generator, reviewers and round limit. For planning alone, stop here. Cite the decision covering this version and action, including any required team lead approval. A general goal cannot replace a required stage decision. When covered, the coordinator follows `execute-plan.prompt.md` or invokes the executor. If manual invocation is technically necessary, identify the dependency and the exact command.

## What this prompt must not do

- Write any draft or review files (that is `execute-plan`'s job)
- Invoke any generator or reviewer (that is `execute-plan`'s job)
- Invent missing facts or choose between ambiguous promotion targets
- Skip the Koine Loop review list (a plan without reviewers is not a plan)
- Claim a document loop is ready without a suitable generator

## Related files

- `koine-os/method/the-koine-loop.md`: the loop this prompt supports
- `prompts/execute-plan.prompt.md`: the second half of the pattern
- `adapters/copilot/README.md`: full adapter documentation
