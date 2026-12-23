---
name: The Koine Loop, Operating Rhythm and Specifications
description: The prompt-create-review-adjust cycle as the pack's operating rhythm, built on the foundational principle that generators operate from specifications, not intent
type: method
tags:
  - type/method
  - project/koine-os
  - domain/ai-workflow
  - cross-cutting
aliases:
  - The Koine Loop
  - Koine Loop
  - Prompt Create Review Adjust
---

# The Koine Loop

## Why this document exists

A library of prompts is not a discipline. A library plus a loop is. The Koine Loop is the operating rhythm of every significant output in the pack, and it is the mechanism by which Koine-OS outputs converge on quality rather than drifting with the natural run-to-run variability of language models.

The loop is simple to state:

> **prompt → create → review → adjust → (loop until clean)**

It is less simple to enforce, and the enforcement is the entire point.

## The foundational principle: specifications, not intent

Before the loop makes sense, the principle underneath it has to be named. **Every generator in the pack operates from an explicit specification, never from unstructured intent.**

The frame comes from *Business Logic Outlives Technology*:

> *"AI agents are most reliable when they work from a specification rather than from intent. 'Build me a data pipeline' is intent. The output depends entirely on the agent's interpretation, and interpretation is where hallucination lives. 'Generate dbt models that implement this YAML config, following these translation rules, and verify against these four review criteria' is a specification. The output is constrained. Deviation is measurable."*

Intent is where hallucination lives. A generator given intent produces plausible-looking output that may or may not be what the team actually needs, and the team cannot tell the difference without reading the output carefully and comparing against a mental model they may or may not share. A generator given a specification produces output that is either measurably correct or measurably wrong against the specification, and a reviewer can audit the match without needing to share the generator's mental model.

**A specification turns what you know about the work into checks you can run.** Use the records, decisions and rules that apply to the job to say what a good result looks like. Write code to check requirements with a definite answer, such as whether every invoice has a supplier identifier. Ask a person or a model to review questions that need judgement, such as whether the explanation accounts for a discrepancy.

### What a specification contains

Every generator prompt in the Koine-OS pack must declare, explicitly:

1. **The inputs it consumes:** named files, named fields, named predicates. Not *"the team's context"*; specific artefacts loaded explicitly with paths or identifiers.
2. **The transformation it performs:** the decision logic, the rules, the templates to apply, the constraints to honour.
3. **The output shape it produces:** a specific file at a specific path, with specific frontmatter, a specific structure, a specific set of sections, specific required fields.
4. **The verification criteria its paired reviewer will apply:** the checks the output must pass before it is considered clean.

A generator that cannot declare all four is not a Koine-OS generator. It is a chatbot with a template dressed up as a skill, and it will not produce work the team can trust.

### What a specification is not

A specification is not a contract with the language model. The model is not forced to produce specification-compliant output; it just tends to. A specification is a **measurement surface**, the thing against which the reviewer can check whether the output is good. The value of the specification is not that it guarantees quality; it is that it makes quality measurable.

This is why the Koine Loop exists as a loop and not as a one-shot pipeline. The first generator output often fails the specification in one or two places. The reviewer names those failures. The generator revises. The loop converges. Without specifications, the loop could not converge, because there would be nothing to converge on.

## The loop mechanics

### Step 1: prompt

The generator prompt is invoked with its inputs. The prompt declares its specification explicitly. The invocation is captured as a plan file under `plans/YYYY-MM-DD-topic/plan.md`.

The plan file records:
- What is being produced
- Which generator is being used
- Which inputs are being fed to it
- Which reviewers will be invoked on the output
- Where the output and reviews will be written

The plan file is the audit trail. It is committed before the generator runs, not after. This is the discipline: you write the plan, then you execute the plan, not the other way round.

### Step 2: create

The generator runs. Output is written to a file, not to a chat bubble:

```
plans/YYYY-MM-DD-topic/draft-v1.md
```

A chat bubble cannot be reviewed a month later. A file can. Every significant generator output in Koine-OS lives as a committed file, regardless of runtime.

This applies to intermediate artefacts as well. If a generator produces research notes, interview summaries, or option analyses along the way, each goes to its own file under `plans/YYYY-MM-DD-topic/`. The right shape here is what Hannah Stulberg named the multi-agent temp-file pattern: child agents write to files, the parent reads pointers back rather than reading the children's full output. Parent context windows are a finite resource and should not be spent on drafts.

### Step 3: review

Each paired reviewer runs against the draft. Each reviewer writes its critique to its own file:

```
plans/YYYY-MM-DD-topic/review-<reviewer-name>.md
```

Reviewers run in parallel where the runtime supports it. Claude Code adapter uses sub-agents. Codex adapter uses collaboration agents. Antigravity adapter uses explicit separate or sequential reviewer invocations, each writing its critique to a sibling file. Copilot adapter uses agent mode with explicit per-reviewer invocations, or sequential invocation with temp-file writes between steps.

The critique file is structured:
- **Pass / fail:** the binary verdict against the specification
- **Findings:** specific issues cited by location in the draft
- **Required changes:** the minimum set of changes that would convert a fail into a pass
- **Optional improvements:** suggestions that would improve the draft but are not required for pass

The reviewer does not rewrite the draft. The reviewer produces findings. Rewriting is the generator's job in step 4.

### Step 4: adjust

The generator (or the human, supervising the generator) reads the critique files and revises the draft:

```
plans/YYYY-MM-DD-topic/draft-v2.md
```

The revision is a new file, not an overwrite. The draft-v1 survives so the reviewer can see what changed between versions. Version history in files, not just in git, is a deliberate choice: files are easier to diff visually and easier to reference from reviews.

### Step 5: loop

Steps 3 and 4 repeat until all reviewers pass. A clean draft becomes:

```
plans/YYYY-MM-DD-topic/final.md
```

Before promotion, check the [working agreement](../contracts/working-method-and-owner-gates.md) and obtain any required approval. Publication needs approval for the exact revision and target. A passing review establishes quality only.

The team then moves the authorised final out of `plans/` to its permanent home, wherever the output belongs in the instance's directory structure. The `plans/` folder retains the full history as an audit trail, never deleted, never archived.

## The non-negotiable conventions

Three rules apply to every Koine-OS generator without exception:

### Convention 1: every generator ships with at least one reviewer

No generator-only skills. If you can produce something, you must be able to critique it. A generator without a reviewer is a chatbot, not a Koine-OS skill, and will be flagged by the knowledge discipline reviewer during instance audit.

The paired reviewer is defined alongside the generator, in the same commit, with the same specification reference. The pair is the unit of delivery.

### Convention 2: all loop iterations are committed as durable artefacts

The `plans/YYYY-MM-DD-topic/` folder is committed to the instance's repo. Never gitignored, never cleaned up, never flattened. The audit trail is load-bearing: it is how future readers (human and agent) understand why the final version looks the way it does, and it is the primary input to Stage 5 (factory feedback loop) when generic patterns are being lifted back to the core.

### Convention 3: the loop is convergent, not endless

If the loop reaches its limit, identify the cause. Clarify an ambiguous specification, resolve an inconsistent review or correct the generator. The plans convention supplies the default when no project limit applies.

The method reviewer checks the approved round limit. At that limit, record unresolved findings and withhold promotion. Continue independent authorised work.

## Anti-patterns

- **Using the loop to polish rather than to verify:** The loop is not there to make the output prettier each time. It is there to close gaps against the specification. If iteration 3's changes are all stylistic, the loop has already converged and should have stopped at iteration 2.
- **Running reviewers that cannot fail:** A reviewer that never says "no" is not a reviewer; it is decoration. Every reviewer must have a real failure condition and real criteria.
- **Letting the generator self-review:** The generator and the reviewer are different prompts for a reason. Even if the same model runs both, the prompts are distinct. A generator asked to review its own output produces confirmation bias.
- **Treating the plan file as optional:** The plan is what makes the loop auditable. Skipping the plan to save time is how you lose the ability to understand your own decisions three months later.
- **Using intent-flavoured prompts in Koine-OS generators:** *"Write a good PRD for feature X"* is intent. *"Generate a PRD using template T, with context loaded from files F1 and F2, passing the PRD reviewer's six checks"* is a specification. The former does not belong in the pack.

## Worked example (tiny)

A PM Starter user wants to produce a feature launch doc.

**Plan** (`plans/2026-05-14-feature-launch-billing-v2/plan.md`):
- Artefact: feature launch doc for Billing v2
- Generator: `feature-launch-doc`
- Inputs: `customers/billing-pilot-cohort.md`, `metrics/billing-v2.md`, `templates/feature-launch.md`
- Reviewer: `feature-launch-reviewer`
- Output path: `launches/2026-05-14-billing-v2.md`

**Step 2**, generator runs, writes `plans/2026-05-14-feature-launch-billing-v2/draft-v1.md`

**Step 3**, reviewer runs, writes `plans/2026-05-14-feature-launch-billing-v2/review-feature-launch.md`. Findings:
- FAIL: success metric is vaguely specified
- FAIL: rollout plan does not reference the pilot cohort
- PASS: risks section is complete
- PASS: comms plan is present

**Step 4**, generator revises, writes `plans/2026-05-14-feature-launch-billing-v2/draft-v2.md`

**Step 3 (again)**, reviewer runs, writes `review-feature-launch-v2.md`. All checks PASS.

**Step 5**, `draft-v2.md` is copied to `launches/2026-05-14-billing-v2.md` and committed. The `plans/` folder retains the full history.

Total: one generator invocation, two reviewer invocations, one revision. The loop converged in two iterations because the specification was clear and the reviewer's findings were specific.

## How the loop interacts with the adapters

The loop shape is identical across runtimes, but the mechanics differ:

**Claude Code adapter:**
- Plan mode is used for step 1. The plan file is a side effect of plan mode, written explicitly.
- Skills auto-invoke reviewers where possible; explicit naming in the plan file covers the ~30% case where auto-invoke fails.
- Sub-agents fan out reviewers in parallel, writing to sibling files.

**Codex adapter:**
- A session-start hook emits the universal core rules and Codex reads the project root `AGENTS.md` directly.
- The plan file is written to `plans/.../plan.md`, naming the generator, inputs, and reviewers explicitly.
- Collaboration agents run reviewers in parallel and write critiques to sibling files; per-turn and pre-close checks run through explicit verification gates.

**Antigravity adapter:**
- Desktop app plugins (`rules/AGENTS.md` and a session hook) or CLI rules load the core rules and nearest project `AGENTS.md`, with MCP connections scoped via an explicit per-connection tool allowlist.
- The plan file is written to `plans/.../plan.md`, naming the generator, inputs, and reviewers explicitly.
- Explicit separate or sequential reviewer invocations each write their critiques to sibling files.

**Copilot adapter:**
- The plan file is produced by explicit invocation of `plan-first.prompt.md`, which writes to `plans/.../plan.md`.
- Each reviewer is invoked by explicit `/prompt-name` calls in chat, or via agent mode in sequence.
- Sub-agent-style parallelism requires agent mode; otherwise reviewers run sequentially with temp files between steps.

All four runtimes produce the same durable artefacts in `plans/`. The runtime-neutrality reviewer checks that no plan file or generator contains runtime-specific syntax.

## What the Tier 1 method reviewer checks

- Is there a `plans/` folder? Is it populated?
- Are plan files produced before generator invocations, or reconstructed after?
- Does every generator invocation have a paired reviewer invocation visible in the plan file?
- Are draft versions durable (saved as files) rather than ephemeral (chat bubbles)?
- Do loops stop within their approved round limit and preserve unresolved findings?
- Are reviewers producing real findings with real failure conditions, or rubber-stamping?
- Are any generators in use without a paired reviewer?

## Related files

- [00-overview.md](00-overview.md): the method at a glance
- [knowledge-discipline.md](knowledge-discipline.md): the disciplines the loop enforces
- [intent-readiness-separation.md](intent-readiness-separation.md): the third cross-cutting principle
- `templates/plans-folder-convention.md`. the folder layout convention
- `prompts/reviewers/method-reviewer.md`. the Tier 1 reviewer that audits the loop
- `adapters/claude-code/README.md`, `adapters/codex/README.md`, `adapters/antigravity/README.md`, and `adapters/copilot/README.md`. runtime-specific mechanics
