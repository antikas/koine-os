---
name: Stage 3, Minimum Viable OS
description: Ship the smallest useful team OS, three to five skills, not thirty. Every instinct to add more is wrong.
type: method
tags:
  - type/method
  - project/koine-os
  - stage/3
aliases:
  - Minimum Viable OS
  - MVO
  - Stage 3
---

# Stage 3: Minimum Viable OS

## Purpose

Most team OS efforts fail by shipping too much at once. Thirty skills that nobody uses is a dead instance. Three skills that the team invokes daily is a living one. Stage 3's job is to pick those three to five skills and resist every instinct to add more.

The temptation at this stage is enormous. The artefact map and bus-factor list both look complete, and it seems obvious that twelve skills would serve the team better than three. This instinct is wrong, and it is the single most common failure mode in team OS adoption. Resist it.

## Inputs

- The ranked bus-factor gap list from Stage 2
- The artefact map from Stage 1
- The team's runtime environment (Claude Code, Codex, Antigravity, Copilot in VS Code, or a mix)
- The five Tier 1 reviewers from the core, available to audit the MVO before ship

## Activities

1. **Select three to five skills** from the top of the Stage 2 priority list. Resist the urge to add a sixth. Every additional skill dilutes adoption and bloats the working memory the AI assistant has to load.

2. **For each skill, define the generator and its paired reviewer:** A generator without a reviewer is not a Koine-OS skill. See [the-koine-loop.md](the-koine-loop.md).

3. **Design the context hierarchy:**
   - What goes in the root context file? (Small. Very small.)
   - What goes in nested context files, scoped by team area?
   - What is runtime-loaded at invocation time?
   - Does the 5-minute navigability test pass: starting from any entry point, can a newcomer or AI agent reach the relevant guidance for their task in under five minutes?
4. **Assign ownership to each skill area:** Every skill has a named owner. a person, not a role. who is accountable for keeping it current.
5. **Wire through the adapter:** Wire each runtime through its matching adapter (Claude Code, Codex, Antigravity, or Copilot). Multi-runtime teams share one root `AGENTS.md` and wire each active runtime through its adapter.

6. **Dog-food the MVO on the team's real work for one week** before declaring it shipped. An MVO that has never been invoked on real work is speculation, not a minimum viable anything.

7. **Run Tier 1 reviewers against the MVO:** Address findings. Re-run until clean.

## Outputs

- **Three to five skills** with paired generators and reviewers, ready to invoke
- **A root context file** (a runtime-neutral `AGENTS.md` with thin per-runtime shims such as `CLAUDE.md` or `.github/copilot-instructions.md`)
- **Nested context files** for each team area, scoped and loaded progressively
- **An ownership registry:** who owns what, named by person
- **One week of dog-fooding evidence:** invocations in real use, plans committed to `plans/`, reviewers run, adjustments made
- **A clean Tier 1 review** against the MVO

## Anti-patterns

- **Shipping without reviewers:** Non-negotiable. If a skill is not reviewer-paired, it is not in the MVO.
- **Starting with a thick root context file:** A fat root is the fastest way to kill the context window. Keep it thin; push detail into nested files that load on demand.
- **Shipping without named ownership:** Unowned skills rot fastest. Every skill has an owner named by person, not by role.
- **Skipping the dog-food week:** An MVO that has never been invoked on real work is not an MVO.
- **Adding a sixth skill "just because it would be useful":** The whole point of MVO is to say no. The sixth skill goes in the backlog, not the ship list.
- **Trying to anticipate every future need:** Stage 5 (factory feedback loop) handles emergent needs. Ship narrow, iterate broad.

## What the Tier 1 method reviewer checks

- Are there three to five skills, not more?
- Does every skill have a named generator and at least one named reviewer?
- Is the root context file under a reasonable size for the runtime?
- Are context files organised by team area, with nested structure or `applyTo` globs depending on runtime?
- Is every skill area owned by a named person?
- Is there evidence of at least one week of dog-fooding before ship?
- Does the MVO pass the 5-minute navigability test from plausible team-member queries?

## Related files

- [02-bus-factor-audit.md](02-bus-factor-audit.md): inputs
- `templates/context-hierarchy.md`. the context layout template
- [04-forcing-function-handoff.md](04-forcing-function-handoff.md): the next stage, which ties the MVO to a ritual
- `method/the-koine-loop.md`. the generator-reviewer pairing rule
- `adapters/claude-code/`, `adapters/codex/`, `adapters/antigravity/`, and `adapters/copilot/`. runtime wiring