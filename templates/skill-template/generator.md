---
name: <Skill Name>
description: <one-line summary of what this skill produces>
type: prompt
tags:
  - type/prompt
  - generator
  - tier/2
  - skill/<skill-name>
aliases:
  - <Skill Name> Generator
---

# <Skill Name>

## Specification

### Why this skill exists

<Two to four sentences. The pain this skill addresses, and the gap it fills relative to the pack's other skills. Avoid marketing language. Be specific about the audience reality that forced the skill into the pack.>

### Inputs

- **`<input_name>`:** <description, with constraints>
- **`<input_name>`:** <description, with constraints>
- **`template_file`:** `templates/<skill-name>.md`
- **`org_context_file`:** `org-context.md` (only if the pack adopts org-neutrality)

### Transformation

1. <Numbered step describing what the generator does, in order>
2. <Each step concrete enough that a reader can predict the output>
3. <Validation steps named explicitly, with halt conditions>
4. <Output-writing step naming the destination path>

### Output shape

<Description of the artefact: what it is, what file it lives in, what frontmatter it carries, what register (if any) it feeds.>

### Verification criteria (what the reviewer will check)

1. <Numbered, testable, mapped to the reviewer's check sections>
2. ...

## Halting rules

- Halt if <named condition>
- Halt if <named condition>
- Do not <named anti-pattern>

## Related files

- `templates/<skill-name>.md`
- `prompts/reviewers/<skill-name>-reviewer.md`
- <other related files>
