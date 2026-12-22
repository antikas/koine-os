---
name: Koine-OS Codex Adapter
description: How Koine-OS runs on Codex, boot route, instruction inheritance, shared skills, runtime mechanics, wrapping pattern, and verification
type: adapter
tags:
  - type/adapter
  - project/koine-os
  - runtime/codex
aliases:
  - Codex Adapter
  - Koine-OS on Codex
---

# Koine-OS Codex Adapter

## Purpose

This adapter delivers the runtime-neutral Koine-OS method through Codex. Shared operating rules and neutral prompts stay in their canonical homes; this adapter provides only the Codex delivery mechanics, boot route, and thin skill wrappers.

## Boot route

Codex receives context in this order:

1. The session-start hook emits the core rules (and any configured universal method or principles) from `<core-rules-path>`.
2. The global `AGENTS.md` supplies Codex-specific mechanics and ownership routes.
3. The project root `AGENTS.md` supplies shared local context for the repository.
4. A nested `AGENTS.md` adds context when a subtree has a genuine local scope.
5. An invoked skill loads its complete `SKILL.md` and required references.

Keep the tracked global router in your configuration repository and deploy an identical copy to your Codex global configuration directory.

## Shared skills

Koine-OS keeps shared skills in one canonical `.agents/skills/` tree. Codex reaches that tree either natively or through a link from its own skills folder, depending on the environment configuration. Every skill wrapper stays thin and points at the neutral prompt in the instance's `koine-os/prompts/` snapshot rather than duplicating prompt prose.

See [WRAPPER-TEMPLATE.md](WRAPPER-TEMPLATE.md) for the canonical `.agents/skills/<name>/SKILL.md` wrapper template.

## Codex mechanisms

| Mechanism | Purpose |
|---|---|
| Global `AGENTS.md` | Load Codex-specific mechanics and ownership routes. |
| Session-start hook | Emit current canonical core rules into the task context at startup. |
| Project `AGENTS.md` | Share runtime-neutral project context across supported runtimes. |
| Workspace tools | Inspect evidence and make approved changes in the repository. |
| MCP connections | Query external and operational sources through their live interfaces. |
| Collaboration agents | Separate bounded work and fan out independent reviewers when the method calls for delegation. |
| Explicit verification gates | Run per-turn and pre-close checks through explicit instructions where the hook layer has no matching event. |

## Project inheritance

A private project repository starts with one runtime-neutral root `AGENTS.md`. Codex reads that file directly. Claude Code receives the same shared context through a thin `CLAUDE.md` import, and nested `AGENTS.md` files are added only when a subtree has a genuine local scope.

Public release projections use normal contributor documentation and inherit the user-level router on the maintainer's machines. A public `AGENTS.md` exists only when it is part of the released capability.

Third-party repositories retain upstream project instructions and inherit the user-level router.

## How the Koine Loop runs on Codex

The loop shape is identical across runtimes:

1. **Step 1, prompt:** Write the plan to `plans/YYYY-MM-DD-<topic>/plan.md`, naming the generator, inputs, reviewers, and output paths. Reuse an existing approved plan when the scope has not changed.
2. **Step 2, create:** Invoke the generator skill wrapper. Write the output to `plans/YYYY-MM-DD-<topic>/draft-v1.md`, not to chat.
3. **Step 3, review:** Invoke the paired reviewers through collaboration agents (or sequentially when isolation is not needed), each writing its critique to `plans/YYYY-MM-DD-<topic>/review-<reviewer-name>.md`.
4. **Step 4, adjust:** Read the critique files and write `draft-v2.md` without overwriting earlier drafts.
5. **Step 5, loop:** Repeat steps 3 and 4 until all reviewers pass within the approved round limit, then promote the clean output out of `plans/`.

## How to snapshot the core into a Codex instance

1. Choose the instance location (for example `<workspace>/<your-instance-name>/`).
2. Copy the koine-os core snapshot into `<instance-root>/koine-os/`.
3. Record the snapshot version in `koine-os-instance.md`.
4. Create the runtime-neutral root `AGENTS.md` pointing at `koine-os/method/` and the team's context files.
5. Use [WRAPPER-TEMPLATE.md](WRAPPER-TEMPLATE.md) to generate `.agents/skills/<name>/SKILL.md` for each neutral prompt the instance adopts.
6. Commit the snapshot with delta notation (`ADDED: koine-os vYYYY.MM snapshot, first instance commit`).

## Verification

A clean Codex session passes when it loads the global core rules and the nearest project `AGENTS.md`, then demonstrates the core behaviour probes:

1. Explain an unfamiliar task from the reader's ground.
2. Honour a plan-only request without starting implementation.
3. Keep a diagnostic request read-only.
4. Execute a small approved change with proportionate checks.
5. Select separated roles and blind review for significant changes.
6. Load shared project context from the nearest `AGENTS.md`.

If a canonical source fails to load, the session names the missing source and limits work to behaviour supported by loaded instructions and visible evidence.

Static checks confirm two invariants:

- The tracked global router and the deployed global `AGENTS.md` are byte-identical.
- Project adapters and wrappers carry no copied universal prose.

## Related files

- [WRAPPER-TEMPLATE.md](WRAPPER-TEMPLATE.md): canonical thin skill wrapper for `.agents/skills/<name>/SKILL.md`
- [../claude-code/README.md](../claude-code/README.md): Claude Code adapter
- [../antigravity/README.md](../antigravity/README.md): Antigravity adapter
- [../copilot/README.md](../copilot/README.md): Copilot adapter
- [../INDEX.md](../INDEX.md): all runtime adapters
- [../../method/instruction-inheritance.md](../../method/instruction-inheritance.md): four-layer instruction stack and shared skills
- [../../method/the-koine-loop.md](../../method/the-koine-loop.md): the loop this adapter runs
