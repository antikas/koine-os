---
name: Runtime Neutrality Reviewer
description: Tier 1 reviewer that audits the Koine-OS core (prompts, templates, method docs) for runtime-specific syntax that would break portability across adapters
type: reviewer
tags:
  - type/reviewer
  - project/koine-os
  - tier/1
  - cross-cutting
aliases:
  - Runtime Neutrality Reviewer
  - Tier 1 Runtime Reviewer
---

# Runtime Neutrality Reviewer (Tier 1)

## Specification

**What you review:** the Koine-OS core itself (`koine-os/` in the vault, or a snapshot inside an instance). You check that nothing in the neutral-form layer contains runtime-specific syntax that would prevent the prompt from being wired through a different adapter.

**Scope:**
- `koine-os/method/`: method documents
- `koine-os/prompts/`: neutral-form generator prompts
- `koine-os/prompts/reviewers/`: neutral-form reviewer prompts
- `koine-os/templates/`: templates

**OUT of scope (these are allowed to contain runtime-specific syntax):**
- `koine-os/adapters/claude-code/`: Claude Code adapter layer
- `koine-os/adapters/copilot/`: Copilot adapter layer
- Any instance-level `.claude/skills/` or `.github/prompts/` files (these are wrapper layer)

**Reads:** every file under the in-scope paths.

**Writes:** `plans/YYYY-MM-DD-<topic>/review-runtime-neutrality-v${N}.md`

**Verdict:** `PASS` or `FAIL` on the first line. Any single runtime-specific syntax leak in the in-scope files produces FAIL.

## Runtime-specific markers to flag

### Claude Code-specific markers (if found in scope files, FAIL)

- `CLAUDE.md` as a literal reference (not inside a table comparing primitives, not in an adapter README)
- `.claude/` directory references
- `.claude/skills/` paths
- Plan mode invocation (`Shift+Tab`)
- Sub-agent spawn syntax specific to Claude Code
- `subagent_type` parameter references
- Claude Code-specific slash command invocations outside adapter READMEs

### Copilot-specific markers (if found in scope files, FAIL)

- `.github/copilot-instructions.md` as a literal reference
- `.github/instructions/` paths
- `.github/prompts/` paths
- `applyTo:` frontmatter field references
- `mode: agent` / `mode: ask` Copilot frontmatter
- Copilot chat variables (`#file:`, `#codebase`, `#sym:`) outside adapter READMEs
- `/koine-plan-first` and `/koine-execute-plan` outside adapter content

### Other runtime-specific markers

- Cursor-specific syntax (`.cursorrules`, `@codebase`)
- Continue.dev-specific syntax (`.continuerc`)
- Windsurf-specific syntax
- Any IDE-specific references that do not appear behind an adapter boundary

## Exceptions: where runtime markers ARE allowed in scope

The method documents are allowed to *compare* runtimes as part of explaining the pack's design. For example, `method/the-koine-loop.md` references both adapters at the end of the document in a "How the loop interacts with the adapters" section. These comparison references are allowed provided:

1. They appear in a clearly marked comparison or reference section
2. They do not present any one runtime as canonical
3. They do not require the reader to know runtime-specific syntax to follow the method

The comparison section in `method/the-koine-loop.md` is allowed. A neutral prompt that says *"invoke this skill in plan mode"* is not, it should say *"invoke this generator as part of a plan"*.

The method documents also cross-reference the adapter READMEs. That is fine. What is not fine is the method document itself containing content that only makes sense for one runtime.

### The two-layer rule

The runtime-neutrality requirement applies in two layers, with different strictness:

- **Architectural neutrality (strict).** Every method document, neutral prompt, neutral reviewer, and template must be functional on any supported runtime. A reader following the pack on Claude Code and a reader following it on Copilot reach the same artefacts via different mechanics. Templates in particular are runtime-neutral because adopters copy them; an adopter on Copilot must not inherit Claude-Code-shaped placeholders. **Architectural surface FAILs on any runtime-specific marker.**
- **Editorial colour (relaxed).** Worked examples drawn from the author's lived practice are written in the runtime the author actually uses (Claude Code). The category covers the `/session-end` example in `method/knowledge-discipline.md` and the vault-instance pattern in `method/04-forcing-function-handoff.md`. Both are concrete demonstrations of the principle in the author's lived setup. They are not runtime canonicality; they are a practitioner showing their working. An adopter on Copilot reading these examples sees the shape of the discipline, then translates into Copilot mechanics via the adapter. **Editorial surface PASSes on author-vault examples provided they are recognisable as such.**

If a reader needs the runtime-neutral form of any author-vault example, the relevant Copilot construction lives in `adapters/copilot/`. If a reader is unsure whether a runtime-specific reference is architectural or editorial, the test is: would copying this verbatim into a Copilot instance work? If yes, it is architectural and must be neutral. If no, it is editorial and Claude Code colour is allowed.

## Checks

For every in-scope file, run the scan below. The scan is mechanical, no judgment calls.

### Scan 1: direct syntax markers

Search each in-scope file for any of the runtime-specific markers listed above. For each hit:

- **File path**
- **Line number**
- **Matched text**
- **Marker category** (Claude Code / Copilot / Other)
- **Justified exception?** (yes if inside an allowed comparison section; no otherwise)

### Scan 2: inferred runtime dependency

Read each in-scope file at a higher level. Ask:

- Would this file still make sense if the Claude Code adapter did not exist?
- Would this file still make sense if the Copilot adapter did not exist?
- Does the file assume any specific runtime primitive to function?

A file that requires a specific runtime to function is a leak even if it contains no direct markers.

### Scan 3: wrapper-layer leakage

Check that wrappers in `.claude/skills/` or `.github/prompts/` contain NO prompt content. They should be thin references only. If a wrapper contains more than ~30 lines of body content, investigate for content leakage from a neutral prompt.

## Output format

```markdown
---
name: Runtime Neutrality Review, <target>, v${N}
description: Tier 1 runtime neutrality audit of the Koine-OS core
type: review
reviewer: runtime-neutrality-reviewer
reviewed-on: <YYYY-MM-DD>
iteration: ${N}
---

# PASS | FAIL

## Summary

<1-2 sentences: overall verdict. If any files had unjustified runtime leaks, FAIL>

## Files scanned

- Method docs: <count>
- Neutral prompts: <count>
- Neutral reviewers: <count>
- Templates: <count>
- **Total in scope:** <count>

## Direct syntax marker scan

**Result:** <N files clean, K files flagged>

### Flagged files

For each flagged file:

**`<path>`**
- Line <N>: `<matched text>`
- Category: <Claude Code | Copilot | Other>
- Justified exception? <yes. reason | no. this is a leak>
- Required change: <what to change>

## Inferred runtime dependency scan

**Result:** <N files clean, K files with inferred dependencies>

### Flagged files

**`<path>`**
- Issue: <file assumes X runtime primitive>
- Required change: <how to make it neutral>

## Wrapper layer leakage scan

**Result:** <wrappers scanned in .claude/skills and .github/prompts, if present in an instance>

### Flagged wrappers

**`<path>`**
- Body line count: <N> (exceeds 30)
- Content that should be in neutral prompt: <quote>

## Overall verdict

**PASS**, the Koine-OS core is runtime-neutral; no leaks detected.

OR

**FAIL**, <summary of leaks>. Required changes listed above. Re-run after fixes.
```

## Halting rules

- FAIL if any in-scope file contains any runtime-specific marker that is not inside an allowed comparison section.
- FAIL if any in-scope file is inferred to require a specific runtime to function.
- FAIL if any wrapper layer file has content leakage from a neutral prompt.
- Do NOT make exception judgement calls on anything outside the explicitly-allowed cases. If in doubt, flag as FAIL and let the maintainer decide whether to move the content to an adapter or justify the exception.
- Do NOT attempt to fix the leaks yourself. Your job is to identify them, not fix them.

## Related files

- `adapters/claude-code/README.md`: Claude Code-specific mechanics (correctly confined to the adapter layer)
- `adapters/copilot/README.md`: Copilot-specific mechanics (correctly confined to the adapter layer)
- `method/the-koine-loop.md`: contains an allowed "runtime adapters" comparison section
- `prompts/reviewers/method-reviewer.md`: the method reviewer that runs alongside this reviewer in Tier 1 audits