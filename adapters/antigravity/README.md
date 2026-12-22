---
name: Koine-OS Antigravity Adapter
description: How Koine-OS runs on Antigravity (desktop app plugin and CLI), shared skills, least-privilege MCP scoping, and separate-installation verification
type: adapter
tags:
  - type/adapter
  - project/koine-os
  - runtime/antigravity
aliases:
  - Antigravity Adapter
  - Koine-OS on Antigravity
---

# Koine-OS Antigravity Adapter

## Purpose

This adapter delivers the runtime-neutral Koine-OS method through Antigravity across both the desktop app and the CLI. Cross-project operating rules stay in `<core-rules-path>` and project context stays in each repository's `AGENTS.md`; this adapter supplies only Antigravity plugin, rule, hook, and MCP wiring.

## Installation layouts

Antigravity desktop app and CLI installations hold separate configuration roots. Inspect and maintain each installation from its own configuration home.

### Desktop app plugin layout

Inside the desktop app's plugin directory (`<config-root>/plugins/<plugin-name>/`), a Koine-OS plugin carries:

| File | Purpose |
|---|---|
| `rules/AGENTS.md` | Thin runtime rule directing interactive sessions to the core rules and the nearest project `AGENTS.md`. |
| `hooks.json` | Hook registration wiring session startup to the hook script. |
| `hooks/<hook-script>.py` | Session hook that reads `<core-rules-path>` into context. |
| `skills/<name>/SKILL.md` | Thin skill wrappers referencing neutral prompts by path. |
| `mcp_config.json` | MCP server declarations scoped to what the plugin requires. |

Inspect the plugin's `mcp_config.json` before adding a global MCP server so connections are not duplicated or over-broadly exposed.

### CLI layout

Inside the CLI's configuration directory (`<config-root>/`), Antigravity CLI uses:

| File or command | Purpose |
|---|---|
| `rules/<rule-file>.md` | Thin rule directing interactive sessions to read `<core-rules-path>` and the nearest project `AGENTS.md`. |
| `mcp_config.json` | MCP server configuration with explicit `enabledTools` (for example `["<tool-name>"]`) scoping each `<server-name>` connection to only the tools it needs, for least privilege. |
| `agy plugin list` / `agy mcp list` | Inspect registered plugins and MCP servers in that CLI installation. |

Setting `enabledTools` explicitly on each MCP connection enforces least privilege: a connection exposes only the named tools required by that installation or role.

## Shared skills and project context

Koine-OS stores shared skills in one canonical `.agents/skills/` tree. Antigravity reaches shared skills either natively or through a link from its own skills folder, alongside any runtime overrides, project `.agents/`, and the nearest project `AGENTS.md`.

When two environments (such as a host OS and a container or subsystem) share a skill file through a symlink or junction, resolve the link target before editing so changes land in the single canonical source.

See [WRAPPER-TEMPLATE.md](WRAPPER-TEMPLATE.md) for the canonical plugin skill wrapper in `skills/<name>/SKILL.md`.

## How the Koine Loop runs on Antigravity

The loop shape is identical across runtimes:

1. **Step 1, prompt:** Write the plan to `plans/YYYY-MM-DD-<topic>/plan.md`, naming the generator, inputs, reviewers, and output paths.
2. **Step 2, create:** Invoke the generator skill wrapper. Write the draft to `plans/YYYY-MM-DD-<topic>/draft-v1.md`, not to chat.
3. **Step 3, review:** Run paired reviewers as explicit separate or sequential per-reviewer invocations, each writing its critique file to `plans/YYYY-MM-DD-<topic>/review-<reviewer-name>.md`.
4. **Step 4, adjust:** Read the critique files and write `draft-v2.md` without overwriting earlier drafts.
5. **Step 5, loop:** Repeat steps 3 and 4 until all reviewers pass within the approved round limit, then promote the clean output out of `plans/`.

## Separate-installation verification

Because desktop app and CLI installations keep separate configuration, verify every affected installation from its own configuration root:

1. **Startup and hook check:** Test a fresh session startup or execute the installed session hook directly to confirm the core rules load without error.
2. **Registration versus actual use:** Check the configured MCP server and actual tool use separately. A tool listing (such as `agy mcp list`) proves registration only; it does not prove end-to-end execution or policy isolation.
3. **Managed-role isolation:** For any managed or unattended role, inspect its launch policy and verify both directions: the role can call its assigned `<server-name>` and `<tool-name>`, and it cannot call a server or private context store it is not assigned. Keep private context out of unattended roles.
4. **Cross-runtime parity:** After a settings change, check that corresponding Claude Code and Codex configurations remain aligned on the same core rules and project `AGENTS.md`.

## Vendor documentation

- [Antigravity customization discovery](https://antigravity.google/docs/customization-discovery/?tab=cli)
- [Antigravity MCP settings](https://antigravity.google/docs/mcp/?tab=cli)

## Related files

- [WRAPPER-TEMPLATE.md](WRAPPER-TEMPLATE.md): canonical plugin skill wrapper for `skills/<name>/SKILL.md`
- [../claude-code/README.md](../claude-code/README.md): Claude Code adapter
- [../codex/README.md](../codex/README.md): Codex adapter
- [../copilot/README.md](../copilot/README.md): Copilot adapter
- [../INDEX.md](../INDEX.md): all runtime adapters
- [../../method/instruction-inheritance.md](../../method/instruction-inheritance.md): four-layer instruction stack and shared skills
- [../../method/the-koine-loop.md](../../method/the-koine-loop.md): the loop this adapter runs
