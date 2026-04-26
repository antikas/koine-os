---
name: Koine-OS Claude Code Adapter
description: How Koine-OS runs on Claude Code, runtime mechanics, wrapping pattern, snapshot process, and honest documentation of what Claude Code gives you natively and what you get automatically
type: adapter
tags:
  - type/adapter
  - project/koine-os
  - runtime/claude-code
aliases:
  - Claude Code Adapter
  - Koine-OS on Claude Code
---

# Koine-OS Claude Code Adapter

## Purpose

This adapter wires Koine-OS's runtime-neutral prompts into Claude Code's conventions so that an instance running on Claude Code can invoke the pack's generators and reviewers with minimum friction.

The adapter is thin by design. The authoritative content of every generator and reviewer lives in the koine-os snapshot's `prompts/` directory as neutral-form markdown. This adapter provides only the Claude Code-specific wrapping needed for skills to be discovered, invoked, and wired into plan mode.

## What an instance carries

Every Koine-OS instance starts with a `koine-os-instance.md` file at the instance root. This file declares the instance: which version of the koine-os core was snapshotted, when adoption began, who leads the instance, and which optional core principles the instance has adopted. Tier 1 reviewers read this file before applying their checks (a reviewer for an optional principle the instance has not adopted reports `SKIPPED`).

The worked example in this repo has its instance declaration at [worked-example/perivale-asset-management/koine-os-instance.md](../../worked-example/perivale-asset-management/koine-os-instance.md). When you create your own instance, this is the first file you write. It lives next to the snapshotted core, your `CLAUDE.md` root context, and your `plans/` folder.

## Claude Code primitives and their Koine-OS mapping

| Claude Code primitive | Koine-OS use |
|---|---|
| `CLAUDE.md` at instance root | Thin root context, method reference, ownership registry pointer, status dashboard pointer |
| Nested `CLAUDE.md` files in subfolders | Progressive context loading for each team area |
| Skills in `.claude/skills/<name>.md` | Wrappers around neutral prompts, invoked as `/skill-name` |
| Slash commands | Named invocation of skills by the team |
| Plan mode (Shift+Tab × 2) | Required for every significant Koine-OS output; produces the plan file |
| Sub-agents | Parallel fan-out of reviewers or research steps, each writing to temp files |
| Tools and MCP | Available for any skill that needs them; specifications declare tool dependencies explicitly |

## Runtime mechanics: honest documentation

Every adapter README in the pack declares honestly what the runtime gives you natively and what you have to work around. Claude Code gives you more native support than Copilot, which makes the Claude Code adapter thinner. Here is the truth:

### What Claude Code gives you natively

- **Plan mode as a native primitive:** Activate with Shift+Tab twice before invoking any multi-step work. Claude produces a plan, you review, you authorise execution. This is first-class support for the first step of the Koine Loop.
- **Skills auto-invoke by name:** Approximately 70 percent reliability. When it works, the team can type *"review this against the method reviewer"* and the right skill runs. When it does not work, the remedy is explicit invocation in the plan file.
- **Sub-agents for parallelism:** A parent skill can fan out to sub-agents that each run a reviewer and write to a sibling file. Parent context is preserved. This is how the Koine Loop runs multiple reviewers in parallel without blowing the context window.
- **Nested `CLAUDE.md` progressive loading:** Context loads as queries touch specific folders. The root stays thin; detail loads on demand. This matches the Koine-OS context architecture principle directly.
- **Tools and MCP:** first-class. Any skill that needs tool use declares it in the specification and the adapter wiring makes the tools available at invocation time.

### What Claude Code does not give you (and how the adapter handles it)

- **Skills auto-invoke is not 100 percent:** The Koine-OS convention is: in any plan file, reviewers and generators are named explicitly. Do not rely on auto-invoke. The 30 percent miss rate is small but catastrophic when it happens mid-loop. Naming is cheap.
- **Skills cannot enforce specifications at the runtime level:** The adapter relies on the neutral prompt's specification being explicit. If a generator is invoked without its paired reviewer also being named, nothing in Claude Code will catch it. The remedy is the plan file: the plan names the generator and every reviewer, and the method reviewer audits plan files for this during self-review.
- **No mechanical enforcement of the Koine Loop convergence limit:** The method says loops should converge in three or four iterations. Claude Code will happily loop forever. The discipline is human-enforced via the Tier 1 method reviewer.

## How the Koine Loop runs on Claude Code

The loop shape is identical across runtimes; the mechanics differ. On Claude Code:

1. **Step 1. prompt:** Activate plan mode. Instruct Claude: *"produce a plan for <task>, following the Koine Loop convention. Name the generator and the reviewers explicitly. Write the plan to `plans/YYYY-MM-DD-<topic>/plan.md`."* Claude produces the plan; you review and authorise.
2. **Step 2. create:** Claude invokes the named generator skill. Output is written to `plans/YYYY-MM-DD-<topic>/draft-v1.md`, not to the chat. The generator skill's wrapping (see below) ensures the output path is deterministic.
3. **Step 3. review:** The plan file lists the reviewers. Claude invokes them in parallel via sub-agents. Each sub-agent reads the draft file, writes its critique to `plans/YYYY-MM-DD-<topic>/review-<reviewer-name>.md`, and exits. The parent agent synthesises nothing. it just waits for the sibling files to exist.
4. **Step 4. adjust:** Claude reads the critique files, revises the draft, writes `draft-v2.md`. The revision is a new file, not an overwrite.
5. **Step 5. loop:** Steps 3 and 4 repeat. When all reviewers pass, the final file is promoted out of `plans/` to its permanent home. The `plans/` folder retains the full history.

## How to wrap a neutral prompt as a Claude Code skill

Every Koine-OS generator and reviewer that needs to be invokable from Claude Code gets a wrapper in `.claude/skills/<name>.md`. The wrapper is thin, it does not contain the prompt content, it references it.

See `SKILL-WRAPPER-TEMPLATE.md` for the canonical template and `skills/example-bootstrap-interview.md` for a worked example.

The rules:

1. **The wrapper is thin:** A skill file is no more than 30 lines. Longer means content has leaked from the neutral prompt into the wrapper, which is a runtime neutrality violation.
2. **The wrapper points at the neutral prompt by path:** The neutral prompt is loaded at invocation time. Never copy its content into the wrapper. that breaks the snapshot update flow.3. **The wrapper declares the paired reviewer:** Every generator wrapper names its reviewer(s) explicitly. A generator wrapper without a reviewer reference is a smell flagged by the runtime-neutrality reviewer.
4. **The wrapper declares outputs and inputs:** Paths are deterministic, following the `plans/YYYY-MM-DD-<topic>/` convention.
5. **The wrapper uses no Claude Code-specific syntax that would prevent runtime neutrality of the neutral prompt:** The wrapper is allowed to use Claude Code primitives (that's its job); the prompt it wraps is not.

## How to snapshot the core into a Claude Code instance

When a Koine-OS instance is bootstrapped on Claude Code, the core is snapshotted, copied, not linked, at a version stamp. The snapshot process:

1. Decide the instance location (e.g. `D:/src/<your-instance-name>/`).
2. Copy the koine-os core (your local clone of `github.com/antikas/koine-os`, or your existing snapshot location) to the instance at `koine-os/` (instance-root/koine-os/).
3. Record the snapshot version in the instance's root `koine-os-instance.md` file: *pulled from koine-os v0.N on YYYY-MM-DD*.
4. Copy `adapters/claude-code/SKILL-WRAPPER-TEMPLATE.md` and use it to generate `.claude/skills/<name>.md` for every neutral prompt the instance wants to use.
5. Create the instance root `CLAUDE.md` referencing `koine-os/method/` and the team's own context files.
6. Commit the snapshot as the first commit in the instance's repo with delta notation: `ADDED: koine-os v0.N snapshot, first instance commit`.

Subsequent snapshot updates follow the same pattern. A new snapshot is a new copy with a new version stamp; the instance commits the update and chooses when to adopt new prompts or reviewers.

## Directory layout a Claude Code instance ends up with

```
<instance-root>/
├── koine-os/                          # snapshotted core (read-only convention)
│   ├── method/
│   ├── prompts/
│   ├── templates/
│   └── ... (full koine-os snapshot)
├── .claude/
│   └── skills/                        # Claude Code wrappers around neutral prompts
│       ├── bootstrap-interview.md
│       ├── method-reviewer.md
│       └── ... (one per wrapped prompt)
├── CLAUDE.md                          # thin root context
├── INDEX.md
├── instructions-equivalent/           # team-area context files (nested CLAUDE.md)
├── plans/                             # Koine Loop audit trail
├── daily/                             # instance's own activity log
├── learnings/                         # instance's own learnings
├── status/
│   └── dashboard.md
├── archive/
├── sources/
└── koine-os-instance.md               # declares this as an instance, records version
```

## Anti-patterns specific to Claude Code

- **Relying on auto-invoke in production:** The 70 percent rate is good for interactive exploration; it is not good for a reviewed Koine Loop cycle. Name skills explicitly in plan files.
- **Putting prompt content into the wrapper:** The wrapper must point at the snapshotted `koine-os/prompts/<name>.md` (relative to the instance root). Copying content breaks snapshot updates.
- **Skipping plan mode for "quick" outputs:** A draft you skipped plan mode for is not a Koine-OS output. It is a chat. Either commit to the loop or commit to the chat. do not pretend a chat was a loop.
- **Using sub-agents without temp files:** Sub-agents that return output to the parent will blow the parent's context window at roughly three agents. Always write to files; return only pointers.

## Related files

- [SKILL-WRAPPER-TEMPLATE.md](SKILL-WRAPPER-TEMPLATE.md): the canonical wrapper template
- [skills/example-bootstrap-interview.md](skills/example-bootstrap-interview.md): a worked example
- [../../method/the-koine-loop.md](../../method/the-koine-loop.md): the loop this adapter runs
- [../copilot/README.md](../copilot/README.md): the Copilot adapter, for comparison