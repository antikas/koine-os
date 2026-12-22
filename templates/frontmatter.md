---
name: Frontmatter Template
description: The required YAML frontmatter shape for every file in a Koine-OS instance, fields, tag conventions, alias conventions
type: template
tags:
  - type/template
  - project/koine-os
  - discipline/frontmatter
aliases:
  - Frontmatter Shape
  - YAML Frontmatter Convention
---

# Frontmatter Template

## The rule

Koine-OS discipline 4 is **frontmatter required**. Every knowledge file in an instance has YAML frontmatter with at minimum these fields:

```yaml
---
name: <Canonical Name>
description: <One-line description used for indices, navigation, and tag searches>
type: <file type from the type list below>
tags:
  - <tag 1>
  - <tag 2>

aliases:
  - <Alternative names this file might be searched by>

---
```

Domain-specific fields are added as needed per instance. The five fields above are the minimum.

## Field definitions

### `name` (required)

The canonical title of the file, as it should appear in indices and navigation. Usually matches the H1 of the file but can differ if the H1 is contextual.

### `description` (required)

One line. Explains what the file is *for*, not what it contains. This field is used by indices, tag searches, and AI agents loading context, it must be useful in isolation.

**Bad:** `description: Thoughts on databases`
**Good:** `description: Firestore vs PowerSync+Postgres decision for the mobile sync layer, rationale, trade-offs, current state`

### `type` (required)

Controlled vocabulary. Typical values:

| Type | Purpose |
|------|---------|
| `project` | Project status, focus, or context file |
| `method` | Method document (stages, disciplines, principles) |
| `template` | Template used by generators or manually |
| `pack` | Top-level pack README or index |
| `adapter` | Runtime adapter documentation |
| `index` | An INDEX.md file that maps a folder's contents |
| `status` | Dashboard or status file |
| `learning` | Cross-cutting learning extracted from work |
| `concept` | Synthesised concept article |
| `source` | Raw source material in sources/ |
| `reference` | Reference material (e.g. external system info) |
| `plan` | Plan file under plans/ |
| `review` | Reviewer critique under plans/ |
| `setup` | Infrastructure or vault setup doc |
| `memory` | Persistent memory file |

Instances can add types for domain-specific file categories.

### `tags` (required, list)

Tags group related files across the instance. Conventions:

- `type/<type>`: matches the `type` field (e.g. `type/method`, `type/template`)
- `project/<project-name>`: which project this file belongs to
- `domain/<domain>`: subject domain (e.g. `domain/ai-workflow`, `domain/knowledge-management`)
- `scope/<scope>`: scope of applicability (e.g. `scope/cross-project`, `scope/vault`)
- `stage/<N>`: for method docs, which stage it relates to
- `runtime/<runtime>`: for adapter content, which runtime
- `discipline/<discipline>`: for files that support a specific knowledge discipline

Keep tags consistent across similar files. A team can add domain-specific tags but should document them in the instance's `tag-vocabulary.md`.

### `aliases` (required, list: may be empty)

Alternative names this file might be searched by. Useful when the canonical `name` is different from how team members refer to the content colloquially.

**Example:**
```yaml
aliases:
  - The Twelve Disciplines
  - Knowledge Discipline
  - Documentation as Infrastructure

```

An empty list is allowed for files where the canonical name is unambiguous:
```yaml
aliases: []
```

## Optional fields

Instances can add optional fields. Common additions:

- `related: <list of related file paths>`: backlinks for navigation
- `status: <draft | review | stable | archived>`: document lifecycle state
- `owner: <person>`: named owner for ownership-and-forcing-function tracking
- `reviewed: <YYYY-MM-DD>`: last reviewed date
- `source_url: <URL>`: for source files, the original external source
- `captured: <YYYY-MM-DD>`: for source files, when the source was captured

## Example frontmatter blocks

### A method document

```yaml
---
name: Stage 3, Minimum Viable OS
description: Ship the smallest useful team OS, three to five skills, not thirty. Every instinct to add more is wrong.
type: method
tags:
  - type/method
  - project/koine-os
  - stage/3

aliases:
  - Minimum Viable OS
  - MVO
  - Stage 3

---
```

### A source file

```yaml
---
tags:
  - type/source
  - domain/ai-workflow
  - topic/team-os

aliases:
  - Stulberg Team OS

related:
  - projects/blog/architecture-as-context.md

source_url: https://www.aakashg.com/hannah-stulberg-podcast/
author: Hannah Stulberg
captured: <YYYY-MM-DD>
captured_by: <agent-name-or-team-member>
status: raw-source
---
```

### A project focus file

```yaml
---
name: Koine-OS Current Focus
description: Volatile state and next actions for the Koine-OS pack build
type: project
tags:
  - type/project
  - project/koine-os
  - scope/cross-project

aliases:
  - Koine-OS Focus

status: active
owner: <owner-name>
---
```

## What the knowledge discipline reviewer checks

- Does every non-trivial file in the instance have frontmatter?
- Are the five required fields present?
- Are `type` values from a known vocabulary?
- Are `tags` consistent with the instance's tag vocabulary?
- Do aliases help discovery or are they perfunctory?

## What this template must not allow

- Files without frontmatter entirely
- `name` fields that restate the file path
- `description` fields longer than one line
- `type` values not in the controlled vocabulary
- `tags` with inconsistent capitalisation or formatting

## Related files

- `method/knowledge-discipline.md`: discipline 4 (frontmatter required)
- `prompts/reviewers/knowledge-discipline-reviewer.md`: the Tier 1 reviewer that audits frontmatter