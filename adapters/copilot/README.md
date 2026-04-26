---
name: Koine-OS Copilot Adapter
description: How Koine-OS runs on GitHub Copilot in VS Code: runtime mechanics, wrapping pattern, snapshot process, honest documentation of workarounds, and the delivery format for sharing the pack with new teams
type: adapter
tags:
  - type/adapter
  - project/koine-os
  - runtime/copilot
aliases:
  - Copilot Adapter
  - Koine-OS on Copilot
  - Koine-OS on GitHub Copilot
---

# Koine-OS Copilot Adapter

## Purpose

This adapter wires Koine-OS's runtime-neutral prompts into GitHub Copilot's conventions (within VS Code) so that an instance running on Copilot can invoke the pack's generators and reviewers with minimum friction. It is the adapter for any instance where Copilot with Claude model selection is the sanctioned runtime, and for any PM team adopting the Koine-OS PM Starter.

The adapter is deliberately thin for the same reasons as the Claude Code adapter: the authoritative content lives in the neutral prompts, and the adapter provides only the runtime-specific wrapping. Copilot's primitives are different from Claude Code's, but the shape of the Koine Loop is identical.

## Copilot primitives and their Koine-OS mapping

| Copilot primitive | Koine-OS use |
|---|---|
| `.github/copilot-instructions.md` | Thin root context, always loaded, carries method reference, ownership pointer, status dashboard pointer |
| `.github/instructions/*.instructions.md` with `applyTo:` globs | Nested progressive context scoped by file pattern |
| `.github/prompts/*.prompt.md` | Wrappers around neutral prompts, invoked as `/prompt-name` in chat or agent mode |
| Slash commands (`/prompt-name`) | Named explicit invocation of prompts |
| Agent mode (with Claude model selection) | Multi-step execution; substitute for Claude Code's plan mode + sub-agents |
| Chat variables (`#file:`, `#sym:`, `#codebase`) | Input loading for prompt invocations |
| Tools and MCP | Available to any prompt that declares them in frontmatter |

## Runtime mechanics: honest documentation

Copilot gives you less native support for the Koine Loop than Claude Code does. That is not a criticism; it is a design difference. The Copilot adapter documents the gaps honestly so users know what to expect and where the workarounds are.

### What Copilot gives you natively

- **`applyTo:` globs for conditional context loading.** More precise than Claude Code's nested `CLAUDE.md` in one important way: context can be scoped by file pattern, not just by directory. A Copilot instance can load PR review context only when touching `**/*.prr.md` files, for example. This is a genuine ergonomic win over Claude Code.
- **Prompt files with frontmatter.** Declared mode (agent or ask), declared description, declared tools. These give wrappers a clean place to live and be discovered via `/prompt-name`.
- **Agent mode with Claude model selection.** Multi-step execution is available, and when the selected model is Claude, the quality of generation and review stays at parity with a Claude Code instance.
- **Tools and MCP**, first-class, same as Claude Code. Any prompt that declares tools in its frontmatter has them available at invocation time.
- **Committed plan files.** Nothing stops a Copilot user from writing plan files to `plans/YYYY-MM-DD-<topic>/` and the pack convention is that they must. Copilot will not enforce this; the team discipline does.

### What Copilot does not give you (and how the adapter works around it)

- **No plan mode equivalent.** Claude Code's plan mode is a first-class runtime feature. Copilot has agent mode, which is closer to Claude Code's execution than to its planning. The adapter provides a two-prompt pattern to replicate plan mode (both prompts ship in this folder, at [prompts/plan-first.prompt.md](prompts/plan-first.prompt.md) and [prompts/execute-plan.prompt.md](prompts/execute-plan.prompt.md), and are copied into a Copilot instance during snapshot):
  1. `/koine-plan-first` produces a plan file in `plans/YYYY-MM-DD-<topic>/plan.md`. Halts.
  2. User reviews and edits the plan file.
  3. `/koine-execute-plan plans/YYYY-MM-DD-<topic>/plan.md` reads the plan and executes it.

  This costs two explicit prompt invocations per Koine Loop cycle. The overhead is small; the benefit is that plan mode discipline is preserved across runtimes.

- **No auto-invoke of prompts by natural language.** Copilot requires explicit `/prompt-name` invocation. This is actually a small blessing: it eliminates the 30 percent auto-invoke failure mode. The cost is that plan files must name every prompt explicitly, which was already a Koine-OS convention anyway.

- **No sub-agent primitive.** Copilot's agent mode runs one agent at a time, not a parent fanning out to children. The adapter works around this by running reviewers sequentially through agent mode with temp-file writes between steps. On teams with higher throughput needs, the adapter can also instruct agent mode to run reviewers as discrete sub-tasks within a single agent invocation. Slower than parallel but still correct.

- **No mechanical enforcement that drafts go to files rather than chat.** The discipline is team-enforced. Plan files name the output path; reviewers read the output path; if someone writes a draft to chat instead, the reviewer cannot run, and the failure is immediate and visible.

## How the Koine Loop runs on Copilot

The loop shape is identical across runtimes; the mechanics differ. On Copilot:

1. **Step 1, prompt.** Invoke `/koine-plan-first` with a task description. The `plan-first.prompt.md` prompt produces a plan file at `plans/YYYY-MM-DD-<topic>/plan.md` and halts. The user reviews and optionally edits the plan.

2. **Step 2, create.** Invoke `/koine-execute-plan` pointing at the plan file. Agent mode reads the plan, invokes the named generator prompt, and writes the output to `plans/YYYY-MM-DD-<topic>/draft-v1.md`. The generator's Copilot wrapper makes the output path deterministic.

3. **Step 3, review.** The plan file lists the reviewers. Agent mode invokes them in sequence (or in parallel where agent mode supports it), reading the draft file and writing each critique to `plans/YYYY-MM-DD-<topic>/review-<reviewer-name>.md`.

4. **Step 4, adjust.** The user reviews the critique files. The user then invokes the generator again with the findings as additional context, producing `draft-v2.md`. This is slightly more manual than Claude Code because Copilot does not have a persistent planning agent holding the loop state across invocations.

5. **Step 5, loop.** Steps 3 and 4 repeat. When all reviewers pass, the final file is promoted out of `plans/` to its permanent home. The `plans/` folder retains the full history.

The net cost of the Copilot workarounds over Claude Code is roughly two additional explicit prompt invocations per loop cycle, plus slightly more manual orchestration between iterations. For teams that have never used Claude Code, this is not friction. It is just how the pack works.

## How to wrap a neutral prompt as a Copilot prompt file

Every Koine-OS generator and reviewer that needs to be invokable from Copilot gets a wrapper in `.github/prompts/<name>.prompt.md`. The wrapper is thin: it references the neutral prompt rather than containing it.

See [PROMPT-WRAPPER-TEMPLATE.md](PROMPT-WRAPPER-TEMPLATE.md) for the canonical template and [prompts/example-bootstrap-interview.prompt.md](prompts/example-bootstrap-interview.prompt.md) for a worked example.

The rules are the same as for Claude Code wrappers, with Copilot-specific frontmatter:

1. **The wrapper is thin.** No more than 30 lines of body content below the frontmatter.
2. **The wrapper points at the neutral prompt by path** (relative to the instance root: `koine-os/prompts/<name>.md`).
3. **The wrapper declares the paired reviewer(s).**
4. **The wrapper uses Copilot frontmatter fields correctly** (`mode: agent`, `description:`, optional `tools:` list).
5. **The wrapper uses no runtime-neutral-breaking syntax in the body.** If the body contains anything Claude Code-specific, that is an error.

## Nested context via instructions files

Copilot's `.github/instructions/*.instructions.md` mechanism is the Copilot equivalent of nested `CLAUDE.md`. Each file has an `applyTo:` glob in its frontmatter; when the active file matches the glob, the instructions load.

See [INSTRUCTIONS-TEMPLATE.md](INSTRUCTIONS-TEMPLATE.md) for the template.

Typical instance layout:

```
.github/
├── copilot-instructions.md                       # always loaded, thin
├── instructions/
│   ├── customers.instructions.md                 # applyTo: customers/**
│   ├── metrics.instructions.md                   # applyTo: metrics/**
│   ├── features.instructions.md                  # applyTo: features/**
│   └── architecture.instructions.md              # applyTo: architecture/**
└── prompts/
    ├── plan-first.prompt.md
    ├── execute-plan.prompt.md
    └── <wrapped neutral prompts>
```

## How to snapshot the core into a Copilot instance

When a Koine-OS instance is bootstrapped on Copilot, the core is snapshotted the same way as for Claude Code: copied, not linked, at a version stamp. The snapshot process:

1. Decide the instance location (e.g. `D:/src/<your-instance-name>/`).
2. Copy the koine-os core (your local clone of `github.com/antikas/koine-os`, or your existing snapshot location) to the instance at `koine-os/`.
3. Record the snapshot version in the instance's root `koine-os-instance.md` file: *pulled from koine-os v0.N on YYYY-MM-DD*.
4. Copy `adapters/copilot/copilot-instructions.md` to `.github/copilot-instructions.md` and fill in the placeholders.
5. Copy `adapters/copilot/PROMPT-WRAPPER-TEMPLATE.md` and use it to generate `.github/prompts/<name>.prompt.md` for every neutral prompt the instance wants to use.
6. Copy `adapters/copilot/prompts/plan-first.prompt.md` and `execute-plan.prompt.md` directly. These are adapter primitives, not wrappers, and belong in every Copilot instance.
7. Copy `adapters/copilot/INSTRUCTIONS-TEMPLATE.md` and use it to generate `.github/instructions/*.instructions.md` for each team area (customers, metrics, features, etc.).
8. Commit the snapshot as the first commit in the instance's repo with delta notation: `ADDED: koine-os v0.N snapshot, first Copilot instance commit`.

## Delivery format: sharing the pack with another team

One of the Koine-OS design goals is that the PM Starter (and any derivative instance) can be packaged and delivered by email to another team, who can drop it into a new repo and start using it. The delivery format for Copilot:

```
koine-os-delivery/
├── koine-os/                         # the neutral core (method, prompts, templates)
├── .github/
│   ├── copilot-instructions.md       # populated template
│   ├── instructions/                 # populated template files
│   └── prompts/                      # populated prompt wrappers + plan-first + execute-plan
├── README.md                         # adoption instructions for the receiving team
└── koine-os-instance.md              # blank, to be populated on adoption
```

The adoption instructions walk the receiving team through: (1) unpack into a new repo root, (2) fill in `koine-os-instance.md` and the root `copilot-instructions.md`, (3) populate the team's context in `instructions/` files, (4) run the first Koine Loop cycle using the bootstrap interview, (5) declare the instance live once the first forcing-function cycle has completed.

This delivery format is how the PM Starter reaches other PM teams, and how any future knowledge-work team can adopt the pack without the author's direct involvement.

## Anti-patterns specific to Copilot

- **Forgetting the two-prompt pattern.** A team that skips `plan-first` and jumps straight to generator invocation loses the plan file, loses the audit trail, and loses the method reviewer's check that the plan was reviewed before execution. This is the single most common failure mode on this adapter.
- **Putting prompt content into the wrapper.** Same rule as Claude Code. The wrapper references; it does not duplicate.
- **Using `#codebase` to load the whole instance into every prompt.** Copilot's codebase-wide variables are tempting but they defeat the progressive loading principle. Use `applyTo:` globs and explicit `#file:` references instead.
- **Writing drafts to chat instead of to files.** Discipline, not mechanics. A draft in chat cannot be reviewed by a reviewer prompt that expects a file path.
- **Running reviewers in the same context as the generator.** Agent mode can fold them together, but the Tier 1 method reviewer will flag this as a smell because the reviewer is supposed to be independent of the generator's state.

## Related files

- [PROMPT-WRAPPER-TEMPLATE.md](PROMPT-WRAPPER-TEMPLATE.md), the canonical wrapper template
- [copilot-instructions.md](copilot-instructions.md), the template root context for Copilot instances
- [INSTRUCTIONS-TEMPLATE.md](INSTRUCTIONS-TEMPLATE.md), the template for nested instructions with `applyTo:` globs
- [prompts/plan-first.prompt.md](prompts/plan-first.prompt.md), the first half of the two-prompt pattern
- [prompts/execute-plan.prompt.md](prompts/execute-plan.prompt.md), the second half of the two-prompt pattern
- [prompts/example-bootstrap-interview.prompt.md](prompts/example-bootstrap-interview.prompt.md), worked example of a wrapped neutral prompt
- [../../method/the-koine-loop.md](../../method/the-koine-loop.md), the loop this adapter runs
- [../claude-code/README.md](../claude-code/README.md), the Claude Code adapter, for comparison
