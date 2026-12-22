---
name: Runtime profile - GitHub Copilot
description: GitHub Copilot runtime profile. Inherits from the `ide-assisted` preset. Declares where Copilot's lifecycle events approximate composition's, where they do not, and what degrades.
type: contract
version: 1.0
runtime: github-copilot
preset: ide-assisted
capabilities:
  - hooks-approximated
  - mcp-subset
  - workspace-context
  - custom-instructions-injection
declares: runtime-profile-github-copilot
tags:
  - type/contract
  - type/runtime-profile
  - scope/koine-os
  - scope/delivery
aliases:
  - Copilot runtime profile
  - github-copilot profile
---

# Runtime profile: GitHub Copilot

## Declaration

```yaml
runtime: github-copilot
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
overrides: {}
```

No overrides. Copilot realises the `ide-assisted` preset defaults as declared.

## How each capability maps to Copilot concretely

### Hooks

- **`session_open` (`workspace-open`):** Copilot fires when the IDE opens a workspace. The composition layer writes a composed principle bundle to `.github/copilot-instructions.md` (VS Code) or the equivalent JetBrains file on workspace activation. A refresh skill is available for mid-session re-composition.
- **`session_close: none`:** no shutdown event. Close-gate reviewer chains fire via explicit skill invocation (`/close-task`, `/close-session`).
- **`per_turn: none`:** no per-turn hook exposed. Principles with `fires_at: per_turn` cannot fire as intended; degradation per [../graceful-degradation.md](../graceful-degradation.md) applies.
- **`pre_tool_use` (`chat-participant`):** Copilot's chat-participant mechanism lets the composition layer register as a participant that intercepts chat-surface tool calls. It does **not** cover inline completions or non-chat tool invocations (edit-mode completions bypass chat entirely).
- **`pre_close: none`:** no native pre-close event; pre-close principles fire as advisory context at `session_open`, with no close gate.

### Tool protocol

Copilot's MCP support is partial as of contract v1.0. Some composition queries route through MCP (retrieval, composition query), while others fall back to filesystem (write-back, long-form trace retrieval). Starter packs can ship with a composition-layer skill wrapper that abstracts the protocol choice per invocation so the skill surface stays stable regardless of which protocol underlies each call.

### Signal sources

- **CS-1 explicit:** chat-participant slash commands and explicit bundle-refresh invocations.
- **CS-2 inferred:** conversation content inference available from chat history.
- **CS-3 environment:** Copilot has access to workspace root, open editor tabs, selection, and git branch via IDE APIs.
- **CS-4 structured:** Copilot reads workspace files; structured state files (dashboard, per-thread trackers) are read on workspace open.

### Trace visibility

`explain()` output surfaces as a summary inline in chat. Full trace is written to filesystem at a configured path and accessed via an explicit show-trace skill.

### Subagent

Copilot does not support subagent spawn with context isolation. Complex multi-step work runs in the same chat context or is declined by the composition layer with a notification.

### T0/T1 injection

Copilot reads a custom-instructions file on workspace open:

- VS Code: `.github/copilot-instructions.md`
- JetBrains: equivalent configured file

The composition layer writes the computed principle bundle to this file on workspace activation (via the workspace-open approximation). A refresh skill rewrites the file mid-session when the bundle changes (T1 domain switch, T2/T3 task kind change).

## Degradation declarations

From [../graceful-degradation.md](../graceful-degradation.md):

- **`per_turn` hook missing:** principles with `fires_at: per_turn` fire at `pre_tool_use` (chat-participant-triggered) where possible, or at `session_open` only, as advisory context, otherwise. Caller is notified on workspace open.
- **`session_close` hook missing:** closure-gate reviewer chains fire only on skill invocation (`/close-task`, `/close-session`). Users are notified on workspace open that closure discipline depends on deliberate invocation.
- **`pre_close` hook missing:** pre-close principles fire as advisory context at `session_open`, with no close gate. Caller is notified on workspace open.
- **`subagent: no`:** complex multi-step work either runs in-context or is declined. Composition emits a decline trace rather than silently failing.
- **`trace_visibility: summary`:** the inline summary includes a filesystem pointer to the full trace.

## Test coverage

Every capability test in [../delivery-capability-schema.md](../delivery-capability-schema.md) marked applicable to `ide-assisted` must pass when executed against a live Copilot session.

## Known limitations

- **Chat-participant coverage is partial.** Inline completions and edit-mode tool calls bypass the chat-participant hook. Composition gates declared at `pre_tool_use` fire only for chat-initiated tool calls.
- **No native close event.** Because `session_close` is `none`, closure-gate reviewer chains depend on the user deliberately invoking a close skill and are not automatically enforced. Because `pre_close` is `none`, pre-close principles fire as advisory context from `session_open` with no close gate.
- **`per_turn` gap.** Principles that legitimately need per-turn enforcement cannot fire with the intended cadence; degradation is documented and surfaced at workspace open.

## Related files

- [../presets/ide-assisted.md](../presets/ide-assisted.md): the preset this runtime realises
- [../delivery-capability-schema.md](../delivery-capability-schema.md): field definitions
- [../graceful-degradation.md](../graceful-degradation.md): degradation rules invoked by this profile
- [../versioning.md](../versioning.md): contract version negotiation
- [../../adapters/copilot/README.md](../../adapters/copilot/README.md): Copilot adapter
- [../../method/instruction-inheritance.md](../../method/instruction-inheritance.md): four-layer instruction stack and shared skills
- [INDEX.md](INDEX.md): runtime profiles index
