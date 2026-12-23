---
name: Using the same instructions in different AI tools
description: Keep shared project rules in one place and test what each assistant can read and enforce.
type: guide
---

# Use the same instructions in different AI tools

A reviewer catches a deadline with no time zone. You add a check to the AI tool you use. A colleague uses another tool and the next draft has exactly the same problem.

Keep the check in a file you both own. Give each tool directions to that file and test it in a new conversation. When you change the rule, you have one copy to review.

## Put the rule where each tool can find it

Start with a project folder that both of you can read. Save this example in a file named `AGENTS.md` at the top of the folder. If you already have that file, add the rule to the relevant section.

> When reviewing a delivery commitment, flag any deadline that leaves the time zone open. Quote the deadline. Ask the person responsible for delivery to confirm the missing information.

Keep rules that apply to every project in a short shared file. Point to it from the project instructions and arrange for each tool to read it. Give a subfolder its own rules only when work there needs different instructions. The [guide to instruction inheritance](../method/instruction-inheritance.md) describes what to put where.

## Connect the tools you use

An **adapter** tells one tool how to load the shared instructions. Choose the setup for each tool you use.

| Tool | Where to start |
|---|---|
| [Claude Code](../adapters/claude-code/README.md) | Import `@AGENTS.md` in the project's `CLAUDE.md`. Keep settings specific to Claude Code there. |
| [Codex](../adapters/codex/README.md) | Codex reads `AGENTS.md`. Use the session start instructions for your shared rules. |
| [Antigravity](../adapters/antigravity/README.md) | Point the desktop plugin or command line rules at the shared files. Test both installations if you use both. |
| [GitHub Copilot](../adapters/copilot/README.md) | Refer to the project rules from `.github/copilot-instructions.md`. Use scoped instructions for specific folders. |

For a recurring job, keep the [drafting prompt](../prompts/INDEX.md) and the [review questions](../prompts/reviewers/INDEX.md) in separate files. The small files in `.agents/skills/` tell each tool how to find and run them. Each adapter guide includes a template.

## Test a handover

Open a new conversation in each tool. Give it this draft to review.

> The file will be ready by 6 pm on Friday.

A useful answer quotes “6 pm on Friday” and flags the missing time zone. It should leave the choice with the person who made the commitment. Ask which project file supplied that rule. Check the answer against the file.

Repeat with “6 pm UK time on Friday”. A reviewer applying this rule should accept the time zone. If one tool fails the exercise, check which folder it opened and whether it read the shared file. Repeat the test with a fresh assistant if your tool can delegate work.

## Check which actions each tool can prevent

A review question can help someone spot a mistake. Preventing an assistant from sending an unapproved message requires control over the service that sends it.

For work with restricted access, expose only the operations the assistant needs. Remove direct shell and file access that could bypass the restriction. Make the service check identity and permissions on every request. Try an allowed read and a forbidden change using test records. See [checking supplier payments](checking-supplier-payments.md).

Some tools can run a check when an assistant is about to end a conversation. The [optional Stop hook](../adapters/INDEX.md) for Claude Code and Codex reads the last reply. If the wording suggests the assistant has stopped early, the hook can ask it to continue once. It cannot see a running job or restart an interrupted client.

## For engineers

The **harness** is the software around the model that handles instructions and tool calls. Keep the job description independent of that software. Specify the evidence a check needs and put tool commands in the adapter. See [separating instructions from tools](../method/harness-decoupling.md).

Use the [capability schema](../contracts/delivery-capability-schema.md) to describe what an installation supports. Choose a [starting configuration](../contracts/presets/INDEX.md) and compare it with the [tool profiles](../contracts/runtime-profiles/INDEX.md). Verify the [contract version](../contracts/versioning.md) before running a job.

State any [fallback](../contracts/graceful-degradation.md) at the start. A fresh review session can stand in for a separate reviewer process. A warning cannot replace a required access restriction. If a tool cannot enforce that restriction, keep the job out of that tool.
