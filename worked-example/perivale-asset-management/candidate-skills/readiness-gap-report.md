---
name: readiness-gap-report (skill candidate)
description: Produce the intent-readiness gap report. Cross-reference the decision log against the readiness tracker, classify gaps, surface what needs governance action.
type: skill-candidate
tags:
  - type/skill-candidate
  - project/koine-os
  - worked-example
  - stage/3
---

# Skill: readiness-gap-report

## Summary

Produce the gap report that drives the monthly platform governance meeting. Cross-references the decision log (intent) against the readiness tracker (operational state), classifies the gaps into four named categories, and flags the ones that need meeting-level attention.

The report is a **projection**, not a source. Hand-editing the report is forbidden; changes flow back to the decision log or the readiness tracker.

## Generator specification

### Inputs

- **`decision_log`:** [../governance/decision-log.md](../governance/decision-log.md).
- **`readiness_tracker`:** [../governance/readiness-tracker.md](../governance/readiness-tracker.md).
- **`previous_report`** (optional): the last month's gap report, so the skill can flag which gaps are new, persisting, or resolved since the last run.
- **`lifecycle_state_machine`:** the generic state machine from [koine-os/method/intent-readiness-separation.md](../../../method/intent-readiness-separation.md), used as the canonical shape of legal states and transitions.

### Transformation

The generator:

1. Enumerates every entity in the decision log (data products, patterns, technologies, policies).
2. For each entity, looks up the matching readiness tracker entry and the current state.
3. Classifies the gap, if any:
   - **Decided-not-available:** entity is `Committed` or earlier in decision, but readiness state is below `Available`.
   - **Available-not-decided:** readiness state is `Available` or `In-Use`, but no authorising decision exists in the log.
   - **Retirement-decided-still-in-use:** decision is `Superseded` or `Deprecated`, but readiness state is still `In-Use`.
   - **Sunset-without-target:** decision is `Sunset-Announced` with no replacement target named.
4. Cross-references the previous report (if provided) and marks each gap as New, Persisting, or Resolved.
5. Writes the report to `plans/YYYY-MM-DD-gap-report-<N>/draft-v${N}.md`.

### Output shape

A markdown file with:

- **Report window:** the date range, and the governance meeting date it feeds into.
- **Four gap categories:** each with a table listing the affected entity, the decision log reference, the readiness tracker reference, and the status (New, Persisting, Resolved).
- **Priorities:** a short list of the top three to five gaps that need meeting-level action this month, with named owners proposed for each.
- **Evidence pointers:** links into `governance/evidence/` for every state transition claim.

### Verification criteria

The paired reviewer checks:

1. Every entity in the decision log appears in the report, either in a gap category or explicitly declared gap-free.
2. Every gap entry has both a decision log reference and a readiness tracker reference.
3. Every Priority item has a proposed named owner, not a role.
4. Evidence pointers resolve (no broken links into `governance/evidence/`).
5. The report does not introduce any state claim that is not already backed by an entry in the readiness tracker (the report is a projection; claims originate in the tracker).
6. The report is not hand-edited since the last run (compare against the readiness tracker's last-modified timestamps; flag any report content that postdates the tracker's own entries).

## Paired reviewer

The paired reviewers are `method-reviewer` plus a lab-local `gap-report-reviewer` applying the six criteria above.

## Invocation pattern

```
/koine-plan-first
Task: produce the gap report for the <YYYY-MM> governance meeting
Generator: readiness-gap-report
Inputs:
  - decision_log: governance/decision-log.md
  - readiness_tracker: governance/readiness-tracker.md
  - previous_report: governance/gap-reports/<YYYY-MM-prev>.md
  - lifecycle_state_machine: koine-os/method/intent-readiness-separation.md
Reviewers: method-reviewer, gap-report-reviewer
Output: governance/gap-reports/<YYYY-MM>.md (after promotion)
```

## Owner

- **Skill owner:** Priya Raman.
- **Deputy:** Aria Okonkwo.

## Notes

- The skill is the load-bearing capture of Priya's highest bus-factor risk (the artefact map flags this). Running it as a skill rather than as Priya's private practice is the whole reason it is in the MVO.
- The previous-report input is recommended for any run after the first. The first run has no predecessor and does not cross-reference.
- Gap-report output drives the agenda of the monthly platform governance meeting. The meeting reviews the Priorities section and disposes of each item (migrate, accept, escalate).
