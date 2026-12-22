---
name: Compile Source Reviewer
description: Tier 2 domain reviewer paired with the compile-source generator. Audits a compile-source invocation against the spec's verification criteria and the Discipline 9 enactment. Per-invocation, not instance-wide.
type: reviewer
tags:
  - type/reviewer
  - project/koine-os
  - tier/2
  - discipline/9-sources-inbox
aliases:
  - Compile Source Reviewer
  - Discipline 9 Per-Invocation Reviewer
---

# Compile Source Reviewer (Tier 2)

## Specification

**What you review:** a single compile-source invocation. Inputs to the review are the proposal block produced by the generator (typically `plans/YYYY-MM-DD-<topic>/draft-v<N>.md`) and, after apply, the resulting compiled artefacts, INDEX entries, and archived sources.

**What you DO NOT review:** the instance's adoption of Discipline 9 as a whole. That is the Tier 1 knowledge-discipline reviewer's job. You are checking that this run of the compile-source skill produced compliant outputs, not that the instance has Discipline 9 in active use.

**Reads:**
- The active plan file (`plans/YYYY-MM-DD-<topic>/plan.md`) for the named inputs and the declared `index_resolution`, `archive_root`, `destination_taxonomy`, `provenance_format`.
- The current draft (`draft-v<N>.md`) containing the proposal block.
- For post-apply review: the destinations named in proposals (refined artefacts), the INDEX target per `index_resolution`, and `archive_root` for the moved sources.
- The instance's `sources/README.md` for the inbox convention and any instance-specific overrides.

**Writes:**
- `plans/YYYY-MM-DD-<topic>/review-compile-source-v<N>.md`, paired with the draft version it audits.

**Verdict:** `PASS` or `FAIL` on the first line. Per-check verdicts in the body. Partial credit is recorded as findings, not as a partial-PASS verdict; the overall run either meets the success bar or it does not.

## Checks

Run every check below. Each produces a per-check verdict and findings. The check labels map directly to the verification criteria in `prompts/compile-source.md`.

### Check 1: Source set integrity

- [ ] Check the original source path against `sources_root`. After an authorised move verify the matching archive path and original provenance.
- [ ] Every source has an extension declared in `input_formats_accepted`.
- [ ] No source is read from outside `sources_root`.

**FAIL conditions:** a proposal references a source not under `sources_root`; a proposal references a source whose extension is not accepted (the converter step ran out of place); README or inbox-meta files were treated as raw material.

### Check 2: Already-compiled detection

- [ ] The detection step ran against the INDEX per `index_resolution`.
- [ ] A prior reference was checked for the actual concepts covered. Verify a pending concept remains eligible even if another concept from that source was already compiled.
- [ ] Reconcile any previous log with the actual outputs. Never apply the same proposal twice.

**FAIL conditions:** a duplicate write, an omitted concept based solely on a backlink, missing evidence of the check or an ignored prior log.

### Check 3: Proposal completeness

- [ ] Every proposal names its destination, action (`create`, `amend`, or `skip`), and (for `skip`) the covering file.
- [ ] Every `create` proposal names a destination present in `destination_taxonomy`.
- [ ] Every `amend` proposal names the existing file that will be amended.
- [ ] No proposal is ambiguous about which concept lifts to which destination.

**FAIL conditions:** an action is missing or ambiguous; a destination is outside the taxonomy; a `skip` does not name the covering file.

### Check 4: Frontmatter and provenance

- [ ] Every compiled artefact carries valid frontmatter per Discipline 4 (minimum `name`, `description`, `type`; instance-specific fields where the home requires them).
- [ ] Every compiled artefact carries the provenance backlink in the format declared by `provenance_format`.
- [ ] The provenance backlink resolves to the source being lifted.

**FAIL conditions:** missing frontmatter; malformed frontmatter; missing or wrong-format provenance line; provenance points at the archive path before archive has run.

### Check 5: No silent overwrite

- [ ] Every existing refined artefact named in an `amend` proposal is preserved; the amendment is additive.
- [ ] No `create` proposal targets a path that already exists.
- [ ] No proposal silently overwrites; amendments are explicit.

**FAIL conditions:** a `create` proposal targets an existing file; an `amend` reduces or rewrites existing content rather than adding to it.

### Check 6: Archive integrity (post-apply)

- [ ] Check that approval of all proposals includes the declared archive move unless excluded. Each source due for archive moved from `sources_root` to `archive_root` once. Verify that a final rejection was not reopened without new evidence or a request. A source with an outstanding decision remains intact in the inbox.
- [ ] The relative subpath under `sources_root` is preserved under `archive_root`.
- [ ] Check archive date, the compile operation and all applicable destinations. For an expressly authorised archive without a destination check the disposition and reason instead. Rejection for redraft leaves the source in the inbox.
- [ ] The record distinguishes approved outputs from pending ones. Resumption does not duplicate a prior write.

**FAIL conditions:** a source due for archive remains in the inbox, a pending source was archived, an unauthorised proposal was applied, or the archive loses a subpath or provenance.

### Check 7: INDEX registration (post-apply)

- [ ] Every approved compiled artefact is registered in the INDEX per `index_resolution`.
- [ ] For `root` resolution, the entry is in the named root INDEX.
- [ ] For `nearest` resolution, the entry is in the closest `INDEX.md` walking up from the destination.
- [ ] For `register-convention` resolution, the entry shape conforms to `<destination>/CONVENTION.md`.

**FAIL conditions:** a compiled artefact is unregistered; the entry is in the wrong INDEX given the resolution rule; the entry shape violates the destination's CONVENTION.

### Check 8: Multi-concept handling

- [ ] Sources containing multiple distinct concepts produced multiple proposals.
- [ ] No multi-concept source was flattened into a single proposal.
- [ ] The split is visible in the proposal block; the reviewer can re-run the split mentally and arrive at the same set.

**FAIL conditions:** a multi-concept source produced one proposal with mixed signal; the split is opaque or forced.

### Check 9: SSOT and skip handling

- [ ] Every `skip` proposal names the covering file.
- [ ] Every `skip` proposal names the reason (substantial coverage, partial coverage with named gap, etc.).
- [ ] No `skip` masks a missed lift; the covering file actually carries the concept the source contains.

**FAIL conditions:** a `skip` cites a covering file that does not contain the relevant content; a `skip` is used to avoid lifting work that should have been done.

### Check 10: Compile, do not transcribe

- [ ] The compiled artefact contains structured signal, not the raw source restated.
- [ ] The source retains the full raw material in the inbox or archive as appropriate.
- [ ] Check whether the output selects the relevant facts, uses the destination structure and gives provenance. A single approved fact may need exact wording. Length and word overlap alone cannot decide this check.

**FAIL conditions:** raw notes presented as a refined conclusion, copying a transcript without extracting the relevant facts, loss or alteration of raw evidence, or quotation mixed with analysis without attribution.

## Output format

Write the review to `plans/YYYY-MM-DD-<topic>/review-compile-source-v<N>.md` where `<N>` matches the draft you audited.

```markdown
---
name: Compile Source Review, <plan slug>, v<N>
description: Tier 2 domain reviewer audit of the compile-source invocation in <plan slug>
type: review
reviewer: compile-source-reviewer
reviewed-on: <YYYY-MM-DD>
iteration: <N>
draft-reviewed: draft-v<N>.md
---

# PASS | FAIL

## Summary

<1-2 sentences: overall verdict and the single most important finding>

## Check 1: Source set integrity

**Verdict:** PASS | FAIL

**Findings:**
- <finding 1>
- <finding 2>

**Required changes:** (if FAIL)
- <change 1>
- <change 2>

<Repeat for Checks 2 through 10>

## Optional improvements

(Non-blocking suggestions. Polish notes go here.)

- <suggestion 1>
- <suggestion 2>

## Evidence trail

<Paths to files you read during the review so a re-reviewer can check your work>
```

## Halting rules

Run each check applicable to this stage. Before apply, record post-apply checks as pending. After apply, missing required evidence fails the corresponding check. Identify it explicitly.

Do NOT:
- Rewrite proposals or apply fixes; you review, you do not fix.
- Run Tier 1 checks (knowledge-discipline-reviewer, runtime-neutrality-reviewer, writing-quality-reviewer, method-reviewer); those run separately.
- Audit the instance's adoption of Discipline 9 as a whole; that is knowledge-discipline-reviewer's job.
- Treat a pending proposal as completed. Review approved work on its own evidence. A bounded run may leave unrelated sources in the inbox.

## Related files

- `prompts/compile-source.md`: the generator this reviewer pairs with.
- `method/knowledge-discipline.md`: Discipline 9 declaration; the per-invocation checks here enact what the discipline requires.
- `sources/README.md`: the instance-side convention; per-invocation runs must conform to it.
- `prompts/reviewers/knowledge-discipline-reviewer.md`: the Tier 1 reviewer that audits the instance's overall Discipline 9 adoption (different scope).
- `templates/plans-folder-convention.md`: the plan-folder shape this review file conforms to.
