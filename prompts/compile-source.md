---
name: Compile Source
description: Reference implementation of Discipline 9 (Sources Inbox). Reads raw material from an instance's sources inbox, proposes refined artefacts with provenance, registers them in the nearest INDEX, and archives the source on apply. Runtime-neutral; instance and runtime adapters resolve concrete paths.
type: prompt
tags:
  - type/prompt
  - project/koine-os
  - discipline/9-sources-inbox
  - generator
aliases:
  - Compile Source
  - Sources Inbox Compiler
  - Discipline 9 Reference Skill
---

# Compile Source

This skill is the default reference implementation of Discipline 9. The convention in `method/knowledge-discipline.md` also allows an instance to carry the discipline through a meeting ritual. Both paths satisfy the discipline. The skill makes the compile step mechanical and auditable; the ritual makes it human and team-shaped. An instance picks the path that fits its forcing function and team rhythm.

## Specification

### Inputs

Resolve required inputs from the invocation, the active plan and the authorised sources they identify. If a required fact remains missing or conflicts, hold its dependent step and ask for that fact. Never invent an answer.

- **`sources_root`:** the path to the instance's sources inbox, the folder where raw material accumulates awaiting compile (Discipline 9). Typical value: `sources/` at the instance root.
- **`index_resolution`:** how the compiled-artefact INDEX is located. One of `root` (a single root `INDEX.md` at the instance root), `nearest` (walk up from the destination file to the closest `INDEX.md`, per Discipline 6), or `register-convention` (the destination is a register, and entries are governed by `<destination>/CONVENTION.md`).
- **`archive_root`:** the path under which compiled sources are moved on apply, with provenance preserved (Discipline 2). Typical value: `archive/sources/` at the instance root.
- **`destination_taxonomy`:** an enumerated list of valid refined-artefact homes for this instance, with one-line guidance per home. Example for a vault instance: `concepts/` for domain references, `research/` for findings, `learnings/` for transferable lessons, `projects/<name>/` for project-specific knowledge, `architecture/` for system patterns. Example for a team instance: `registers/customer-feedback/`, `registers/decisions/`, `learnings/`. The taxonomy is an instance input; the spec does not enumerate it.
- **`provenance_format`:** the format string for the backlink the compiled artefact must carry. Default: `Source: [{relative_path}]({relative_path})`. Instances may declare a richer format that includes capture date or original author.

Optional, with named defaults.

- **`input_formats_accepted`:** the file extensions the skill accepts as valid raw material. Default: `.md` only. Instances that ingest office, pdf, or html declare a converter as part of their ingestion convention; the converter runs before this skill, not inside it.
- **`commit_policy`:** one of `per-proposal` (commit after each apply), `batch` (commit once after all proposals applied), or `none` (the runtime adapter handles commits). Default: `per-proposal`.
- **`delta_notation_required`:** boolean. If true, commit messages must follow Discipline 3 ADDED/MODIFIED/REMOVED notation. Default: true.
- **`previous_compile_log`:** path to a previous compile run's record, so this run does not re-propose sources already lifted in a prior session that did not complete archive.

### Transformation

Compile is the lift step. Raw material in `sources_root` is read, signal is extracted and structured into a refined artefact under one of the homes named in `destination_taxonomy`, and the source is archived with provenance preserved on both sides. The compiled artefact carries the structured signal in a form fit for the destination's home; the archived source still carries the full raw material in the form it was captured, available for any future verification or re-lift.

Transformation steps:

1. Enumerate eligible material in `sources_root` using `input_formats_accepted`. Check existing coverage per concept.
2. Reconcile prior outputs, pending decisions, archive moves and links as described in Step 2 before reporting that nothing remains.
3. For each uncompiled source, read it in full. Identify the distinct concepts it contains. A source with multiple distinct concepts produces multiple proposals.
4. For each concept, determine the destination per `destination_taxonomy`. If the concept is already substantially covered by an existing refined artefact (SSOT, Discipline 1), propose a skip and name the covering file. The skip is itself an outcome, not a failure.
5. For each non-skip proposal, draft the compiled artefact. The artefact carries valid frontmatter (Discipline 4), the provenance backlink in the format declared by `provenance_format`, and is structured for the destination's home (concept article, learning entry, register entry, etc.).
6. Present proposals together. Reuse explicit approval for unchanged proposals. Obtain approval before applying new or changed ones.
7. Apply approved proposals and register their outputs. Use the archive decision in Step 7. A rejected draft returned for revision remains pending. Never apply rejected content.
8. After all approved proposals are applied, report what was compiled, what was skipped, and what remains in the inbox (if any).

### Output shape

Keep these results in the existing work record and destination files.

1. **Refined artefacts** under one of the homes in `destination_taxonomy`. Each carries frontmatter (`name`, `description`, `type`, plus instance-specific fields), the compiled body, and the provenance backlink.
2. **INDEX registrations** per `index_resolution`. For `root`, an entry appended to the root INDEX. For `nearest`, an entry appended to the closest `INDEX.md` walking up from the destination. For `register-convention`, the entry shape is governed by `<destination>/CONVENTION.md`.
3. **Archived sources** under `archive_root`, with relative subpath preserved and a provenance header added if not already present (`archived: <YYYY-MM-DD>`, `archived-by: compile-source`, `lifted-to: <destination_path>`).

4. **Resumption evidence** in the existing plan, review, commit record or compile log. Record the source, concept, decision, output, applied state and outstanding work. On resumption use that evidence and the actual files even if no separate log was supplied.

### Verification criteria

These are the checks the paired reviewer runs against any compile-source invocation. Reaching all of them is the success bar.

1. Every source in the proposed set is currently in `sources_root` and has an accepted extension; no source is read from elsewhere.
2. Check the INDEX and prior outputs per concept. A prior reference is evidence to examine. It does not establish that the entire source has been processed.
3. Each proposal names its destination, action (`create` or `amend`), and the covering file (if `skip`); no proposal is ambiguous.
4. Each compiled artefact carries valid frontmatter (Discipline 4) and the provenance backlink in the declared format.
5. No existing refined artefact is overwritten silently; amendments are proposed as additions.
6. Each fully processed source has moved to `archive_root` with its relative subpath preserved. Sources with pending decisions remain intact.
7. After apply, every approved compiled artefact is registered in the INDEX per `index_resolution`.
8. Multi-concept sources produced multiple proposals where applicable; concepts were not flattened into one entry.
9. Skip proposals name the covering file and the reason; SSOT was respected, not bypassed.
10. The compile-do-not-transcribe rule held: structured signal in the artefact, raw noise left in the archived source.

## Execution steps

### Step 1: Resolve inputs

- Resolve each required input from authorised sources. Continue work independent of any missing input.
- Resolve `sources_root`, `archive_root`, and the homes in `destination_taxonomy` to absolute paths.
- Confirm the INDEX target per `index_resolution` is present and writable.

### Step 2: Enumerate the inbox

- Walk `sources_root` recursively. Filter by `input_formats_accepted`. Exclude `README.md` and any file declared by the instance as inbox-meta rather than raw material.
- For each candidate, compare the source with the INDEX, destination contents and any previous compile log. Exclude concepts already covered. Respect a recorded final rejection of the same proposal. Reopen it only on new evidence or an explicit request. A redraft request remains outstanding. Resume any unfinished archive or link repair within scope.
- If nothing remains, report what was already covered and the actual inbox state.

### Step 3: Read and split

- For each candidate source, read it in full.
- Identify the distinct concepts. A concept is a self-contained unit that earns its own destination. A single source can carry multiple concepts; do not flatten.

### Step 4: Determine destinations and SSOT-check

- For each concept, select the destination from `destination_taxonomy`. If multiple destinations are plausible, name them and ask; do not guess.
- For each concept-destination pair, check whether an existing refined artefact already substantially covers the concept. If yes, mark the concept as `skip` and name the covering file.

### Step 5: Draft compiled artefacts

For each non-skip concept:

- Draft the compiled artefact for the chosen destination's shape. A concept article looks different from a register entry; match the destination's `CONVENTION.md` or template if one exists.
- Carry valid frontmatter per Discipline 4. The minimum is `name`, `description`, `type`; instances may require more.
- Carry the provenance backlink in the format declared by `provenance_format`.
- Compile, do not transcribe. The compiled artefact carries structured signal in the shape the destination expects; the archived source still carries the full raw material so anyone can verify or re-lift later.

### Step 6: Present proposals together

- Present every proposal in one block, formatted so the human (or downstream reviewer agent) can scan source, destination, action, and proposed content per proposal.
- Apply only proposals explicitly approved under Discipline 9. Reuse approval for the same source, destination, action and content. Hold new or changed proposals for review. Permission to draft alone never authorises a write.

### Step 7: Apply approved proposals

For each approved proposal:

1. For a confirmed skip, record its reason and covering file without creating an artefact. Otherwise write only the approved content. Preserve existing content on amendments.
2. Register each new artefact in the INDEX per `index_resolution`. Do not duplicate existing entries.
3. Keep a source with any outstanding decision or redraft in the inbox. Approval of all proposals for a source includes the declared archive move unless the decision explicitly excludes it. For mixed decisions follow the recorded disposition. After verifying the approved outputs and index entries, perform the covered move once and update the links. If all proposals were rejected, retain the source unless its authorised disposition specifically calls for archiving. For that disposition record the reason in place of a destination. Preserve the raw material and relative subpath. Record progress before resuming to avoid duplicates.
4. Commit per `commit_policy` and `delta_notation_required`. If `delta_notation_required` is true, the commit message uses the form `ADDED: <path> (<one-line reason>)` or the equivalent for `MODIFIED`/`REMOVED`.

### Step 8: Report and continue within scope

- Report what was compiled (count and paths), what was skipped (count and covering files), what was left in the inbox (count, with a one-line reason per file if the reason is anything other than the run was bounded).
- Continue remaining authorised batches. For a deliberately bounded request, report the boundary and preserve the resumption record.

## Unresolved requirements

Resolve missing references and repair routine setup within scope. Hold only the affected operation while a required fact or permission is missing. Continue independent approved proposals.
- A missing inbox is a configuration problem. Check the configured path and restore access where authorised. Report any unresolved loss. Never create an empty directory to claim that no material exists.
- Verify archive access before moving material. Never discard an original to work around a failed move.
- Ask about a destination only when its selection remains ambiguous. Never guess.
- Identify each pending decision. Never apply an unapproved proposal or report unresolved work as complete.
- An amendment requires an approved `amend` proposal. Never silently overwrite a refined artefact.
- Require a covering file and substantive reason for a `skip` decision.
- Report any direct reliance on raw material in place of a required refined artefact. Hold dependent use until the violation is resolved. Never conceal it by silently changing the source.

## Related files

- `method/knowledge-discipline.md`: Discipline 9 declaration. The skill enacts the discipline; the discipline names the convention.
- `sources/README.md`: instance-side convention spec. The skill operates against this shape.
- `prompts/reviewers/compile-source-reviewer.md`: paired Tier 2 reviewer that audits any compile-source invocation against the verification criteria above.
- `prompts/reviewers/knowledge-discipline-reviewer.md`: Tier 1 reviewer that audits the instance against all twelve disciplines, including Discipline 9 as a whole.
- `prompts/reviewers/runtime-neutrality-reviewer.md`: Tier 1 reviewer that confirms this spec runs across runtimes without modification; runtime-specific bindings live only in adapter wrappers.
- `templates/plans-folder-convention.md`: every compile-source run produced through the Koine Loop lands in a plan folder under `plans/YYYY-MM-DD-<topic>/`.
- `archive/CONVENTION.md`: the archive convention the source archive step conforms to.
