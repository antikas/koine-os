# Changelog

Significant changes to the Koine-OS pack. New snapshots are cut
periodically from the author's private working version. Between
snapshots the public repo does not change.

## v2027.01

- **Operational and knowledge planes**: guidance for querying live facts from their owner and synthesising durable knowledge.
- **Working agreement**: a fillable contract for authority, owner decisions, review and recovery.
- **Agent contract**: a declaration of agent capabilities, governance, evaluation and runtime binding.
- **Feedback loop**: guidance for sharpening unresolved intent and reviewing evidence continuously.
- **Memory and composition**: a layered overview and a migration guide for existing v2026.12 forks.
- **Work during pending decisions**: the working agreement now says how an agent continues independent work while a decision is open and when it may stop. An optional `Stop` hook for Claude Code and Codex, `adapters/handback_gate.py`, checks the last reply for authorised work handed back to the user. It is off until you install it.

## v2026.12

- **compile-source**: runtime-neutral skill for the Sources Inbox discipline (Discipline 9). Reads raw material from an instance's `sources/` inbox, proposes refined artefacts with provenance, registers them in the nearest INDEX, and archives the source on apply. Ships with a paired Tier 2 reviewer plus Claude Code skill and Copilot prompt adapter examples. The discipline's "or a ritual" carve-out remains; the skill is the default reference implementation.
- **Workflow hardening**: preserved explicit approval scope across revisions and added partial-source resume support so interrupted source-compilation runs continue cleanly without duplicating already-compiled items.
- **Discipline 12 (work-record and durable-knowledge separation)**: expanded Knowledge Discipline to twelve disciplines, separating temporal work-records from atemporal current-state capability docs. Ships with `prompts/capability-project.md` and `templates/capability-doc.md`.
- **Project lifecycle**: added `method/project-lifecycle.md` defining incubation, graduation by seeding rather than evacuation, and ongoing operation closed back into shared recall by federation.
- **Codex and Antigravity adapters**: added `adapters/codex/` and `adapters/antigravity/` alongside Claude Code and GitHub Copilot, with wrapper templates and installation verification guidance.
- **Thin `@AGENTS.md` Claude Code pattern**: updated `adapters/claude-code/` so repository `AGENTS.md` owns runtime-neutral project context and `CLAUDE.md` stays a thin `@AGENTS.md` shim carrying Claude Code mechanics only.
- **Instruction inheritance**: added `method/instruction-inheritance.md` documenting the four-layer instruction stack (universal core, repository `AGENTS.md`, thin per-runtime shims, shared `.agents/skills/`) and why standing rules stay out of vendor memory.
- **Delivery capability contract**: added `contracts/` with the v1 capability descriptor schema, graceful degradation rules, semantic version negotiation, five presets (`full`, `ide-assisted`, `tool-only`, `minimal`, `custom-deployed`), and runtime profiles for Claude Code, Codex, Antigravity, GitHub Copilot, and Claude Desktop.
- **Harness decoupling method**: added `method/harness-decoupling.md` separating logic, enforcement, and tools behind one harness port, with least-privilege tool-server safety for bounded and unattended roles.
- **Cold-reader explanatory docs**: added `docs/INDEX.md`, `docs/architecture-overview.md`, `docs/harness-decoupling-guide.md`, and `docs/migrating-from-v2026-04.md` for first-time readers and upgrading forks.

## v2026.04: first public snapshot

Released 2026-04-27.

- Repository bootstrapped.
- Licence, contributing guide, and README committed.
- Worked example: Perivale Asset Management Data Platform Lab.
- Directory scaffolding laid out: `method/`, `prompts/`, `prompts/reviewers/`, `templates/`, `adapters/claude-code/`, `adapters/copilot/`, `worked-example/perivale-asset-management/`, plus the dog-food scaffolding (`plans/`, `daily/`, `learnings/`, `status/`, `archive/`, `sources/`).
