# <Register Class> Register Convention

## Entry format

Each entry is a markdown file named `YYYY-MM-DD-<slug>.md`. Required frontmatter:

```yaml
---
name: <short title>
description: <one-line summary>
type: <artefact type matching the producing skill>
date: YYYY-MM-DD
<additional fields specific to this register class>
status: <enum of valid states>
related-artefacts:
  - <links to systems of record: Jira keys, Confluence URLs, ServiceNow IDs>
---
```

## Index format

`index.md` lists entries newest first, or grouped by status. One line per entry:

```markdown
- [YYYY-MM-DD slug](YYYY-MM-DD-slug.md), short title, status
```

## Rules

- One artefact per entry. Do not bundle.
- Link to the system-of-record artefact where the wider context lives. The register entry is the index, not the full record.
- When an entry is superseded, update both entries' frontmatter (`supersedes` and `superseded-by` if your schema supports it). Do not delete.
- Promote new entries via the producing skill's workflow; do not write entries by hand outside the workflow.

## Class-specific notes

<Pack-builder fills in: the registry class's specific schema, status enum, supersession behaviour, and any cross-register references.>
