---
name: Delivery capability descriptor schema
description: v1 schema for the delivery capability descriptor that runtimes declare at instance root. Defines the field vocabulary, value enums, and test criterion per capability.
type: contract
version: 1.0
capabilities:
  - capability_descriptor
declares: delivery-capability-schema
degradation_rules: see graceful-degradation.md
tags:
  - type/contract
  - scope/koine-os
  - scope/delivery
aliases:
  - delivery capability schema
  - capability descriptor schema
---

# Delivery capability descriptor schema (v1)

## Scope

This file declares the schema for the delivery capability descriptor. Every Koine-OS runtime (Claude Code, Codex, Antigravity, GitHub Copilot, Claude Desktop, and custom-deployed agents) declares its capabilities at instance root per this schema. The composition layer reads the descriptor at session open and refuses to start on version incompatibility.

The schema is the source of truth for the delivery contract between the composition layer and the runtime. Presets (`full`, `ide-assisted`, `tool-only`, `minimal`, `custom-deployed`) instantiate the schema with defaults; runtime profiles (`claude-code`, `codex`, `antigravity`, `github-copilot`, `claude-desktop`) override specific fields.

## Terms

- **Composition layer:** the component that assembles standing principles and context for a session and reads the runtime's delivery capability descriptor.
- **Principle bundle:** the assembled set of active principles delivered to a runtime at session open or on refresh.
- **Principle tiers (T0 to T3):** four cascading governance tiers:
  - **T0 (universal):** standing principles that apply to every agent and every context in an instance.
  - **T1 (domain):** principles that apply within a declared domain; they inherit T0.
  - **T2 (task):** principles that apply within a specific task kind; they inherit T1.
  - **T3 (reviewer gates):** principles that apply at closure gates within a reviewer chain; they inherit T2.
- **`fires_at`:** the lifecycle point where a principle is checked (for example `session_open`, `per_turn`, `pre_write`, or `pre_close`).
- **`pre_write`:** the composition event before an action or write is performed; `hooks.pre_tool_use` is the runtime adapter's realisation of `pre_write`.
- **Reviewer chain:** the set of independent reviewers that run at a close gate before work is accepted.
- **Retrieval calls (`search()`, `recall()`, `explain()`):** the operations the composition layer invokes to search the knowledge store, recall relevant context, and produce a trace explaining how a bundle or decision was composed.
- **Context signal sources (CS-1 to CS-4):** the four inputs used to resolve session context: CS-1 explicit caller declarations, CS-2 conversation or task inference, CS-3 runtime environment state (working directory, open files, git branch), and CS-4 structured state files (such as dashboards or per-thread trackers).

## Schema

```yaml
runtime: <runtime identifier string>
preset: full | ide-assisted | tool-only | minimal | custom-deployed
contract_version: <semver>
capabilities:
  hooks:
    session_open: <value>
    session_close: <value>
    per_turn: <value>
    pre_tool_use: <value>
    pre_close: <value>
  tool_protocol: mcp | mcp-subset | skill-wrapped | filesystem | none
  signal_sources:
    cs1_explicit: yes | no
    cs2_inferred: yes | no
    cs3_environment: yes | no
    cs4_structured: yes | no
  trace_visibility: full | summary | none
  subagent: yes | limited | no
  t0_t1_injection: <mechanism>
overrides: <optional map of field overrides above the preset defaults>
```

## Field definitions

### `runtime`

Stable identifier for the runtime. Lowercase, hyphenated. Examples: `claude-code`, `codex`, `antigravity`, `github-copilot`, `claude-desktop`, `support-agent`.

**Required.** String. No validation beyond uniqueness within the instance.

### `preset`

The named preset that this runtime inherits defaults from. One of five values.

**Required.** Enum: `full | ide-assisted | tool-only | minimal | custom-deployed`.

### `contract_version`

Semantic version of the capability descriptor schema that this runtime declares compliance with. Composition refuses to start if the runtime's declared version is incompatible with the composition layer's expected version.

**Required.** Semver string. v1 schemas declare `1.0`.

### `capabilities.hooks`

Five hook fields declare what lifecycle hooks the runtime supports. Each hook field takes one of these values:

- `native`: the runtime fires the hook as a native lifecycle event (for example, Claude Code's SessionStart hook)
- `workspace-open`: approximated by a workspace-open event (Copilot's pattern for `session_open`)
- `chat-participant`: approximated by a chat-participant mechanism (Copilot's pattern for `pre_tool_use`-like invocations)
- `skill-invocation`: approximated by a deliberate skill invocation at the lifecycle point
- `filesystem-polling`: runtime polls for state change markers on disk
- `none`: the hook is not available on this runtime; degradation per [graceful-degradation.md](graceful-degradation.md) applies

**Required field set** (all five must be declared; value `none` is acceptable where unavailable). Each field is a string from the enumerated vocabulary above.

### `capabilities.tool_protocol`

How the runtime exposes tools to the composition layer and receives retrieval calls.

- `mcp`: full Model Context Protocol server; retrieval, composition queries, and write-back all routed
- `mcp-subset`: partial MCP (some capabilities; for example, IDE assistants with partial MCP coverage)
- `skill-wrapped`: tools exposed as skill invocations rather than MCP
- `filesystem`: tools exposed as filesystem artefacts the runtime reads
- `none`: no tool protocol; composition reduces to filesystem-injected bundle at session open

**Required.** Enum as above.

### `capabilities.signal_sources`

Use YAML Booleans `true` and `false` for new signal descriptors. For these four fields, also accept the legacy values `yes` and `no`. A YAML loader may already have parsed these as Booleans. Map the literal strings `yes` and `no` to true and false respectively. Reject other strings and numbers. Keep this conversion local to the four signal fields.

The fields declare which context signal sources the runtime exposes to composition.

- `cs1_explicit`: explicit caller declaration (direct command or skill invocation with domain specified)
- `cs2_inferred`: inferred from conversation or task content
- `cs3_environment`: derived from runtime environment (cwd, open files, git branch)
- `cs4_structured`: read from structured state files (dashboard frontmatter, per-thread state files)

**Required.** Four Boolean fields.

### `capabilities.trace_visibility`

How traces produced by `explain()` calls surface to the caller.

- `full`: live trace visible in the session (inline, via tool response, or via UI element)
- `summary`: summary visible; full trace written to filesystem for later inspection
- `none`: trace written to filesystem only; caller reads the trace file directly

**Required.** Enum.

### `capabilities.subagent`

This field is an enum. Quote `"yes"` and `"no"` when writing YAML. To read older descriptors, map a Boolean from an unquoted value back to the corresponding enum member. Keep `limited` as a string. The value describes whether the runtime supports subagent invocation.

- `yes`: subagent supported with full isolation (separate context window)
- `limited`: subagent-like mechanism available but with caveats (for example, shared context, no isolation)
- `no`: no subagent support

**Required.** Enum.

### `capabilities.t0_t1_injection`

The mechanism by which T0 and T1 principle bundles reach the runtime.

Values declared per runtime; examples:

- `session-start-hook-composes-claude-md-prepend`: the composition layer prepends a principle bundle to the session context at SessionStart (Claude Code pattern)
- `custom-instructions-file`: runtime reads a custom-instructions file on workspace open (Copilot pattern)
- `filesystem-injected-bundle`: composition writes the bundle to a file the runtime is configured to read (fallback pattern)
- `no-injection-skill-only`: no automatic injection; principles only fire via deliberate skill invocation (minimal preset)

**Required.** String from an open-world vocabulary (new mechanisms may appear; the schema does not close the set).

### `overrides`

Optional map of field overrides that the runtime declares above its preset defaults. Example:

```yaml
overrides:
  capabilities.hooks.per_turn: skill-invocation  # rather than the preset's 'native'
  capabilities.trace_visibility: summary          # rather than the preset's 'full'
```

**Optional.** Map. Validator checks that each override key resolves to a schema field and each value is from the field's enum.

## Test criteria per capability

Each capability declares the test that demonstrates its presence. Adapter implementations verify their declared capabilities against this table.

| Capability | Test criterion |
|------------|----------------|
| `hooks.session_open` | On session start, the runtime invokes the composition layer's session_open handler and receives a principle bundle. |
| `hooks.session_close` | On session end, the runtime invokes the session_close handler and any close-gate reviewer chains fire. |
| `hooks.per_turn` | After each assistant turn, the runtime invokes the per_turn handler and any `fires_at: per_turn` principles evaluate. |
| `hooks.pre_tool_use` | Before any tool call, the runtime invokes the pre_write handler (`pre_tool_use` is the adapter's realisation of composition's `pre_write`). |
| `hooks.pre_close` | Before the session closes, the runtime invokes the pre_close handler and reviewer chains fire. |
| `tool_protocol` | The composition layer can successfully invoke `search()`, `recall()`, and `explain()` on the runtime via the declared protocol. |
| `signal_sources.cs1_explicit` | Explicit caller declarations reach the composition context resolver. |
| `signal_sources.cs2_inferred` | Conversation content is available for inference-based context resolution. |
| `signal_sources.cs3_environment` | Runtime environment state (cwd, open files, git branch) is queryable. |
| `signal_sources.cs4_structured` | Structured state files (dashboard, per-thread trackers) are readable at session open. |
| `trace_visibility` | A trace produced by `explain()` reaches the caller via the declared visibility level. |
| `subagent` | The composition layer can spawn a subagent with the declared isolation semantics. |
| `t0_t1_injection` | A principle bundle produced at session_open reaches the runtime context via the declared mechanism. |

## Validator rules

- **Required fields present.** Any runtime descriptor missing a required field fails validation.
- **Enum values honoured.** Any field value not in its declared enum fails validation.
- **Overrides resolve.** Any `overrides:` key must resolve to a schema field path.
- **Contract version compatible.** The composition layer declares a minimum and maximum compatible contract version; runtimes outside that range refuse to start with a version mismatch error.
- **Degradation paths declared.** For any capability where the runtime declares an unavailable value, a degradation path must exist in [graceful-degradation.md](graceful-degradation.md).

## Related files

- [presets/full.md](presets/full.md), [presets/ide-assisted.md](presets/ide-assisted.md), [presets/tool-only.md](presets/tool-only.md), [presets/minimal.md](presets/minimal.md), [presets/custom-deployed.md](presets/custom-deployed.md): preset declarations with default values per field
- [runtime-profiles/claude-code.md](runtime-profiles/claude-code.md), [runtime-profiles/codex.md](runtime-profiles/codex.md), [runtime-profiles/antigravity.md](runtime-profiles/antigravity.md), [runtime-profiles/github-copilot.md](runtime-profiles/github-copilot.md), [runtime-profiles/claude-desktop.md](runtime-profiles/claude-desktop.md): concrete runtime declarations
- [graceful-degradation.md](graceful-degradation.md): per-capability degradation rules
- [versioning.md](versioning.md): contract version negotiation and incompatibility handling
- [INDEX.md](INDEX.md): delivery contracts index
