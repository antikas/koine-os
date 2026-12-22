---
agent: agent
description: Execute a Koine-OS plan file produced by /koine-plan-first, the second half of the two-prompt pattern that replaces Claude Code's plan mode on Copilot
---

# /koine-execute-plan

Run the approved plan through its review rounds in this invocation. Respect any human checkpoint required by the plan or the applicable workflow.

## Required input

A path to a plan file in `plans/YYYY-MM-DD-<topic>/plan.md`. The invocation looks like:

```
/koine-execute-plan #file:plans/YYYY-MM-DD-<topic>/plan.md
```

Use the supplied plan path or the unambiguous approved plan already linked to this task. Ask for the path only if it remains unclear. A file's presence alone does not establish approval.

## What you are doing

Follow the plan's generator, inputs, reviewers, output paths and iteration limit. Resolve references from authorised sources. Never invent missing values. Repair routine setup problems within scope before reporting a blocker. Keep any action that depends on missing evidence on hold.

## Step-by-step execution

### Step 0: Load and validate the plan

1. Read the plan in full. Verify approval covers this version and task under the team's workflow. Honour an existing approval. If approval is missing, stop before execution.
2. Check the nine sections for a document loop. Resolve omissions from the approved materials. Use the project workflow for other plans.
3. Resolve inputs from authorised sources. Hold only steps that still lack an input.
4. Locate the named generator and reviewers in the approved pack or installed prompts. Repair unavailable paths within scope. Never replace a missing reviewer with a passing verdict.
5. Start at 1 for a new run. On resumption, check the log against the saved drafts and verdicts for this plan version. Continue at the first unfinished step. Never overwrite earlier evidence, restart the allowance or repeat a completed promotion. Resolve conflicting records before proceeding.

### Step 1: Invoke the generator

1. Invoke the named generator prompt (`/<generator-name>`) with the plan's inputs.
2. The generator writes to `plans/YYYY-MM-DD-<topic>/draft-v${current-iteration}.md`.
3. Verify the file exists for this iteration. Recover a failed write within scope. If unresolved, record the failure and hold dependent work.
4. Append a line to the plan file under an "Execution log" section:
   ```
   Iteration ${current-iteration}: generator invoked at <timestamp>, output at draft-v${current-iteration}.md
   ```

### Step 2: Invoke each reviewer

For each reviewer listed in the plan, in order:

1. Give the named reviewer the exact draft, specification and permitted evidence. Preserve required independence. Use a separate reviewer context where required. Never count the generator’s own verdict as an independent review.
2. For a read-only reviewer, save its returned critique verbatim. The review goes to `plans/YYYY-MM-DD-<topic>/review-<reviewer-name>-v${current-iteration}.md`.
3. Verify the file exists for this iteration. Recover a failed write within scope. If unresolved, record the failure and hold dependent work.
4. Require an explicit PASS or FAIL for this draft at the top of the critique file. A missing or ambiguous verdict leaves review incomplete.
5. Append to the Execution log:
   ```
   Iteration ${current-iteration}: <reviewer-name> verdict: PASS/FAIL
   ```

### Step 3: Evaluate the iteration

1. If ALL reviewers returned PASS, proceed to Step 4 (promotion).
2. If ANY reviewer returned FAIL:
   - At the approved round limit, record the unresolved findings as incomplete using the project status convention. Do not promote it or start another round.
   - With rounds remaining, pass the findings and the current draft to the generator. Increment the iteration, return to Step 1 and rerun every named reviewer on the revision. Continue in the same invocation. Pause for a required human checkpoint or a decision outside the approved scope.

### Step 4: Promote and finalise

When all reviewers pass on the same draft, check that the target and action are authorised. Retain any separate approval for publication, release or acceptance. If still pending, record that the draft passed review and stop before promotion. On resumption verify that the approved draft is unchanged.

1. Copy the final draft (`draft-v${current-iteration}.md`) to the promotion target named in the plan.
2. Append a final line to the plan file's Execution log:
   ```
   Loop converged at iteration ${current-iteration}. Final promoted to <promotion-target> at <timestamp>.
   ```
3. Record the actual outcome using the project’s plan status convention.
4. Report to the user:
   - The promotion target path
   - The number of iterations taken
   - A pointer to `plans/YYYY-MM-DD-<topic>/` as the full audit trail
   - Any Execution log entries the user should see
5. Continue any other authorised work. Do not start an unapproved plan.

## Halting rules

First recover missing inputs or outputs from authorised sources and retry failed tools within scope. Continue independent tasks. Hold the affected step and report the unresolved dependency in these situations.

- The plan file is missing or malformed
- Any input named in the plan is not resolvable
- Any generator or reviewer named in the plan does not resolve to an existing prompt
- A generator or reviewer invocation fails to produce its expected output file
- A required human decision remains outstanding or a correction would exceed the approved scope
- The final allowed round ends without every required PASS
- The plan file does not include at least one reviewer

You must NOT:

- Invent a generator or reviewer name not in the plan
- Skip a reviewer because "it probably would have passed"
- Modify the plan file except to append to the Execution log and update the status
- Stop on a mere estimate or exceed the approved round limit. Use the project limit or the plans convention when the plan omits a limit.
- Write drafts or reviews to paths other than those named in the plan

## Related files

- `koine-os/method/the-koine-loop.md`: the loop this prompt executes
- `prompts/plan-first.prompt.md`: the first half of the pattern, which produces the plan files this prompt consumes
- `adapters/copilot/README.md`: full adapter documentation
