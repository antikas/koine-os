---
name: Readiness Projector
description: Generic prompt that produces the "what is available now" projection view from the readiness tracker, a derived artefact that is regenerated, never hand-edited
type: prompt
tags:
  - type/prompt
  - project/koine-os
  - cross-cutting
  - generator
  - discipline/intent-readiness
aliases:
  - Readiness Projector
  - Available Now View
---

# Readiness Projector (Generic)

## Specification

### Inputs

- **`tracker_file`:** the path to the instance's readiness tracker file (populated by `lifecycle-state-tracker`)
- **`projection_output_path`:** the path where the projection view is written (e.g. `technology/available.md`, `patterns/ready.md`, `policies/enforceable.md`. domain-specific)
- **`projection_scope`** *(optional)*. filter by `entity_type` or `domain`; default is to include all entities
- **`projection_title`:** a human-readable title for the output view (e.g. *"Available Technologies"*, *"Enforceable Patterns"*, *"Active Policies"*)

### Transformation

Read the readiness tracker, filter entities by their current state and (optionally) by scope, and produce a projection view in a consistent structure. The projection is a **derived artefact**: it is regenerated from scratch every time this prompt runs, and any hand edits to the output file are wiped on the next run.

Transformation:

1. **Read the tracker file**
2. **Filter entities** whose `current-state` is `Available` or `In-Use` (i.e., actually usable right now)
3. **Apply optional scope filter** by `entity_type` or `domain` if provided
4. **Sort entities:** typically alphabetically by name, or by state (In-Use first, then Available)
5. **Produce the projection** in a human-readable markdown format with:
   - A header declaring this is a derived artefact with regeneration timestamp
   - A warning that hand edits will be wiped
   - The entity list with current state, owner, and date entered current state
   - A summary count at the top
6. **Write the projection** to `projection_output_path`, overwriting any existing content

### Output shape

```markdown
---
name: <projection_title>
description: Derived projection of the readiness tracker, regenerated, not hand-edited
type: projection
source: <tracker_file>
regenerated-at: <YYYY-MM-DD HH:MM>
regenerated-by: readiness-projector
warning: Hand edits to this file will be wiped on the next projection run. Edit the source (<tracker_file>) instead.
---

# <projection_title>

**Regenerated:** <YYYY-MM-DD HH:MM>
**Source:** `<tracker_file>`
**Scope:** <entity_type or domain filter, or "all entities">

**Count:**
- In use: <N>
- Available (not yet adopted): <N>
- Total: <N>

## In use

Entities currently in active use.

| Name | Type | Owner | In this state since | Authorising decision |
|------|------|-------|---------------------|----------------------|
| <name> | <type> | <owner> | <date> | <link> |

## Available (ready to adopt but not yet in use)

Entities that are ready for the team to use but have not yet been adopted.

| Name | Type | Owner | In this state since | Authorising decision |
|------|------|-------|---------------------|----------------------|
| <name> | <type> | <owner> | <date> | <link> |

---

**Do not hand-edit this file:** It is regenerated from `<tracker_file>` by `koine-os/prompts/readiness-projector.md`. Any edits made here will be wiped on the next regeneration. To change what appears here, update the tracker using `koine-os/prompts/lifecycle-state-tracker.md`.
```

### Verification criteria (what the reviewer will check)

1. The output file has the "derived projection" header and warning
2. The `regenerated-at` timestamp is current
3. Every entity in the output has `current-state` of `Available` or `In-Use` in the source tracker
4. No entity in the source tracker with those states is missing from the output
5. The projection is a complete overwrite of the previous projection (no old content preserved)
6. The `source` field in the projection's frontmatter points to the tracker file

## Execution steps

### Step 1: Load the tracker

- Open `tracker_file`
- Parse it
- Build a list of all entities with their current state

### Step 2: Filter

- Keep only entities whose `current-state` is `Available` or `In-Use`
- Apply `projection_scope` filter if provided (by `entity_type` or `domain`)

### Step 3: Sort and group

- Group by current state (In-Use first, then Available)
- Within each group, sort alphabetically by entity name

### Step 4: Build the projection content

- Compute the counts (in-use, available, total)
- For each entity, extract the most recent history entry for its current state to get "in this state since" date and authorising decision
- Render the markdown

### Step 5: Write the projection

- **Overwrite** `projection_output_path` entirely
- Do not preserve any pre-existing content; the projection is a complete regeneration
- Confirm the write succeeded

### Step 6: Return summary

Return a short confirmation:

```
Readiness projection regenerated at <projection_output_path>.
In use: <N>. Available: <N>. Total: <N>.
Source: <tracker_file>.
```

## Halting rules

- Halt if `tracker_file` does not exist or cannot be parsed
- Halt if the tracker is empty (nothing to project; likely an error)
- Do NOT preserve any hand edits in the output file. the whole point of a projection is that it is derived, and hand edits are wrongful
- Do NOT modify the source tracker from this prompt (this prompt is read-only against the tracker)
- Do NOT filter out entities the scope says to include; filtering is explicit, not inferred

## Related files

- `method/intent-readiness-separation.md`: the principle
- `prompts/lifecycle-state-tracker.md`: the prompt that writes to the tracker this projector reads
- `prompts/intent-vs-readiness-reconciler.md`: the prompt that cross-references tracker + decision log for gap reporting
- `templates/lifecycle-state-machine.md`: the state definitions