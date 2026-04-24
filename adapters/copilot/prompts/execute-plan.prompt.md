---
mode: agent
description: Execute a Koine-OS plan file produced by /koine-plan-first, the second half of the two-prompt pattern that replaces Claude Code's plan mode on Copilot
tools: []
---

# /koine-execute-plan

This is an adapter primitive, not a wrapper. It consumes a plan file produced by `/koine-plan-first` and executes the plan's Koine Loop, one iteration at a time, halting for user review at each iteration boundary.

## Required input

A path to a plan file in `plans/YYYY-MM-DD-<topic>/plan.md`. The invocation looks like:

```
/koine-execute-plan #file:plans/YYYY-MM-DD-<topic>/plan.md
```

If no plan file path is provided, halt and ask. Do not try to execute without a plan.

## What you are doing

You are executing the Koine Loop one iteration at a time, using the plan file as your instruction set. The plan names the generator, the inputs, the reviewers, the output paths, and the expected iteration count. You do not improvise any of those values, if the plan does not say it, do not do it, halt and ask.

## Step-by-step execution

### Step 0: Load and validate the plan

1. Read the plan file in full.
2. Validate that it has all nine required sections (frontmatter, task, generator, inputs, reviewers, output paths, expected iterations, risks, execution instructions). If any are missing, halt and tell the user the plan is malformed.
3. Confirm every input listed in the plan is resolvable. If any input does not exist, halt and tell the user which one.
4. Confirm the generator and every reviewer name in the plan resolves to a prompt in `.github/prompts/`. If any do not, halt.
5. Set the current iteration to 1.

### Step 1: Invoke the generator

1. Invoke the named generator prompt (`/<generator-name>`) with the plan's inputs.
2. The generator writes to `plans/YYYY-MM-DD-<topic>/draft-v${current-iteration}.md`.
3. Verify the file was written. If not, halt and report the failure.
4. Append a line to the plan file under an "Execution log" section:
   ```
   Iteration ${current-iteration}: generator invoked at <timestamp>, output at draft-v${current-iteration}.md
   ```

### Step 2: Invoke each reviewer

For each reviewer listed in the plan, in order:

1. Invoke the reviewer prompt (`/<reviewer-name>`) with the draft file as input.
2. The reviewer writes to `plans/YYYY-MM-DD-<topic>/review-<reviewer-name>-v${current-iteration}.md`.
3. Verify the file was written. If not, halt and report.
4. Parse the reviewer's verdict (PASS or FAIL at the top of the critique file).
5. Append to the Execution log:
   ```
   Iteration ${current-iteration}: <reviewer-name> verdict: PASS/FAIL
   ```

### Step 3: Evaluate the iteration

1. If ALL reviewers returned PASS, proceed to Step 4 (promotion).
2. If ANY reviewer returned FAIL:
   - If current iteration < expected iterations from plan: increment current iteration, halt, and ask the user: *"Iteration ${N} produced ${K} reviewer failures. Review the critique files and re-invoke /koine-execute-plan with the same plan file when ready for iteration ${N+1}."*
   - If current iteration >= expected iterations: halt and tell the user the loop has not converged within the expected number of iterations. Suggest decomposing the task or revising the generator's specification. Do NOT silently continue beyond the expected iteration count.

### Step 4: Promote and finalise

When all reviewers pass:

1. Copy the final draft (`draft-v${current-iteration}.md`) to the promotion target named in the plan.
2. Append a final line to the plan file's Execution log:
   ```
   Loop converged at iteration ${current-iteration}. Final promoted to <promotion-target> at <timestamp>.
   ```
3. Update the plan file's frontmatter `status:` field from `ready-for-execution` to `complete`.
4. Report to the user:
   - The promotion target path
   - The number of iterations taken
   - A pointer to `plans/YYYY-MM-DD-<topic>/` as the full audit trail
   - Any Execution log entries the user should see
5. Halt. Do NOT start another plan.

## Halting rules

You must halt and report to the user in any of these situations:

- The plan file is missing or malformed
- Any input named in the plan is not resolvable
- Any generator or reviewer named in the plan does not resolve to an existing prompt
- A generator or reviewer invocation fails to produce its expected output file
- Any reviewer returns FAIL (at iteration boundary, for user review and potential re-invocation)
- The iteration count exceeds the plan's expected iterations
- The plan file does not include at least one reviewer

You must NOT:

- Invent a generator or reviewer name not in the plan
- Skip a reviewer because "it probably would have passed"
- Modify the plan file except to append to the Execution log and update the status
- Silently continue past the expected iteration count
- Write drafts or reviews to paths other than those named in the plan

## Related files

- `koine-os/method/the-koine-loop.md`: the loop this prompt executes
- `prompts/plan-first.prompt.md`: the first half of the pattern, which produces the plan files this prompt consumes
- `adapters/copilot/README.md`: full adapter documentation