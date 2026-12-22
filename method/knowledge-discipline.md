---
name: Knowledge Discipline
description: The twelve cross-cutting disciplines that distinguish a team operating system from a library of skills, framed as the infrastructure for stateless AI sessions and the mechanism that preserves judgment at team scale
type: method
tags:
  - type/method
  - project/koine-os
  - domain/knowledge-management
  - cross-cutting
aliases:
  - Knowledge Discipline
  - The Twelve Disciplines
  - Documentation as Infrastructure
---

# Knowledge Discipline

## Why this document exists

A team operating system is more than a library of skills with a method attached. It needs a third layer: the disciplines that make the context survive contact with time, agents, and turnover. The frame those disciplines deserve is infrastructure, lifted from *My Learnings from a Month Using Claude Code to Build a Hobby App*. They keep stateless AI sessions productive across weeks and months, and they preserve judgment at team scale when people leave or the team grows.

The framing comes from *My Learnings from a Month Using Claude Code to Build a Hobby App*:

> *"The key insight: documentation is infrastructure, not ceremony. It directly reduces bugs, prevents wasted effort, and maintains velocity across hundreds of sessions. Without it, every session wastes time rediscovering decisions, understanding architecture, and relearning patterns."*

And from *Writing Code Was Never the Hard Part*:

> *"Engineers who have [judgment] can now direct a machine to produce quality output at a speed that was not previously possible. Engineers who lack it can now produce plausible-looking failures faster than ever before."*

Koine-OS treats the twelve disciplines below as the mechanism by which a team's judgment survives and the mechanism by which AI velocity stays aligned with team quality. Every instance that adopts the method adopts the complete set of disciplines, and the knowledge discipline reviewer audits every instance against them.

The load-bearing connection between the disciplines and the judgment argument deserves its own paragraph. The disciplines are what judgment preservation looks like when you operationalise it. A reader moving from the design rationale to these method docs may expect a fourth cross-cutting document alongside `the-koine-loop.md` and `intent-readiness-separation.md` dedicated to judgment as a concept. No fourth document exists because judgment preservation is not a practice that stands on its own. The disciplines enforce it, the Koine Loop exercises it, and the reviewer tier protects it. Those three together are how judgment becomes reviewable, exercisable on cadence, and portable across team members and AI agents instead of trapped in one person's head.

## The twelve disciplines

### 1. SSOT (Single Source of Truth)

**The rule:** One location per fact. If two places reference the same thing, one is the source and the other is a pointer.

**Why it matters:** Duplication rots quietly. The moment a fact is copied, the copy starts drifting, and within weeks the two versions disagree and nobody knows which is correct. For a team OS, this is fatal: a team that cannot trust its own context stops reading it.

**What rot looks like:** Two ADRs referencing the same decision with slightly different wording. A team context file and a skill prompt both restating the same constraint. A metric definition in one dashboard and a different one in a runbook.

**What the reviewer checks:** For any repeated phrase, name, or number appearing in more than one file, which is the source and which is the pointer? If the answer is unclear, the instance has an SSOT violation.

### 2. Archive-not-delete

**The rule:** Superseded content moves to `archive/` with a provenance header stating *when* it was archived, *why*, and *what replaced it*. Never `rm`. Never silent overwrite.

**Why it matters:** Deletions erase the history of decision-making, which is the most valuable part of a team OS. The *why* behind a decision is almost always more useful than the *what*, and the *why* is visible only if the superseded versions survive. For AI agents in particular, archived content is often the training data for understanding how the team thinks.

**What rot looks like:** A git log showing deletions without replacement files. A team member asking "why did we change this?" and nobody remembering.

**What the reviewer checks:** Does `archive/` exist? Does it have a `CONVENTION.md`? Are archived files headed with provenance? Are any recent deletions visible in git log that should have been archives instead?

### 3. Delta notation

**The rule:** Every commit touching knowledge is marked with ADDED / MODIFIED / REMOVED and a one-line reason. The commit message is readable as change history without opening diffs.

**Why it matters:** Delta notation turns the git log into a navigable timeline of what changed when and why. It compounds: years later, the log is still readable without needing to open each diff.

**What rot looks like:** Commit messages like "updates" or "wip" or "fixes from review". A log that tells you nothing without opening each commit.

**What the reviewer checks:** Recent commit messages on the instance's repo. Are they delta-notated? Can a reader understand what changed without opening diffs?

### 4. Frontmatter required

**The rule:** Every knowledge file has YAML frontmatter with at minimum: `name`, `description`, `type`, `tags`, `aliases`. Domain-specific fields are added per instance.

**Why it matters:** Frontmatter is how navigation works at scale. Tags let you find related content. Aliases let you find content by the name you remember, instead of the one that happened to be used when the file was written. Descriptions let indices be built without reading every file. AI agents use frontmatter to load context progressively.

**What rot looks like:** Files without frontmatter that are invisible to tag searches. A team member saying "I know we wrote that down somewhere" and being unable to find it.

**What the reviewer checks:** Does every file in the instance have frontmatter? Are tags consistent across similar files? Does the INDEX.md reflect the frontmatter?

### 5. Append-only daily log

**The rule:** A `daily/YYYY-MM-DD.md` file captures cross-artefact activity. Append only. Never edit past entries.

**Why it matters:** The daily log is the team's flight recorder. It captures the *sequence* of what happened, which is information that cannot be reconstructed from any other artefact. For AI agents, the daily log is often the only way to understand what the team was doing last week without reading every file that changed.

**What rot looks like:** A daily log that stops being written after two weeks. Or a daily log that is edited retroactively and therefore cannot be trusted as history.

**What the reviewer checks:** Is there a daily log? Is it current? Are the entries append-only? Are there gaps of more than a few days without entries?

### 6. INDEX.md drill-down

**The rule:** The root `INDEX.md` is a map, not a manifesto. One-line entries. Nested `INDEX.md` files inside any folder with more than roughly five files. Entry points organised by capability or domain, not by team structure.

**Why it matters:** Navigation is a first-class concern. The 5-minute navigability test from *Architecture as Context* asks: *"can a developer or an AI agent, starting from a business requirement, navigate to the right architectural guidance in under five minutes?"* The answer either passes or fails based on INDEX structure. A team OS that fails this test is a pile of files, not an operating system.

**What rot looks like:** A root INDEX that is either missing or has grown into a full document. Folders with twenty files and no nested index. Entries organised around *who wrote what* instead of *what the reader came looking for*.

**What the reviewer checks:** Is the root INDEX under a reasonable size? Are nested indices present where the file count warrants? Does the 5-minute navigability test pass on three randomly selected plausible queries?

### 7. Status dashboard

**The rule:** `status/dashboard.md` captures volatile team state: active threads, current projects, blockers, recent significant changes. Read first in any session. Updated on a cadence tied to the forcing function.

**Why it matters:** Volatile state belongs in one place and nowhere else. Scattered across Slack, email, tickets, and people's heads, it leaves the team OS competing with those channels instead of supplementing them. The dashboard is how sessions start oriented.

**What rot looks like:** A dashboard that is out of date. A dashboard that has become a second daily log instead of a current snapshot. A dashboard nobody reads at session start.

**What the reviewer checks:** Is there a dashboard? Is it current? Does the team actually read it first in sessions? Are volatile items (active threads, blockers) separated from stable items (project registry, ownership)?

### 8. Learnings as first-class content

**The rule:** Cross-cutting patterns discovered during work live in `learnings/` with their own `INDEX.md`. Lessons, anti-patterns, and generalisable insights that apply across projects or domains.

**Why it matters:** Without a learnings folder, every lesson has to be relearned every time. Learnings are the primary mechanism by which a team's wisdom compounds. They are also the primary candidates for lifting into the Koine-OS core via Stage 5 (factory feedback loop).

**What rot looks like:** A team that keeps hitting the same anti-pattern and does not recognise it. Post-mortems that produce action items that do not lead to documented learnings.

**What the reviewer checks:** Does `learnings/` exist? Is it populated? Are learnings indexed? Are they being referenced from other content (not orphaned)?

### 9. Sources inbox

**The rule:** Raw material (interviews, research, external articles, meeting notes) lands in `sources/` awaiting compilation. Sources are not read raw by working prompts; they are compiled into refined artefacts first.

**Why it matters:** Raw material has a different shelf life and different trustworthiness than compiled artefacts. Mixing them corrupts the signal. A team that reads its own meeting notes as if they were policy makes bad decisions. A team that treats external articles as team knowledge builds on sand.

**What rot looks like:** A `sources/` folder that grows without compilation. Or working prompts that pull directly from raw sources, exposing the model to noise.

**What the reviewer checks:** Does `sources/` exist? Is there a compile path (skill or ritual) that moves sources into refined artefacts? Are any working prompts reading directly from raw sources?

**Default reference implementation:** the pack ships `prompts/compile-source.md` (paired with `prompts/reviewers/compile-source-reviewer.md`) as the default skill-shaped enactment of this discipline, runtime-wrapped by `adapters/claude-code/skills/example-compile-source.md` and `adapters/copilot/prompts/example-compile-source.prompt.md`. An instance may compile via a meeting ritual instead; both paths satisfy the discipline. The skill makes the compile step mechanical and auditable; the ritual makes it human and team-shaped.

### 10. Forcing functions

**The rule:** Every discipline above is tied to a team ritual that cannot be skipped. Dashboard updates happen at the weekly sync. ADR sweeps happen at the quarterly architecture review. Source compilation happens before the monthly planning meeting. The ritual is the trigger; the discipline is the work.

**Why it matters:** Discipline without forcing functions is hope. Every team OS that relies on "we will update it when we think of it" fails within weeks. The forcing function is the mechanism by which discipline survives contact with calendar time. See [04-forcing-function-handoff.md](04-forcing-function-handoff.md).

**What rot looks like:** An instance with named disciplines but no ritual triggers. Owners who "mean to update it" but have nothing that forces them to.

**What the reviewer checks:** For each of disciplines 1 through 9 and 12, is there a named ritual that triggers the update? Is the trigger codified unambiguously? Is there evidence it has fired recently?

### 11. Intent-readiness separation

**The rule:** Every decision (intent) has a corresponding operational state (readiness). The two are linked but never conflated. The gap between them is a first-class view tied to a governance ritual.

**Why it matters:** Approval does not mean availability. A team OS that conflates the two loses the delivery team's trust the first time "decided" turns out not to mean "usable". See [intent-readiness-separation.md](intent-readiness-separation.md) for the full principle.

**What rot looks like:** An ADR log that says a technology is approved while the technology is still being procured. A policy register that lists rules the team has not been trained on. A pattern catalogue that references implementations that do not yet exist.

**What the reviewer checks:** Is there a readiness tracker distinct from the decision log? Is there a gap report? Is the gap reconciled on a cadence tied to a governance ritual?

### 12. Work-record and durable-knowledge separation

**The rule:** Every unit of capability-changing work (a cycle, a plan, a build) produces durable current-state knowledge as a by-product. The **work-record** (what was done, in what order, what the audit found: temporal, append-only, provenance-bearing) and the **durable doc** (what is true now: the capability, how it works, how it is demonstrated: atemporal, current-state) are linked but never conflated. The durable doc is a first-class artefact and the SSOT for current state, projected from the work-record at close-out, never trapped inside it. The work-record points to the durable doc; it does not duplicate it.

**Why it matters:** This is log-as-truth applied to documentation. The work-record is the append-only event log; the durable capability doc is the materialised view holding what is true now. When the projection step is missing, a reader must replay past build logs to learn how a capability works, recall surfaces a build trail instead of an answer, and an export boundary that excludes private work-logs ships code with no documentation demonstrating it. Discipline 12 is the output-boundary twin of Discipline 9 (Sources inbox) and the sibling of Discipline 11 (intent-readiness separation). Its forcing function is the close-out of capability-changing work: routine maintenance does not project, because projecting routine work creates doc-theatre.

**What rot looks like:** A capability demonstrable only inside a cycle report or plan folder. A work-record that duplicates the durable narrative so the two drift. Routine maintenance cycles producing low-signal capability docs (doc-theatre). Past work-logs rewritten to fix current state instead of updating the durable projection.

**What the reviewer checks:** Does any current-state capability knowledge exist only inside a work-record? Do durable capability docs live in the durable layer and cite a runnable check that demonstrates their claims? Do closing work-records point to their projected durable docs rather than duplicating them? Is projection gated to capability-changing work?

**Default reference implementation:** the pack ships `prompts/capability-project.md` and `templates/capability-doc.md` as the default projection prompt and six-part content contract for this discipline.

## How the disciplines compose

The twelve disciplines compose into a single coherent system:

- SSOT, archive-not-delete, and delta notation together give the instance a **trustworthy history**.
- Frontmatter, INDEX drill-down, and status dashboard together give the instance **navigability**.
- Daily logs, learnings, and sources inbox together give the instance **compounding knowledge**.
- Forcing functions, intent-readiness separation, and work-record and durable-knowledge separation together give the instance **ongoing alignment with reality**.

Miss any one layer and the others compromise; miss all four and you have a pile of files.

## The Tier 1 knowledge discipline reviewer

The reviewer that audits this document runs the following checks against any Koine-OS instance:

1. Every discipline 1 through 12 is present and in active use.
2. Each discipline has a named forcing function.
3. Recent activity shows the forcing functions firing on cadence.
4. No discipline is "documented but not practised".
5. The compositions above are intact: trustworthy history, navigability, compounding knowledge, ongoing alignment.

The reviewer's verdict is binary per discipline: *in use* or *not in use*. An instance with fewer than ten of twelve disciplines in active use fails the review and must close the gaps before it can be declared shipped.

Writing quality is audited separately by its own Tier 1 reviewer because prose is a different kind of work from the disciplines above. See `prompts/reviewers/writing-quality-reviewer.md`.

## Worked examples from a team instance

Every discipline above can be enacted in concrete files and rituals. Examples from a fictional team instance (such as Perivale Asset Management):

- **SSOT:** `INDEX.md` at the root is the single map; every active initiative has one status file that holds its current state; everything else is a pointer.
- **Archive-not-delete:** `archive/CONVENTION.md` documents the provenance-header rule; archived files retain their original relative path inside `archive/`.
- **Delta notation:** Every knowledge commit is marked ADDED / MODIFIED / REMOVED with a one-line reason.
- **Frontmatter:** Knowledge files carry YAML frontmatter with `name`, `description`, `type`, `tags`, and `aliases`, checked at review time.
- **Append-only daily log:** `daily/YYYY-MM-DD.md` captures cross-project activity every day the instance is touched.
- **INDEX drill-down:** Root `INDEX.md` plus nested `INDEX.md` files in folders such as `learnings/`, `architecture/`, `decisions/`, and `concepts/`.
- **Status dashboard:** `status/dashboard.md` is the first file read at the start of every working session.
- **Learnings:** `learnings/` has its own `INDEX.md`, linked from the instance's shared context entry point.
- **Sources inbox:** `sources/` holds raw material with a `README.md` and a compile step run through `prompts/compile-source.md`.
- **Forcing functions:** A per-session close ritual commits and logs; the weekly review updates the status dashboard; a periodic lint check audits frontmatter and index coverage.
- **Intent-readiness separation:** Exposed in `status/dashboard.md` where each initiative separates "decided/planned" from "ready/available", and in the daily log where decisions are distinguished from deliverables.
- **Work-record and durable-knowledge separation:** Dated plan folders hold the work-record, while `learnings/` and `concepts/` hold the durable current-state docs projected from them at close-out.

The instance is audited against all twelve disciplines. Any discipline that fails the audit becomes a back-fill task before the instance is declared healthy.

## Related files

- [00-overview.md](00-overview.md): the method at a glance
- [the-koine-loop.md](the-koine-loop.md): the operating rhythm that enforces the disciplines on every output
- [intent-readiness-separation.md](intent-readiness-separation.md): discipline 11 in detail
- `prompts/reviewers/knowledge-discipline-reviewer.md`: the Tier 1 reviewer that audits this document
- `templates/frontmatter.md`, `templates/archive-header.md`, `templates/daily-log.md`: the templates that support the disciplines
