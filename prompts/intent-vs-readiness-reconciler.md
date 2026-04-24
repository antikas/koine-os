---
name: Intent vs Readiness Reconciler
description: Generic prompt that produces the gap report, cross-references the decision log with the readiness tracker to expose where intent and operational reality have drifted apart
type: prompt
tags:
  - type/prompt
  - project/koine-os
  - cross-cutting
  - generator
  - discipline/intent-readiness
aliases:
  - Intent vs Readiness Reconciler
  - Gap Reporter
  - Gap Report Generator
---

# Intent vs Readiness Reconciler (Generic)

## Specification

### Inputs

- **`decision_log`:** path to the instance's decision log (ADRs, policy decisions, roadmap decisions, etc.)
- **`tracker_file`:** path to the readiness tracker (populated by `lifecycle-state-tracker`)
- **`gap_report_output_path`:** where the gap report is written (e.g. `status/intent-readiness-gap.md`)
- **`decided_not_available_threshold_days`:** how long an entity can be `Decided` or `In-Preparation` before it counts as a gap (default: 90 days)
- **`sunset_not_migrating_threshold_days`:** how long an entity can be `Sunset-Announced` before it counts as a gap (default: 60 days)

### Transformation

Produce the gap report by cross-referencing the two sources of truth (decision log and readiness tracker) and finding four categories of drift:

1. **Decided-not-available:** entities that have been decided but are not yet available, exceeding the threshold
2. **Available-not-decided:** entities that are available or in-use but have no authorising decision in the decision log (shadow adoption)
3. **Retirement-decided-still-in-use:** entities that have been sunset-announced but are still in use, exceeding the threshold
4. **Sunset-without-target:** entities that are sunset-announced without a named replacement entity

The gap report is a **derived artefact**, it is regenerated every time this prompt runs, and hand edits are wiped.

### Output shape

```markdown
---
name: Intent vs Readiness Gap Report
description: Derived gap report, regenerated from decision log and readiness tracker; hand edits will be wiped
type: projection
sources:
  - decision-log: <decision_log>
  - readiness-tracker: <tracker_file>

regenerated-at: <YYYY-MM-DD HH:MM>
regenerated-by: intent-vs-readiness-reconciler
warning: Hand edits to this file will be wiped on the next regeneration. Act on gaps by updating the decision log, the tracker, or taking operational action.
---

# Intent vs Readiness Gap Report

**Regenerated:** <YYYY-MM-DD HH:MM>

**Scope:**
- Decision log: `<decision_log>`
- Readiness tracker: `<tracker_file>`
- Decided-not-available threshold: <N> days
- Sunset-not-migrating threshold: <N> days

## Summary

- **Decided-not-available:** <count> entities
- **Available-not-decided (shadow adoption):** <count> entities
- **Retirement-decided-still-in-use (migration debt):** <count> entities
- **Sunset-without-target (orphaned legacy):** <count> entities
- **Total gaps:** <count>

## Decided-not-available

Entities in state `Decided` or `In-Preparation` for more than <N> days. These are promises that have not yet become operational reality.

| Entity | Type | Current state | Decided on | Days in current state | Owner | Authorising decision |
|--------|------|---------------|------------|----------------------|-------|----------------------|
| <name> | <type> | <state> | <date> | <N> | <owner> | <link> |

**Impact:** delivery teams that need these entities cannot use them yet. They are making pragmatic choices with whatever is available today, and those choices may become technical debt.

## Available-not-decided (shadow adoption)

Entities in state `Available` or `In-Use` with no authorising decision in the decision log.

| Entity | Type | Current state | First seen available | Owner | Evidence of use |
|--------|------|---------------|---------------------|-------|-----------------|
| <name> | <type> | <state> | <date> | <owner> | <where it's being used> |

**Impact:** the team is depending on things that have never been formally approved. If the entity breaks, is deprecated upstream, or creates compliance issues, there is no decision trail to appeal to.

## Retirement-decided-still-in-use (migration debt)

Entities in state `Sunset-Announced` for more than <N> days without transitioning to `Migrating`.

| Entity | Type | Sunset-announced on | Days since announcement | Owner | Replacement entity |
|--------|------|---------------------|------------------------|-------|-------------------|
| <name> | <type> | <date> | <N> | <owner> | <link or "not named"> |

**Impact:** retirement has been decided but is not happening. The entity continues to accumulate integrations, dependencies, and risk. Every day past the threshold increases the cost of the eventual migration.

## Sunset-without-target (orphaned legacy)

Entities in state `Sunset-Announced` without a named replacement in the decision log.

| Entity | Type | Sunset-announced on | Owner | Current consumers |
|--------|------|---------------------|-------|-------------------|
| <name> | <type> | <date> | <owner> | <teams/people still using> |

**Impact:** the team has committed to retiring something without knowing what replaces it. Consumers cannot migrate because there is nowhere to migrate to.

## Required actions

Gaps are not information; they are action prompts. For each gap above, the governance ritual (see `templates/forcing-function-registry.md`) decides the required action:

- For decided-not-available: escalate the in-preparation work, or change the decision
- For available-not-decided: ratify retroactively or retire the shadow adoption
- For retirement-decided-still-in-use: start migration or revert the retirement decision
- For sunset-without-target: name a replacement or cancel the sunset

## Next reconciliation

- **Scheduled for:** <date, typically tied to the governance ritual cadence>
- **Run by:** <owner of the forcing function>

---

**Do not hand-edit this file:** It is regenerated from the decision log and the readiness tracker. To close a gap, update one of the source files or take operational action.
```

### Verification criteria (what the reviewer will check)

1. The report has the "derived projection" header and warning
2. The `regenerated-at` timestamp is current
3. The four gap categories are computed correctly against the inputs
4. Every gap has enough context (dates, owners, evidence) to be actionable
5. No entity appears in multiple categories incorrectly
6. The summary counts match the detail tables
7. Thresholds are applied consistently

## Execution steps

### Step 1: Load both sources

- Read `decision_log`
- Read `tracker_file`
- Build two in-memory indices:
  - **Decisions index:** keyed by the entity the decision authorises
  - **Tracker index:** keyed by entity name + type

### Step 2: Compute decided-not-available

For each entity in the tracker:
- If `current-state` is `Decided` or `In-Preparation`:
  - Find the most recent history entry entering the current state
  - Compute days since that entry
  - If days > `decided_not_available_threshold_days`, add to the decided-not-available list

### Step 3: Compute available-not-decided

For each entity in the tracker:
- If `current-state` is `Available` or `In-Use`:
  - Check if the `authorising-decision` field in the history is present and resolvable to the decision log
  - If not, add to the available-not-decided list

Also check the decision log for decisions that authorise entities NOT present in the tracker at all, these are also shadow adoptions (decided but never tracked).

### Step 4: Compute retirement-decided-still-in-use

For each entity in the tracker:
- If `current-state` is `Sunset-Announced`:
  - Find the date of the sunset-announced transition
  - Compute days since that date
  - If days > `sunset_not_migrating_threshold_days`, add to the migration-debt list

### Step 5: Compute sunset-without-target

For each entity in the tracker:
- If `current-state` is `Sunset-Announced`:
  - Check the authorising decision for a named replacement entity
  - If no replacement is named, add to the orphaned-legacy list

Note: an entity can appear in BOTH the sunset-without-target list and the retirement-decided-still-in-use list if both conditions apply.

### Step 6: Build the report

- Compute the counts
- Render the markdown following the output shape above
- Include a "Required actions" section prompting the governance ritual

### Step 7: Write the report

- Overwrite `gap_report_output_path` entirely
- Return a short summary to the caller (counts and file path)

## Halting rules

- Halt if either source file is missing or unparseable
- Halt if both sources are empty (nothing to reconcile)
- Do NOT guess at authorising decisions when they are not linked. missing is missing
- Do NOT preserve hand edits in the output file. it is a projection
- Do NOT take any action to close gaps yourself. your job is to report them, the governance ritual acts on them

## Related files

- `method/intent-readiness-separation.md`: the principle
- `templates/lifecycle-state-machine.md`: the state definitions
- `prompts/lifecycle-state-tracker.md`: writes the tracker
- `prompts/readiness-projector.md`: produces the "available now" view (a simpler projection than this one)
- `templates/forcing-function-registry.md`: the governance ritual that reviews the gap report