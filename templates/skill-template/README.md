---
name: Skill Template (six-file pattern)
description: Standard skill shape for Koine-OS derivative packs. Every skill in a pack is constructed from these six files.
type: template
tags:
  - type/template
  - project/koine-os
aliases:
  - Skill Template
  - Six-File Skill Pattern
---

# Skill Template (six-file pattern)

Every skill in a Koine-OS derivative pack is constructed from six files. The pattern was formalised after consecutive derivative builds confirmed that ad-hoc per-skill structures slow the pack-builder and break the runtime-neutrality guarantee.

## The six files

For a skill named `<skill-name>`:

1. **`prompts/generators/<skill-name>.md`**, neutral generator prompt. Runtime-agnostic. Carries the specification (inputs, transformation, output shape, verification criteria, halting rules).
2. **`prompts/reviewers/<skill-name>-reviewer.md`**, neutral Tier 2 reviewer prompt. Runtime-agnostic. Carries the per-skill quality bar.
3. **`templates/<skill-name>.md`**, artefact template. Frontmatter schema and section structure for the artefact the skill produces.
4. **Generator adapter wrapper.** Thin reference to the neutral source. Path depends on the runtime:
   - Claude Code: `.claude/skills/<skill-name>/SKILL.md` (or shared `.agents/skills/<skill-name>/SKILL.md`)
   - Codex: `.agents/skills/<skill-name>/SKILL.md`
   - Antigravity: `skills/<skill-name>/SKILL.md` (desktop plugin) or shared `.agents/skills/<skill-name>/SKILL.md`
   - Copilot: `.github/prompts/<skill-name>.prompt.md`
5. **Reviewer adapter wrapper.** Thin reference to the neutral source. Path depends on the runtime:
   - Claude Code: `.claude/skills/<skill-name>-reviewer/SKILL.md` (or shared `.agents/skills/<skill-name>-reviewer/SKILL.md`)
   - Codex: `.agents/skills/<skill-name>-reviewer/SKILL.md`
   - Antigravity: `skills/<skill-name>-reviewer/SKILL.md` (desktop plugin) or shared `.agents/skills/<skill-name>-reviewer/SKILL.md`
   - Copilot: `.github/prompts/<skill-name>-reviewer.prompt.md`
6. **`worked-examples/<skill-name>.md`**, end-to-end worked example. Demonstrates the skill on a representative case with a full Koine Loop pass.

A pack supporting multiple runtimes ships the matching adapter wrappers for each supported runtime (items 4 and 5 expand to one wrapper per runtime, or share `.agents/skills/` across Claude Code, Codex, and Antigravity). A pack supporting one runtime ships only that runtime's wrappers. Consult `adapters/claude-code/`, `adapters/codex/`, `adapters/antigravity/`, and `adapters/copilot/` for runtime-specific wrapping patterns.

## Why this shape

- **Neutral source plus thin wrappers.** Runtime-neutrality is preserved because the authoritative content lives in `prompts/`. Adapter wrappers are pointers, not duplicates. Adding a new runtime adds wrappers, not new prompts.
- **Reviewer paired with generator.** Every generator ships with its reviewer. The Koine Loop assumes the pairing.
- **Template separate from generator.** The artefact's structure is data; the generator references it. Changing the artefact shape is one file edit, not a generator rewrite.
- **Worked example mandatory.** A skill without a worked example is undocumented in the way the audience needs. The worked example is the readable proof.

## Discovery

The flat `prompts/` and `templates/` layout is what Copilot's `/prompt-name` discovery actually works with. Nested per-skill prompt folders (`skills/<skill-name>/generator.md`) were dropped from `prompts/`; this is distinct from the runtime `<name>/SKILL.md` wrapper directories required by Claude Code, Codex, and Antigravity.

## Where to start

Copy the four files in this folder when adding a new skill to a pack. Fill in the placeholders. Run the relevant Tier 1 and Tier 2 reviewers against the resulting skill before marking it complete.
