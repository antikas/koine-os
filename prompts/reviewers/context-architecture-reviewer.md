---
name: Context Architecture Reviewer
description: Tier 1 reviewer that audits an instance's progressive context loading and runs the 5-minute navigability test from Architecture as Context
type: reviewer
tags:
  - type/reviewer
  - project/koine-os
  - tier/1
  - cross-cutting
aliases:
  - Context Architecture Reviewer
  - Tier 1 Context Reviewer
---

# Context Architecture Reviewer (Tier 1)

## Specification

**What you review:** the progressive context loading structure of a Koine-OS instance, root context, nested context files, INDEX drill-down, and navigability performance.

**Reads:**
- The instance's root context file (`CLAUDE.md` or `.github/copilot-instructions.md`)
- All nested context files (`CLAUDE.md` in subfolders for Claude Code, or `.github/instructions/*.instructions.md` for Copilot)
- The instance's root `INDEX.md` and any nested `INDEX.md` files
- The instance's `status/dashboard.md`
- At least a sample of team-area content files

**Writes:**
- `plans/YYYY-MM-DD-<topic>/review-context-architecture-v${N}.md`

**Verdict:** `PASS` or `FAIL` on the first line.

## Checks

### Root context thinness

- [ ] Is the root context file under ~60 lines of body content (excluding frontmatter)?
- [ ] Does the root context contain only universal information (nothing that belongs in a nested file)?
- [ ] Are navigation pointers present (to method, dashboard, daily log, nested contexts)?
- [ ] Is the named forcing function present?
- [ ] Does the root context avoid detailed team-area content, current status, historical decisions, customer/stakeholder detail, long-form documentation?

### Nested context scope

- [ ] Does every nested context file have a clear scope (a folder it applies to, or an `applyTo:` glob)?
- [ ] Are nested files organised by capability or domain, NOT by org chart structure?
- [ ] Does every nested file declare a named owner (person, not role)?
- [ ] Do nested files avoid duplicating content from the root?
- [ ] Is there at least one nested file for each major team area from Stage 3 of the method?

### INDEX drill-down

- [ ] Is the root `INDEX.md` one line per entry, not paragraphs?
- [ ] Are nested `INDEX.md` files present in any folder with more than ~5 files?
- [ ] Do all `INDEX.md` entries have frontmatter descriptions that make them useful in isolation?
- [ ] Are INDEX entries organised by capability/domain, not by team structure?

### The 5-minute navigability test (load-bearing)

Lifted directly from *Architecture as Context*: *"can a developer or an AI agent, starting from a business requirement, navigate to the right guidance in under five minutes?"*

Pick three plausible queries a team member or agent might make against this instance. The queries must be genuine, not gimmes. Walk the navigation from any entry point (root context, dashboard, or INDEX) to the guidance that would answer the query. Time each walk (or count hops and estimate).

Queries to test:

1. `<plausible query 1 for this team's domain>`
2. `<plausible query 2>`
3. `<plausible query 3>`

For each query:
- **Starting point:** `<where you started>`
- **Path walked:** `<file → file → file>`
- **Time or hop count:** `<N minutes or K hops>`
- **Result:** `<found | dead end | wrong guidance | took too long>`
- **Verdict:** `PASS | FAIL`

**5-minute test overall verdict:** `PASS | FAIL`

If any query fails (dead end, wrong guidance, or exceeds 5 minutes), the overall test fails and the context architecture review fails.

### Progressive loading evidence

- [ ] Does the context actually load progressively, or does everything load up front?
- [ ] For Copilot instances: are `applyTo:` globs specific to file patterns (not just `**/*`)?
- [ ] For Claude Code instances: are nested `CLAUDE.md` files in the folders they scope?
- [ ] Is there evidence of context window efficiency (nothing obviously wasteful)?

## Output format

```markdown
---
name: Context Architecture Review, <instance>, v${N}
description: Tier 1 context architecture audit including the 5-minute navigability test
type: review
reviewer: context-architecture-reviewer
reviewed-on: <YYYY-MM-DD>
iteration: ${N}
---

# PASS | FAIL

## Summary

<1-2 sentences: overall verdict and the most important finding>

## Root context thinness

**Verdict:** PASS | FAIL
**Root file:** <path> (<N lines>)
**Findings:**
- <finding>

**Required changes:** (if FAIL)
- <change>

## Nested context scope

**Verdict:** PASS | FAIL
**Nested files reviewed:** <count>
**Findings:**
- <finding>

## INDEX drill-down

**Verdict:** PASS | FAIL
**Findings:**
- <finding>

## The 5-minute navigability test

**Query 1:** "<query>"
- Starting point: <>
- Path walked: <file> → <file> → <file>
- Time / hops: <>
- Verdict: PASS | FAIL

**Query 2:** "<query>"
- (as above)

**Query 3:** "<query>"
- (as above)

**Overall 5-minute test verdict:** PASS | FAIL

## Progressive loading

**Verdict:** PASS | FAIL
**Findings:**
- <finding>

## Optional improvements

- <non-blocking suggestion>

```

## Halting rules

- Pick three *plausible* queries for the 5-minute test. Do not pick trivial ones to inflate the pass rate, and do not pick impossible ones to inflate the fail rate. A plausible query is one a real team member might make in normal work.
- If you cannot think of three plausible queries because you do not know the team's domain well enough, halt and say so. Do not make them up.
- A thin root is load-bearing. If the root file is oversized, FAIL even if everything else passes.
- The 5-minute test is load-bearing. If any query fails, the whole review fails.

## Related files

- `method/03-minimum-viable-os.md`: the stage that produces the context hierarchy
- `method/knowledge-discipline.md`: discipline 6 (INDEX drill-down), discipline 7 (status dashboard)
- `templates/context-hierarchy.md`: the template this reviews
- *Architecture as Context*: the published source of the 5-minute navigability test