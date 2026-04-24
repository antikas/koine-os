---
applyTo: patterns/**
description: Context loaded when editing files under patterns/. Covers promotion criteria, pattern ADR shape, migration conventions, and the reference-implementation pairing rule.
---

# patterns/ nested context

Loads when the active file is under `patterns/`.

## What lives here

- `catalogue.md`, the blessed pattern index. One line per pattern with its status, reference implementation pointer, and blessing ADR reference.
- `candidates/`, proposed patterns awaiting promotion. Each candidate has a short description, the instantiations observed so far, and the author.
- `<pattern-name>/`, one folder per blessed pattern. Contains the ADR, the migration guide, and a pointer to the reference implementation.
- `archive/`, demoted or superseded patterns with provenance headers.

## Promotion criteria

A candidate is eligible for blessing when **all** of the following hold:

1. **Three or more independent instantiations** exist in the team's work. "Independent" means not copy-paste: at least three distinct contexts where the pattern solved the problem.
2. **A reference implementation exists** under [reference-implementations/](../reference-implementations/). Blessing without an implementation is forbidden.
3. **A migration guide is written** for any prior uses that predate the blessing. If no prior uses exist, the guide says so explicitly.
4. **An ADR is drafted** and has passed through the Koine Loop (plan → draft → reviewers → revised → clean).

A candidate missing any of the four is returned to candidate status, not blessed. The `bless-pattern` skill's reviewer enforces this.

## Pattern ADR shape

Every blessing ADR has:

- Title (the pattern name).
- Status (`Proposed`, `Accepted`, `Superseded by <pattern>`, `Demoted`).
- Context (the problem the pattern addresses).
- The pattern (the actual shape, with code snippets where applicable).
- The three-plus instantiations (cited, with file pointers).
- The reference implementation pointer.
- Migration path for prior uses.
- Consequences (what else changes once this pattern is blessed).

## Migration conventions

When a pattern is blessed, any prior instantiations that do not follow the blessed shape are either:

- **Migrated** to the blessed shape, tracked in the migration guide.
- **Grandfathered** with an explicit decision in the ADR and a note in the readiness tracker.

Silent non-migration is forbidden. The pattern reviewer flags any pre-blessing instantiation that is neither migrated nor grandfathered.

## Reference-implementation pairing rule

Every blessed pattern has exactly one reference implementation folder. The folder name matches the pattern name. If the pattern evolves, the reference implementation evolves with it under the same folder (git history preserves the evolution).

If the reference implementation is demoted, archived, or otherwise loses currency, the pattern's status moves to `Demoted` and the ADR is updated.

## Owner

Priya Raman owns the pattern catalogue. Aria Okonkwo approves ADRs. Tomasz Weiss and Callum Diaz contribute reference implementations.
