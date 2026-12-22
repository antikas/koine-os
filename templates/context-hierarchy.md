---
name: Context Hierarchy Template
description: Template for the Stage 3 context layout, thin root plus nested scoped context with progressive loading
type: template
tags:
  - type/template
  - project/koine-os
  - stage/3
aliases:
  - Context Hierarchy
  - Context Layout
---

# Context Hierarchy: `<TEAM NAME>`

**Runtime:** `<Claude Code | Codex | Antigravity | Copilot>`
**Produced:** `<YYYY-MM-DD>`
**5-minute navigability test:** `<pending | pass | fail>`

## The principle

Progressive loading. The root context is thin, only what every session needs. Detail loads on demand, scoped to the area the work touches. A fat root kills the context window; scattered small files kill navigation. The balance is a thin root plus nested files scoped by team area.

## Root context

The root context is a runtime-neutral `AGENTS.md` at the repository or instance root, following `method/instruction-inheritance.md`. Each runtime connects to it through a thin pointer:

**Paths:**
- Shared root: `AGENTS.md` at the instance root
- Claude Code: thin `CLAUDE.md` at the instance root importing `@AGENTS.md`
- Codex: reads the project root `AGENTS.md` directly (paired with a session-start hook and global `AGENTS.md` router)
- Antigravity: desktop app plugin `rules/AGENTS.md` or CLI `rules/<rule-file>.md` pointing to the core rules and the nearest project `AGENTS.md`
- Copilot: `.github/copilot-instructions.md` referencing `AGENTS.md`

**Maximum size:** ~60 lines of body content. If larger, content has leaked that belongs in a nested file.

**Required contents:**
- Team name and one-paragraph purpose
- Runtime and model declaration
- Pointer to `koine-os/method/the-koine-loop.md`
- Named forcing function with trigger
- Pointer to `status/dashboard.md` (read first in every session)
- Pointer to `daily/YYYY-MM-DD.md`
- Navigation map to nested context files
- Team members with handles (up to ~10; move to a dedicated instructions file if larger)

**Must NOT contain:**
- Detailed team-area context (belongs in nested files)
- Current project status (belongs in dashboard)
- Historical decisions (belongs in ADR log)
- Customer or stakeholder detail (belongs in scoped files)

## Nested context

**Paths:**
- Claude Code: nested `CLAUDE.md` files in `<area>/` folders
- Codex: nested `AGENTS.md` files in `<area>/` folders when a subtree has a genuine local scope
- Antigravity: nearest project `AGENTS.md`
- Copilot: `.github/instructions/<area>.instructions.md` with `applyTo:` globs

**Required per file:**
- One-paragraph area purpose
- Named owner and backup (by person, not role)
- Key artefacts list (high-signal files, not exhaustive)
- Pointer to the area's decision log or equivalent
- Specific non-obvious context (3-5 bullet points)
- Related areas with one-line relationship descriptions

## Nested context map

| Area | File | Scope (folder or `applyTo:`) | Owner | Backup |
|------|------|------------------------------|-------|--------|
| `<area 1>` | `<path>` | `<pattern>` | `<person>` | `<person>` |
| `<area 2>` | `<path>` | `<pattern>` | `<person>` | `<person>` |

## The 5-minute navigability test

Lifted from *Architecture as Context*. Pick three plausible queries a team member or AI agent might make. For each, walk the navigation from any entry point (root context, dashboard, or INDEX) to the right guidance. Time it. If any exceeds five minutes or hits a dead end, the hierarchy has failed.

**Test queries:**
1. `<plausible query 1>`: walked via: `<path>`. time: `<M minutes>`. pass/fail: `<P/F>`
2. `<plausible query 2>`: walked via: `<path>`. time: `<M minutes>`. pass/fail: `<P/F>`
3. `<plausible query 3>`: walked via: `<path>`. time: `<M minutes>`. pass/fail: `<P/F>`

**Verdict:** `<overall P/F, if any query fails, the hierarchy fails>`

## Anti-patterns

- **Fat root:** Root context growing past ~60 lines of body content. Push detail into nested files.
- **Nested files with no `applyTo:` or directory scope:** A nested file that loads for every session is a second root, not a nested file.
- **Organisation by who wrote what:** Organise by capability or domain, not by org chart. When the team restructures, the hierarchy should not have to change.
- **Dead-end navigation:** A link that points to a file that points to another file that points nowhere. The 5-minute test catches this.
- **Duplicating content between root and nested files:** SSOT applies to context files like everywhere else. Root is the map; nested is the detail.

## Related files

- `method/03-minimum-viable-os.md`: the stage that produces this hierarchy
- `method/knowledge-discipline.md`: disciplines 4 (frontmatter), 6 (INDEX drill-down), and 7 (status dashboard)
- `method/instruction-inheritance.md`: four-layer instruction stack and shared `AGENTS.md` root
- `adapters/claude-code/README.md`, `adapters/codex/README.md`, `adapters/antigravity/README.md`, and `adapters/copilot/README.md`: runtime-specific mechanics
- `prompts/reviewers/context-architecture-reviewer.md`: the Tier 1 reviewer that runs the 5-minute test