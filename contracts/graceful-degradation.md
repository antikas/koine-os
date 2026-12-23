---
name: Graceful degradation rules
description: Per-capability degradation rules. When a runtime declares a capability value below the full preset, this file names the fallback behaviour, the notification requirement, and the boundary at which degradation becomes refusal.
type: contract
version: 1.0
declares: graceful-degradation-rules
tags:
  - type/contract
  - scope/koine-os
  - scope/delivery
aliases:
  - graceful degradation
  - degradation rules
---

# Graceful degradation rules

## Principle

Every capability degrades rather than fails silently. When a runtime declares a capability value below the `full` preset default, the composition layer fires the capability's declared fallback, notifies the caller on session open which capabilities are degraded, and writes the degradation into the session trace.

Silent degradation is prohibited. A runtime that cannot fire `per_turn` must say so at session open, not pretend the hook fired.

Refusal happens at a narrow boundary: when the composition layer cannot compose a valid bundle at all, it writes a refusal trace and the session does not start. Refusal is rare; most capability gaps degrade to reduced-function composition rather than no composition.

## Per-capability rules

### `hooks.session_open`

| Declared value | Behaviour |
|----------------|-----------|
| `native` | Full. Bundle composes and delivers at session start. |
| `workspace-open` | Bundle composes at workspace activation; equivalent to session start for most IDE contexts. Caller notified that `session_open` fires on workspace activation, not on shell-level session-start. |
| `filesystem-polling` | Composition writes the bundle to a configured path; runtime reads on invocation. Caller notified of the path on first invocation. |
| `none` | **Refusal when paired with `t0_t1_injection: no-injection-skill-only`** (no way for principles to reach the runtime; composition layer writes a refusal trace and declines to compose). Otherwise, the session degrades with notification on first invocation, delivering the T0/T1 bundle through the declared `t0_t1_injection` mechanism. |

### `hooks.session_close`

| Declared value | Behaviour |
|----------------|-----------|
| `native` | Full. Close-gate reviewer chains fire on session end. |
| `skill-invocation` | Close-gate chains fire only when the user invokes a close skill (for example, `/close-session`, `/close-task`). Caller notified on session open that closure depends on explicit invocation. |
| `none` | Same as `skill-invocation` behaviour. Distinguished only for trace clarity (whether the runtime has a mechanism it chose not to use, or no mechanism at all). |

### `hooks.per_turn`

| Declared value | Behaviour |
|----------------|-----------|
| `native` | Full. Per-turn principles fire at each turn boundary. |
| `chat-participant` | Principles with `fires_at: per_turn` fire at chat-participant invocation (typically `pre_tool_use` equivalent). Covers chat-initiated tool calls only; inline completions and non-chat invocations bypass. Caller notified. |
| `none` | Per-turn principles fire at nearest available event: `pre_tool_use` if available, else `pre_close` if available, else `session_open` only (as advisory context). Caller notified on session open which principles have been downgraded and to what. |

### `hooks.pre_tool_use`

| Declared value | Behaviour |
|----------------|-----------|
| `native` | Full. Pre-write principles fire as gates; can block the tool call. |
| `chat-participant` | Fires for chat-initiated tool calls; inline or edit-mode tool calls bypass. Caller notified of coverage gap. |
| `none` | Pre-write principles become advisory-only. Violations are caught at `pre_close` reviewer chain fire (if that is available) or at closure-gate skill invocation. Caller notified that pre-write gates cannot block. |

### `hooks.pre_close`

| Declared value | Behaviour |
|----------------|-----------|
| `native` | Full. Pre-close reviewer chains fire before shutdown. |
| `skill-invocation` | Pre-close chains fire on explicit skill invocation. Caller notified of dependency. |
| `none` | Pre-close principles fire advisorily at `session_open` (as context to consider throughout); no gate at close. Caller notified. |

An optional end-of-turn check, such as [`handback_gate.py`](../adapters/handback_gate.py) on a `Stop` event, does not change the declared value. It inspects the wording of one reply and runs no pre-close principles or reviewer chains. A runtime without that event, or without the check installed, relies on the agent following the [working method](working-method-and-owner-gates.md#decisions-and-owner-gates) throughout the task.

### `tool_protocol`

| Declared value | Behaviour |
|----------------|-----------|
| `mcp` | Full. All composition calls (retrieval, composition query, explain, write-back) route through MCP. |
| `mcp-subset` | Composition layer declares which calls route through MCP; others fall back to filesystem. Caller notified of the protocol split. |
| `skill-wrapped` | Composition calls invoked as skills rather than raw MCP. Performance and latency differ; functional coverage similar for v1 calls. |
| `filesystem` | Composition layer writes request files; runtime reads and responds via filesystem. Slow but workable. Caller notified of latency implication. |
| `none` | Composition reduces to session-open filesystem-injected bundle only. Retrieval and composition queries unavailable during the session. Caller notified that only session-open composition works. |

### `signal_sources.cs1_explicit`

| Declared value | Behaviour |
|----------------|-----------|
| `yes` | Caller declarations reach the composition context resolver. |
| `no` | **Refusal.** Without explicit declarations, no other signal source can be trusted to infer domain correctly for arbitrary tasks. Composition layer refuses to compose. This is the one signal source that cannot degrade. |

### `signal_sources.cs2_inferred`

| Declared value | Behaviour |
|----------------|-----------|
| `yes` | Conversation content inference available; CS-2 participates in resolution. |
| `no` | CS-2 skipped; resolution falls back to CS-1 + CS-3 + CS-4 combined. Lower ambiguity tolerance (composition asks the caller on low-confidence resolutions more often). |

### `signal_sources.cs3_environment`

| Declared value | Behaviour |
|----------------|-----------|
| `yes` | Environment signal (cwd, open files, git branch) reaches composition. |
| `no` | CS-3 skipped. Composition relies on CS-1 + CS-2 + CS-4. Runtimes without environment (Desktop, voice-only custom-deployed) declare `no`. |

### `signal_sources.cs4_structured`

| Declared value | Behaviour |
|----------------|-----------|
| `yes` | Structured state files (dashboard, per-thread trackers) read at session open. |
| `no` | CS-4 skipped. Composition relies on CS-1 + CS-2 + CS-3 combined. Low-capability runtimes (`minimal` preset) typically declare `no`. |

### `trace_visibility`

| Declared value | Behaviour |
|----------------|-----------|
| `full` | Traces surface inline in the session. |
| `summary` | Inline summary; full trace written to a configured filesystem path. Caller notified of path on first `explain()` call. |
| `none` | Full trace to filesystem only. Caller invokes a show-trace skill to read. |

### `subagent`

| Declared value | Behaviour |
|----------------|-----------|
| `yes` | Subagent spawn with isolated context. Composition invokes subagents for complex multi-step work. |
| `limited` | Subagent-like mechanism with caveats (shared context, reduced isolation). Composition uses it where the caveats are acceptable; declines where they are not. |
| `no` | Complex multi-step work runs in-context or is declined with a refusal trace. Composition does not silently squeeze into a single context when a subagent would have been right. |

### `t0_t1_injection`

| Declared value | Behaviour |
|----------------|-----------|
| Any declared mechanism | Composition writes the bundle to the declared mechanism's surface. The value is an informational tag for the composition adapter; the adapter implementation per runtime profile handles the mechanism specifics. |
| `no-injection-skill-only` | T0 and T1 bundles fire only on explicit skill invocation. Session open has no automatic principle context. Caller notified on first invocation. |

## Multi-capability degradation and refusal boundary

A runtime declaring several `none` values accumulates degradation. At some point the accumulated degradation is no longer "graceful" but a refusal signal. The boundary:

- **Refusal** when:
  - `session_open: none` AND `t0_t1_injection: no-injection-skill-only` (no way for principles to reach the runtime)
  - `cs1_explicit: no` (no way for caller to declare context)
  - `tool_protocol: none` AND no filesystem-injected bundle path configured (no mechanism to deliver composed output)
- **Degraded (continues)** in all other cases, with notification.

Runtimes near the refusal boundary declare themselves as `custom-deployed` with explicit overrides declaring every gap.

## Notification discipline

On session open, the composition layer emits a notification to the caller listing every degraded capability, the fallback behaviour in effect, and any principles or policies whose firing has been downgraded.

The notification is not silent. Minimum content:

```
Composition layer loaded.
Runtime: <name>
Preset: <preset>
Degraded capabilities:
  - <capability>: <declared value> (fallback: <fallback behaviour>)
  - <capability>: <declared value> (fallback: <fallback behaviour>)
Principles downgraded:
  - <principle id>: fires_at: <original> -> fires_at: <degraded>
Policies downgraded:
  - <policy id>: <degraded behaviour>
```

Caller may suppress the notification on subsequent sessions via an explicit suppress declaration; the composition layer writes the suppression to the session trace.

## Related files

- [delivery-capability-schema.md](delivery-capability-schema.md): field definitions and enums
- [presets/full.md](presets/full.md): the undegraded baseline
- [presets/minimal.md](presets/minimal.md): the degradation floor
- [versioning.md](versioning.md): contract version negotiation (version incompatibility is refusal, not degradation)
- [INDEX.md](INDEX.md): delivery contracts index
