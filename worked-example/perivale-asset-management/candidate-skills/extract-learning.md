---
name: extract-learning (skill candidate)
description: Stage 5 skill. Scan the last four weeks of plans and learnings for generic patterns that should lift to the Koine-OS core. Classify as generic, domain-specific, or team-specific.
type: skill-candidate
tags:
  - type/skill-candidate
  - project/koine-os
  - worked-example
  - stage/3
  - stage/5
---

# Skill: extract-learning

## Summary

The Stage 5 skill. Runs monthly. Scans the lab's `plans/` audit trail and `learnings/` folder for patterns that generalise beyond the lab. Classifies each candidate learning as generic (lift to core), domain-specific (keep in the lab's own learnings, share with similar domains), or team-specific (keep in the lab, annotate with context).

Without this skill, lessons discovered in real work stay trapped in the team that discovered them. With it, the factory improves.

## Generator specification

### Inputs

- **`instance_path`:** the lab's own root (this instance).
- **`core_path`:** the snapshotted pack core under `koine-os/`.
- **`review_window`:** how far back to scan. Default: four weeks, the lab's Stage 5 cadence.
- **`previous_stage_5_report`** (optional): pointer to the last Stage 5 report so this run does not re-lift already-lifted patterns.

### Transformation

The generator:

1. Reads every `plans/YYYY-MM-DD-*/learnings.md` (or equivalent learning entry) inside the review window.
2. Reads every file added to `learnings/` during the window.
3. For each candidate learning, extracts: the claim, the evidence, the context it arose in.
4. Classifies each candidate:
   - **Generic:** would apply to any Koine-OS instance, any domain. Candidate for core promotion.
   - **Domain-specific:** applies to data platform labs and similar domains, but not to (say) legal teams. Stays in the lab; flagged for potential cross-domain-pack promotion later.
   - **Team-specific:** applies only to this lab (for example, a taste call made by a specific team member). Stays in the lab with context annotation.
5. For each **generic** classification, drafts a proposed core change: a new prompt, a new template, a refinement to an existing method doc, a new discipline, or a new reviewer check.
6. Writes the Stage 5 report to `plans/YYYY-MM-DD-stage-5-run-<N>/draft-v${N}.md`.

### Output shape

A markdown file with:

- **Review window:** start date, end date, number of learnings considered.
- **Candidate learnings:** each one with claim, evidence, context, classification, rationale.
- **Proposed core changes:** one per generic candidate, each with: target file in the core, specific edit proposed, supporting evidence from the learnings.
- **Domain-specific learnings:** retained with a note on why they did not lift.
- **Team-specific learnings:** retained with a context annotation.
- **Negative learnings:** patterns the lab tried and abandoned. These are as valuable as positive ones; the core improves by removing things too.

### Verification criteria

The paired reviewer checks:

1. Every candidate learning has a cited source file and commit or plan pointer.
2. Every generic classification comes with a proposed core change that is specific enough to act on.
3. No candidate is misclassified as generic when its evidence is clearly team-specific (the reviewer looks for team names, specific colleague tastes, specific tool versions, and flags these).
4. Negative learnings are present (a Stage 5 run with only positive findings is flagged as a smell).
5. Previously-lifted patterns are not re-lifted (the optional previous report input is cross-referenced).

## Paired reviewer

The paired reviewers are `method-reviewer` plus a lab-local `learning-classification-reviewer` applying the five criteria above.

## Invocation pattern

```
/koine-plan-first
Task: Stage 5 run <N>, review last four weeks
Generator: extract-learning
Inputs:
  - instance_path: .
  - core_path: koine-os/
  - review_window: 4 weeks
  - previous_stage_5_report: plans/YYYY-MM-DD-stage-5-run-<N-1>/final.md
Reviewers: method-reviewer, learning-classification-reviewer
Output: learnings/stage-5-reports/stage-5-run-<N>.md (after promotion)
```

## Owner

- **Skill owner:** Aria Okonkwo.
- **Deputy:** Priya Raman.

## Notes

- The skill produces proposals. The actual core change runs its own Koine Loop against the core, gated by the runtime-neutrality reviewer and the writing-quality reviewer. The Stage 5 report is the input to that loop, not the end state.
- Running Stage 5 is mandatory on the monthly cadence. A Stage 5 run that finds "nothing generic" is fine; skipping Stage 5 is not.
- Learnings that were entered into `learnings/` explicitly marked as "lift candidate" are always picked up; learnings without that marker are scanned heuristically.
