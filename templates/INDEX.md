---
name: Templates Index
description: Index of the artefact templates in the Koine-OS pack; frontmatter schema, append-only logs, archive headers, plan folders, instance-shape templates, and skill-construction scaffolds
type: index
tags:
  - type/index
  - project/koine-os
aliases:
  - Templates Index
---

# Templates

Artefact templates referenced by the method documents and the generator prompts. Each template carries a frontmatter schema and a section structure; the body is the practitioner's content.

## Cross-cutting templates

Used across every instance regardless of stage or skill.

- [frontmatter.md](frontmatter.md), the canonical frontmatter schema for any artefact in an instance (name, description, type, tags, aliases, related, status, dates)
- [daily-log.md](daily-log.md), the daily log file shape (append-only flight recorder)
- [archive-header.md](archive-header.md), the provenance header prepended to archived files (archive-not-delete discipline)
- [plans-folder-convention.md](plans-folder-convention.md), the nine-section plan-file shape and folder layout for the Koine Loop audit trail
- [capability-doc.md](capability-doc.md), the six-part content contract for a durable capability doc projected at close-out (Discipline 12)

## Instance-shape templates

Filled in once per instance during Stage 3.

- [org-context.md](org-context.md), the per-instance org-context declaration (team, neighbouring teams, governance forums, systems of record)
- [context-hierarchy.md](context-hierarchy.md), the Stage 3 context-layout template (root context plus nested areas with `applyTo:` globs)
- [forcing-function-registry.md](forcing-function-registry.md), the registry of an instance's named forcing functions

## Stage outputs

Templates for the per-stage artefacts produced by the method.

- [artefact-map.md](artefact-map.md), the Stage 1 artefact-map output template (recurring artefacts, producer, consumer, cadence, tacit-knowledge holder)
- [skill-candidate.md](skill-candidate.md), the Stage 2 skill-candidate description template (damage-on-loss rank, owner, generator, reviewer)
- [lifecycle-state-machine.md](lifecycle-state-machine.md), the lifecycle state machine template for any tracked artefact class

## Subdirectory templates

Folder templates that ship as a small bundle.

- [skill-template/](skill-template/), the six-file skill construction pattern (generator, reviewer, artefact template, two adapter wrappers, worked example). See [skill-template/README.md](skill-template/README.md).
- [registers-scaffold/](registers-scaffold/), the findability-by-register convention scaffold. Required when the instance adopts the optional findability-by-register principle. See [registers-scaffold/README.md](registers-scaffold/README.md).

## Where to next

- The method documents that reference these templates live in [../method/](../method/), indexed at [../method/INDEX.md](../method/INDEX.md).
- The generators that consume or produce these templates live in [../prompts/](../prompts/) and [../prompts/reviewers/](../prompts/reviewers/).
