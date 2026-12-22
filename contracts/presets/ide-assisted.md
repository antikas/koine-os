---
name: Preset - ide-assisted
description: The `ide-assisted` preset. IDE chat assistants (GitHub Copilot, Cursor). MCP subset, workspace-open as session-open approximation, no per-turn hook, chat-participant for pre-tool-use.
type: contract
version: 1.0
preset: ide-assisted
capabilities:
  - hooks-partial
  - mcp-subset
  - workspace-context
  - custom-instructions-injection
declares: preset-ide-assisted
tags:
  - type/contract
  - type/preset
  - scope/koine-os
  - scope/delivery
aliases:
  - ide-assisted preset
---

# Preset: `ide-assisted`

## Intent

IDE chat assistants that run inside a developer's IDE session (VS Code, JetBrains, Cursor). The contract accepts that the runtime was not designed as a lifecycle-aware composition host; most hooks are approximated rather than native, T0/T1 injection runs through the IDE's custom-instructions mechanism, and `per_turn` is unavailable in most implementations.

IDE chat assistants are a common runtime for teams, so `ide-assisted` is a first-class preset with explicit degradation rules.

## Default capability values

```yaml
preset: ide-assisted
contract_version: "1.0"
capabilities:
  hooks:
    session_open: workspace-open
    session_close: none
    per_turn: none
    pre_tool_use: chat-participant
    pre_close: none
  tool_protocol: mcp-subset
  signal_sources:
    cs1_explicit: yes
    cs2_inferred: yes
    cs3_environment: yes
    cs4_structured: yes
  trace_visibility: summary
  subagent: no
  t0_t1_injection: custom-instructions-file
```

## Justification per field

- **`session_open: workspace-open`.** Most IDE chats have no explicit session-start hook; opening a workspace is the closest lifecycle analog. Composition's `session_open` fires on workspace activation or first user turn, whichever comes first.
- **`session_close: none`.** IDE chats typically have no shutdown event the composition layer can hook. Close-gate reviewer chains fire only when the user invokes a close skill.
- **`pre_close: none`.** IDE chats expose no pre-close hook. Pre-close principles fire as advisory context at `session_open`, with no close gate.
- **`per_turn: none`.** IDE chats do not expose a per-turn hook. Principles with `fires_at: per_turn` degrade per [../graceful-degradation.md](../graceful-degradation.md): they fire at `pre_tool_use` (chat-participant) where possible, else at `session_open` only as advisory context.
- **`pre_tool_use: chat-participant`.** Copilot's chat-participant mechanism allows intercepting tool calls within the chat surface. Partial approximation; does not cover every tool invocation path (for example, inline completions bypass chat-participant entirely).
- **`tool_protocol: mcp-subset`.** MCP support is present but partial in most IDE chats. Some composition queries route through MCP; others fall back to filesystem.
- **All four signal sources `yes`.** IDE chats have access to explicit commands, conversation, workspace environment (cwd, open files, git branch), and can read structured state files. All four CS sources are workable.
- **`trace_visibility: summary`.** IDE chats surface summaries inline but typically limit long-form trace output. Full trace is written to filesystem for inspection.
- **`subagent: no`.** IDE chats do not support subagent isolation; complex subtasks run in the same chat context or are declined.
- **`t0_t1_injection: custom-instructions-file`.** IDE chats read a custom-instructions file (Copilot: `.github/copilot-instructions.md`; Cursor: `.cursorrules`) on workspace open. Composition layer writes the computed T0/T1 bundle to this file at workspace activation (or on demand via a refresh skill).

## Degradation required

Principles and policies with `fires_at: per_turn` cannot fire as intended. Degradation path: they fire at `pre_tool_use` (chat-participant) where possible, else at `session_open` only as advisory context, with a notification on session open listing which principles have been downgraded. See [../graceful-degradation.md](../graceful-degradation.md) for the full rule.

Close-gate reviewer chains degrade to skill-invocation-triggered: the user explicitly runs a close skill at end of work rather than relying on a native shutdown hook.

Traces produced by `explain()` write to filesystem by default; summary is visible inline, full trace is available at a declared path.

## Known runtimes declaring this preset

- [../runtime-profiles/github-copilot.md](../runtime-profiles/github-copilot.md): GitHub Copilot Chat in VS Code and JetBrains

## Related files

- [../delivery-capability-schema.md](../delivery-capability-schema.md): field definitions and enums
- [../graceful-degradation.md](../graceful-degradation.md): degradation rules this preset invokes
- [../versioning.md](../versioning.md): contract version negotiation
- [INDEX.md](INDEX.md): presets index
