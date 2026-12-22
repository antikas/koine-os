---
name: Plans Folder Convention
description: Template for the Koine Loop audit trail folder layout, plan file, drafts, reviews, and final promotion
type: template
tags:
  - type/template
  - project/koine-os
  - cross-cutting
aliases:
  - Plans Folder Convention
  - Koine Loop Audit Trail
---

# Plans Folder Convention

## Directory layout

Every significant Koine-OS output lives inside a single folder under `plans/`, named `YYYY-MM-DD-<topic-slug>/`. The folder holds the plan file, every draft version, every reviewer critique, and the final output before promotion.

```
plans/
├── 2026-05-14-billing-v2-launch/
│   ├── plan.md                          # the plan produced by Stage 1 of the Koine Loop
│   ├── draft-v1.md                      # first generator output
│   ├── review-method-v1.md              # method reviewer critique of draft-v1
│   ├── review-feature-launch-v1.md      # domain reviewer critique of draft-v1
│   ├── draft-v2.md                      # revised draft after first review
│   ├── review-method-v2.md              # re-review of draft-v2
│   ├── review-feature-launch-v2.md      # re-review of draft-v2
│   ├── final.md                         # clean output, matches what was promoted
│   └── execution-log.md                 # optional, runtime-specific execution trace
├── 2026-05-20-incident-postmortem/
│   └── ...
```

## File naming rules

- **`plan.md`:** exactly one per folder. Produced by `plan-first` (Copilot) or plan mode (Claude Code). Never renamed. Never moved.
- **`draft-v<N>.md`:** one per iteration of the loop. `draft-v1` is the first generator output; `draft-v2` is the revision after the first review cycle; and so on. Never overwrite; always a new version.
- **`review-<reviewer-name>-v<N>.md`:** one per reviewer per iteration. The `<N>` matches the draft version being reviewed. `review-method-v1.md` is the method reviewer's critique of `draft-v1.md`.
- **`final.md`:** created at loop convergence. Content is identical to the last clean draft. Exists so the promotion target is unambiguous.
- **`execution-log.md`:** optional. Runtime-specific trace of invocations, timestamps, and any errors encountered. Informational only; not load-bearing.

## Plan file required sections

Use the nine sections below for document loops with a generator and reviewers. For builds and method changes, state the agreed outcome, the decisions and the next work that can be verified. Routine reversible work does not require a document loop.

1. Frontmatter (`name`, `description`, `type: plan`, `created`, `status`)
2. Task. one paragraph
3. Generator. named prompt + source path
4. Inputs. named files and parameters, resolvable
5. Reviewers. named Tier 1 and Tier 2 reviewers
6. Output paths. draft path pattern + review path pattern + final promotion target
7. Record an estimate and the approved round limit separately. Apply the project limit. The default for this pack is four rounds when no limit is specified. An estimate is not a stopping point.
8. Risks and notes. brief
9. Execution instructions. Record how to run or resume the loop and the scope of execution authority.

In a document loop, recover missing details from the approved sources. The method reviewer flags any required information that remains missing.

## Lifecycle states of a plan folder

- **`ready-for-execution`** means written. Status alone grants no authority. Cite the relevant decision, who made it and the version and actions it covers in the existing record. A direct instruction can supply that evidence. Retain explicit team lead approval at stage boundaries.
- **`in-progress`** covers execution, including a reviewed draft awaiting a separate promotion decision. Record the verdict, draft version and pending action. Check the approved version before promotion.
- **`converged`** means all required reviewers passed the same draft. Keep any separate acceptance or promotion decision visible until it is settled.
- **`promoted`:** final content has been copied to its permanent home outside `plans/`. Folder is frozen; no further edits.
- **`incomplete`** records unresolved findings at the approved round limit. Do not promote the draft.
- **`abandoned`** means the owner has ended the effort. Record why.

## Retention

**Plan folders are never deleted:** They form the instance's audit trail. They are also the primary input to Stage 5 (factory feedback loop) when generic patterns are lifted into the core.

Old plan folders can be archived into `plans/archive/YYYY/` after a reasonable period (typically 1 year) to keep the active `plans/` folder navigable, but they remain in the repo.

## What this convention enforces

- **Every significant output is traceable:** Any team member or agent can open a plan folder and see the full history of how an output was produced, reviewed, and revised.
- **Loops are visibly convergent:** The version numbers show exactly how many iterations a loop took.
- **Reviewer verdicts are durable:** A reviewer's critique is a committed artefact, not a chat message.
- **Promotion is unambiguous:** `final.md` is the thing that went into production.
- **Stage 5 has raw material:** The factory feedback loop reads `plans/` to find patterns worth lifting.

## Anti-patterns

- **Overwriting `draft-v1.md` with a revision instead of creating `draft-v2.md`:** Destroys the history the reviewer needs to track progress across iterations.
- **Not creating a plan folder because "it's a quick output":** A quick output is not a Koine-OS output. Quick outputs live in chat; Koine-OS outputs live in plan folders.
- **Deleting plan folders after promotion:** The audit trail is load-bearing. Archive, do not delete.
- **Allowing `final.md` to drift from what was promoted:** `final.md` should be byte-identical to the promotion target at the moment of promotion.

## Related files

- `method/the-koine-loop.md`: the loop this convention supports
- `adapters/copilot/prompts/plan-first.prompt.md`: produces the `plan.md`
- `adapters/copilot/prompts/execute-plan.prompt.md`: reads the `plan.md` and executes the loop
- `prompts/reviewers/method-reviewer.md`: the Tier 1 reviewer that audits plan folders for compliance