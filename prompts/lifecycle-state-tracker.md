---
name: Lifecycle State Tracker
description: Generic prompt for recording a lifecycle state transition of any tracked entity, the intent-readiness machinery that instances use for technology, patterns, policies, or any other governed item
type: prompt
tags:
  - type/prompt
  - project/koine-os
  - cross-cutting
  - generator
  - discipline/intent-readiness
aliases:
  - Lifecycle State Tracker
  - State Transition Recorder
---

# Lifecycle State Tracker (Generic)

## Specification

### Inputs

- **`entity_name`:** the name of the thing being tracked (a technology, a pattern, a policy, a principle, a feature. anything that has a lifecycle in the instance's domain)
- **`entity_type`:** the category of entity (e.g. `technology`, `pattern`, `policy`, `principle`, `feature`, `methodology`)
- **`from_state`:** the current state in the lifecycle state machine
- **`to_state`:** the state being transitioned to
- **`transition_date`:** the date of the transition (YYYY-MM-DD)
- **`owner`:** the named person who authorised or witnessed the transition
- **`evidence`:** a link, reference, or artefact that proves the transition happened (a link to the ADR, the procurement ticket, the go-live announcement, the migration report, etc.)
- **`authorising_decision`:** a link to the decision in the decision log that authorises this transition
- **`tracker_file`:** the path to the instance's readiness tracker file

### Transformation

Validate the transition is legal under the instance's declared state machine, then append the transition to the entity's history in the readiness tracker.

Steps:

1. **Load the readiness tracker** at `tracker_file`
2. **Find the entity** by `entity_name` and `entity_type`. If it does not exist, this is the first transition (Proposed); initialise the entry.
3. **Validate the transition**:
   - Does `from_state` match the entity's current state in the tracker?
   - Is `from_state → to_state` a valid transition under the declared state machine (see `templates/lifecycle-state-machine.md`)?
   - If the instance has renamed the canonical states, check against the instance's declared renames.
4. **Validate the evidence**:
   - Is a link or reference provided?
   - Is the authorising decision provided?
   - If either is missing, halt.
5. **Append the transition** to the entity's history list
6. **Update the entity's `current-state`** field to `to_state`
7. **Write the updated tracker back** to the file

### Output shape

The tracker file structure (YAML or markdown table, both supported):

```yaml
# readiness-tracker.md or readiness-tracker.yaml

entities:
  - entity: <name>
    entity-type: <type>
    domain: <domain>
    current-state: <state>
    owner: <person>
    backup-owner: <person>
    history:
      - from: <state>
        to: <state>
        date: <YYYY-MM-DD>
        owner: <person>
        evidence: <link>
        authorising-decision: <link>
      - from: <state>
        to: <state>
        date: <YYYY-MM-DD>
        owner: <person>
        evidence: <link>
        authorising-decision: <link>
```

### Verification criteria (what the lifecycle-transition-reviewer will check)

1. The transition is recorded with date, owner, and evidence
2. The `from_state` in the new history entry matches the previous `current-state` of the entity (no skipped states)
3. The transition is legal under the declared state machine
4. The authorising decision is linked to an entry in the decision log
5. The entity's `current-state` field is updated to match the new transition's `to` state
6. The history list is append-only (no entries deleted or modified)

## Execution steps

### Step 1: Load the tracker

- Open `tracker_file`
- Parse it (YAML or markdown table)
- Build an in-memory map of entities by `entity_name` + `entity_type`

### Step 2: Find or initialise the entity

If the entity exists in the tracker:
- Extract its current state
- Proceed to Step 3 (validation)

If the entity does NOT exist:
- This must be the first transition for this entity
- Valid first transitions are `<none> → Proposed` or `<none> → Decided` (skipping Proposed is allowed for things that arrive pre-proposed)
- Any other first transition is invalid. halt and ask

### Step 3: Validate the `from_state`

- If the provided `from_state` does not match the entity's current state in the tracker, halt and report the mismatch
- If this is the first transition and `from_state` is not `<none>`, halt

### Step 4: Validate the transition legality

- Consult the state machine (canonical states from `templates/lifecycle-state-machine.md` or the instance's declared renames)
- Confirm `from_state → to_state` is a valid transition
- Typical valid transitions:
  - `Proposed → Decided` or `Proposed → Abandoned`
  - `Decided → In-Preparation` or `Decided → Abandoned`
  - `In-Preparation → Available` or `In-Preparation → Abandoned`
  - `Available → In-Use` or `Available → Sunset-Announced`
  - `In-Use → Sunset-Announced`
  - `Sunset-Announced → Migrating`
  - `Migrating → Retired`
- If the transition is not in the valid set (or the instance's extended set), halt and report

### Step 5: Validate evidence

- Is `evidence` provided and non-empty?
- Is `authorising_decision` provided and non-empty?
- Can the links be resolved? (If they are file paths, confirm the files exist; if URLs, confirm they are well-formed)
- If any check fails, halt

### Step 6: Append the transition

- Add a new entry to the entity's `history` list:
  ```yaml
  - from: <from_state>
    to: <to_state>
    date: <transition_date>
    owner: <owner>
    evidence: <evidence>
    authorising-decision: <authorising_decision>
  ```
- Update the entity's `current-state` field to `to_state`

### Step 7: Write back

- Serialise the updated tracker
- Write back to `tracker_file`
- Confirm the write succeeded
- Return a short confirmation with the updated entity's current state

## Halting rules

- Halt if any required input is missing
- Halt if `from_state` does not match the tracker's current state for this entity
- Halt if the transition is not legal under the state machine
- Halt if evidence or authorising decision is missing
- Halt if the evidence or authorising decision link cannot be resolved
- Do NOT silently skip states to make the transition "fit"
- Do NOT invent evidence or authorising decisions
- Do NOT modify history entries already in the tracker (append-only)

## Related files

- `method/intent-readiness-separation.md`: the principle this prompt supports
- `templates/lifecycle-state-machine.md`: the canonical state machine
- `prompts/readiness-projector.md`: produces the "what is available now" view from the tracker this prompt writes to
- `prompts/intent-vs-readiness-reconciler.md`: produces the gap report that cross-references the tracker with the decision log