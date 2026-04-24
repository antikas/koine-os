---
name: Copilot Nested Instructions Template
description: Template for .github/instructions/<area>.instructions.md files that load conditionally via applyTo globs, Copilot's equivalent of nested CLAUDE.md
type: template
tags:
  - type/template
  - project/koine-os
  - runtime/copilot
aliases:
  - Instructions File Template
  - applyTo Template
---

<!--
THIS FILE IS A TEMPLATE. Copy to .github/instructions/<area>.instructions.md in your instance and fill in the placeholders.

This file loads automatically whenever the user is working on a file that matches the applyTo: glob in the frontmatter. Keep it scoped, do not put universal content here (that belongs in copilot-instructions.md at the root) and do not put content that belongs in a different area (create a separate instructions file for that area).

Progressive context loading is the point. A new agent session should load only the instructions relevant to the current task, not the whole team's context at once.
-->

---
applyTo: "<PATH PATTERN, e.g., customers/**/*.md, metrics/**, features/v2/*>"
---

# <AREA NAME>

## What this area is

<ONE PARAGRAPH on the purpose of this area. What work lives here? Why does it exist as its own area?>

## Owner

**Owner:** <NAMED PERSON, not a role>
**Backup:** <NAMED PERSON>

## Key artefacts

- `<path/to/canonical-artefact.md>`: <one-line description>
- `<path/to/another.md>`: <one-line description>- <KEEP THIS LIST TO THE HIGH-SIGNAL ARTEFACTS. Do not list every file in the area.>

## Decision records

- <POINTER TO THE AREA'S ADR LOG OR EQUIVALENT. typically a folder path>- <DO NOT DUPLICATE ADR CONTENT HERE. Point at the log.>

## Specific context an agent needs when working in this area

<THE NON-OBVIOUS THINGS. What would a new team member need to know that is not visible from the files themselves? What are the gotchas? What are the naming conventions specific to this area? What external systems does this area integrate with?>

<KEEP THIS SECTION TIGHT. Three to five bullet points, not three to five paragraphs.>

## Related areas

- `instructions/<another-area>.instructions.md`: <one-line on the relationship>
- `instructions/<another-area>.instructions.md`: <one-line on the relationship>

## What NOT to put in this file

- Detailed file-by-file commentary (files have their own context; do not mirror)
- Universal team context (belongs in `copilot-instructions.md`)
- Current task status (belongs in `status/dashboard.md`)
- Historical narrative (belongs in the team's decision log or learnings folder)

This file stays scoped to one area by design. If content belongs to multiple areas, that is a sign you need to split the area into two.
