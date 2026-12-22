---
name: Runtime profile - Claude Desktop
description: Claude Desktop runtime profile. Inherits from the `tool-only` preset. MCP tool protocol, session-start hook only, CS-1/CS-2/CS-4 available, CS-3 unavailable. No per-turn, no pre-tool-use, no subagent.
type: contract
version: 1.0
runtime: claude-desktop
preset: tool-only
capabilities:
  - mcp
  - session-open-only
  - trace-filesystem
declares: runtime-profile-claude-desktop
tags:
  - type/contract
  - type/runtime-profile
  - scope/koine-os
  - scope/delivery
aliases:
  - Claude Desktop runtime profile
  - claude-desktop profile
---

# Runtime profile: Claude Desktop

## Declaration

```yaml
runtime: claude-desktop
preset: tool-only
contract_version: "1.0"
capabilities:
  hooks:
    session_open: native
    session_close: none
    per_turn: none
    pre_tool_use: none
    pre_close: none
  tool_protocol: mcp
  signal_sources:
    cs1_explicit: yes
    cs2_inferred: yes
    cs3_environment: no
    cs4_structured: yes
  trace_visibility: none
  subagent: no
  t0_t1_injection: session-start-hook-composes-claude-md-prepend
overrides: {}
```

No overrides. Claude Desktop realises the `tool-only` preset defaults as declared.

## How each capability maps to Claude Desktop concretely

### Hooks

- **`session_open: native`:** Claude Desktop fires a session-start event that the composition layer hooks via MCP. The principle bundle delivers here.
- **`session_close`, `per_turn`, `pre_tool_use`, `pre_close`: `none`:** Desktop's chat-interface shell does not expose these lifecycle events. All principles with these `fires_at` values degrade per [../graceful-degradation.md](../graceful-degradation.md).

### Tool protocol

Full MCP server support. Retrieval queries, composition queries, and `explain()` all route through MCP. Write-back from the composition layer to the knowledge store is also MCP-routed.

### Signal sources

- **CS-1 explicit:** explicit command at session start or via tool invocation.
- **CS-2 inferred:** conversation content is available, with inference running server-side or via a dedicated MCP endpoint.
- **CS-3 environment (`cs3_environment: no`):** Claude Desktop runs in a stateless chat shell with no cwd, no open-file context, and no git branch. The composition resolver falls back to CS-1 + CS-2 + CS-4.
- **CS-4 structured:** structured state files (dashboard, per-thread trackers) are readable via MCP filesystem access at session open.

### Trace visibility

Desktop does not surface arbitrary tool traces inline. `explain()` writes traces to filesystem at a configured path; the caller retrieves them via a dedicated show-trace skill.

### Subagent

No subagent spawn. Complex tasks run in-context or are declined.

### T0/T1 injection

The composition layer registers a session-start MCP handler that returns the composed principle bundle. Desktop surfaces the bundle via the initial system context.

## Degradation declarations

- **`session_close` missing:** closure-gate reviewer chains fire only on skill invocation.
- **`per_turn` missing:** principles with `fires_at: per_turn` fire at `session_open` only (batched into the open bundle as advisory context).
- **`pre_tool_use` missing:** `pre_write` principles become advisory only and cannot block tool calls. A pre-write violation is caught at closure-gate reviewer chain fire (skill-invoked) rather than at the tool-call moment.
- **`pre_close` missing:** pre-close principles fire as advisory context at `session_open`; there is no gate at close.
- **`cs3_environment: no`:** composition resolver documents that environment context is unavailable for this runtime and uses CS-1 + CS-2 + CS-4 combined resolution.
- **`trace_visibility: none`:** full trace always writes to filesystem with no inline summary fallback.
- **`subagent: no`:** complex work is declined with a trace.

## Use case

Claude Desktop is a primary runtime for stand-alone assistant workflows where the user interacts with the assistant directly outside a development context. Typical sessions include research reading, plan review, and exploratory conversation. The composition layer's value here is principle-backed retrieval and session-open T0 discipline; closure discipline is user-initiated.

## Test coverage

Every capability test in [../delivery-capability-schema.md](../delivery-capability-schema.md) marked applicable to `tool-only` must pass against a live Claude Desktop session.

## Known limitations

Same as the `tool-only` preset. Desktop is a thin client by contract design; compositional richness depends on MCP and skill-invoked closure.

## Related files

- [../presets/tool-only.md](../presets/tool-only.md): the preset this runtime realises
- [../delivery-capability-schema.md](../delivery-capability-schema.md): field definitions
- [../graceful-degradation.md](../graceful-degradation.md): degradation rules invoked by this profile
- [../versioning.md](../versioning.md): contract version negotiation
- [INDEX.md](INDEX.md): runtime profiles index
