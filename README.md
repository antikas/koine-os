# Koine-OS

An open-source pack of methods, prompts, contracts, and templates for teams that want AI to be a daily part of how they work. Built to be copied into your team's repository, adapted to your domain, and run across Claude Code, Codex, Antigravity, and GitHub Copilot.

## What has changed

The cost of producing a draft has collapsed.

For most of the last fifty years, knowledge workers produced things in much the same way: documents, decisions, plans, code, meeting minutes, and strategy papers were drafted by a person sitting at a tool, working from what they knew and what they had captured. The cost of producing a first draft was an hour or two of focused work. The cost of producing it well was years of accumulated judgement.

That has changed. Language models can now draft an email, a spec, a paper, or a code change in thirty seconds. The first draft is often good enough to ship. Sometimes it is wrong in ways that look right.

This is a structural change in the work itself. The scarce resource has shifted from drafting to judging. Producing has become cheap; specifying what good looks like, and verifying that the draft meets it, has become the work. Teams that capture context once, draft against it, review against named criteria, and ship when the loop closes produce more high-quality output. Teams that bolt AI onto unchanged processes produce more output overall, including plausible-looking failures that are harder to catch.

Two public examples show that this shift reaches well beyond software engineering.

Tobias Lütke, CEO of Shopify, sent a memo to executives stating that effective use of AI is now a requirement for every employee, not only developers and analysts. He framed it as a cultural change, with performance evaluations and product practices aligned around it.

Vivian Balakrishnan, Singapore's Foreign Minister, posted a public account of building his own AI-augmented working setup, a "second brain for a diplomat", running on a Raspberry Pi at home, compounding context from speeches and articles he encounters, drafting daily updates, and condensing meeting material. He closed with: "The diplomat who learns to work with AI will have a meaningful edge. I think that edge is now."

A CEO and a diplomat, neither of them an engineer, arrived at the same conclusion: the structural shift demands new working patterns at the role level, not a single tool bolted on.

## What that looks like in practice

The pattern is building a shared operating system around AI as a daily working partner, then letting it compound.

In a single artefact, the loop is simple:

1. The team has a known artefact to produce: a document, a decision, a piece of code, a meeting minute, or a specification.
2. The artefact has known consumers and a known quality bar.
3. AI drafts the artefact from context the team has captured ahead of time.
4. A reviewer (a person, another AI agent, or both) checks the draft against the quality bar.
5. The artefact ships when the review passes.

Doing this once is easy. The hard part is consistency: running this loop on every artefact a team produces, every week, for a year, with shared context and shared quality bars across the team. That consistency is what this pack supplies.

## What this pack is

A pack of working materials small teams adopt to do this work systematically. It ships as:

- **Method documents.** The five-stage adoption method plus cross-cutting disciplines covering the twelve knowledge disciplines, intent-readiness separation, the Koine Loop, project lifecycle (incubation, graduation, operation), instruction inheritance, and harness decoupling.
- **Generator prompts.** Runtime-neutral prompts that produce specific artefacts (artefact maps, skill candidates, decision logs, gap reports, post-mortems, plus `compile-source` for Discipline 9 and `capability-project` for Discipline 12).
- **Reviewer prompts.** Paired Tier 1, Tier 2, and optional-primitive prompts that check generator output against named criteria. A generator without a reviewer is half a tool.
- **Templates.** Skeletons for artefacts the team fills in (frontmatter conventions, daily logs, archive headers, plan folders, capability docs, instance declarations, and registers).
- **Delivery contracts.** A declarative capability schema, graceful degradation rules, version negotiation policy, presets, and concrete runtime profiles under [contracts/](contracts/) so workflows degrade predictably across tools.
- **Adapters.** Thin runtime-specific wrappers for [Claude Code](https://www.anthropic.com/claude-code), [Codex](https://openai.com/codex/), Antigravity, and [GitHub Copilot](https://github.com/features/copilot), sharing one `AGENTS.md` root and one `.agents/skills/` tree.
- **Explanatory docs.** Cold-reader guides under [docs/](docs/) covering the full architecture, multi-runtime decoupling, and upgrading from `v2026.04`.
- **A worked example.** A fictional asset-management team called Perivale that shows the method end to end on a plausible scenario. The Perivale files are illustrative only; you do not copy them into your team's instance.

This is a copy-and-own pack. There is nothing to install and nothing to host. You clone or fork the repository and the pack lives inside your team's own repository.

## Who this is for

Two readerships, in mind from the first line of every document.

**If you are a senior engineer or architect (the type that designs systems, not buildings),** comfortable in repositories and already using Claude Code, Codex, Antigravity, or Copilot, you can read this pack as a working operating system you fork into your own team's repo. Many of the disciplines (single-source-of-truth, archive-not-delete, frontmatter conventions, INDEX drill-down) will look familiar from engineering practice. The pack saves the effort of re-deriving them and adds the AI-specific layers (generator-reviewer pairing, the Koine Loop, the twelve knowledge disciplines, instruction inheritance, and delivery capability contracts).

**If you are a product owner, teacher, architect (the type that designs buildings, not systems), researcher, or any non-engineer knowledge worker,** comfortable in markdown and less comfortable in terminals, you can read this pack to understand whether AI augmentation as a team practice is something your team should adopt. You will need an engineering collaborator to wire the runtime adapters in, while the decision of whether to adopt the method is yours.

You will not find this pack a fit if:

- You are looking for a hosted chat product. There is no UI here and no installer.
- You are looking for a methodology with certifications and trainers. The pack is unsupported public material, copy-and-own.
- Your team produces low volumes of structured artefacts. The discipline overhead requires real volume to pay back.
- You want to add AI on top of an existing process without changing how you work. This pack assumes the work itself changes.

## What this is not

- Not a product or a platform. There is nothing to host and nothing to install.
- Not a prescriptive framework. The method is opinionated where it has evidence and silent everywhere else.
- Not a training course.
- Not a complete methodology. The pack covers team operating disciplines for AI-assisted knowledge work and is silent on functional craft (how to write good code, good copy, or good policy).
- Not evangelism. If you already have a working way of running your team, do not adopt this just because it exists.

## How to adopt

1. Make your own copy of this repository. Clone it locally, or fork it to your own GitHub account if you would rather have a connected copy. Either way, the supported model is ownership of a copy, not a dependency on this upstream.
2. Read [docs/architecture-overview.md](docs/architecture-overview.md) for the complete cold-reader map, then [method/00-overview.md](method/00-overview.md) for the five stages and cross-cutting principles.
3. Read the worked example at [worked-example/perivale-asset-management/](worked-example/perivale-asset-management/) end to end. The example is for understanding only; do not copy its files into your own instance.
4. Run the bootstrap interview prompt at [prompts/bootstrap-interview.md](prompts/bootstrap-interview.md). An AI assistant interviews the team lead about every recurring artefact the team makes and produces an artefact map that feeds every later stage.
5. Pick one method discipline to try first. Artefact archaeology (Stage 1) or the minimum viable OS (Stage 3) are the usual entry points. Do not adopt every discipline at once.
6. If you are upgrading an existing `v2026.04` fork, follow [docs/migrating-from-v2026-04.md](docs/migrating-from-v2026-04.md).
7. If you find a real defect, open an issue. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Companion ecosystem

Koine-OS owns the team operating method, knowledge disciplines, prompts, and runtime contracts. Three public companion repositories cover adjacent operational layers when a team needs them:

- [pinax-tracker](https://github.com/antikas/pinax-tracker): git-native, file-backed work item tracker for live backlogs and queue state.
- [autobuild-factory](https://github.com/antikas/autobuild-factory): autonomous build runner executing approved queues through isolated builder seats, blind reviewers, and deterministic validators.
- [enterprise-brain-reference-architecture](https://github.com/antikas/enterprise-brain-reference-architecture): reference architecture for federating prose, code, and operational data across repositories into shared recall.

All three companions are optional. Koine-OS stands on its own as a single markdown pack.

## A note on naming

The author has found it useful to think about AI agents and humans sharing work through twelve role archetypes with Greek names; see [method/agent-archetypes.md](method/agent-archetypes.md) for the list and what each one does. The Perivale worked example does not use these names; it uses ordinary human first names so the example reads as a working team rather than a mythology lesson. Either pattern is valid in your fork. The pack offers a vocabulary without imposing it.

## The name

*Koine* (Κοινή, "common") was the shared Greek of the Hellenistic world after Alexander. It was the everyday register that carried contracts, letters, and the New Testament across the eastern Mediterranean for centuries. It is still the liturgical language of the Greek Orthodox Church today. The name was chosen because the pack is a shared working register for teams doing expert work with AI, and because a shared working language that has carried meaning across centuries is the right ancestor for a team OS.

## Where to start

The repository is small. Each major directory carries an `INDEX.md` (a one-page map of its contents) that lists its files with a one-line description.

- [docs/](docs/): cold-reader explanatory guides covering the complete architecture, multi-runtime harness decoupling, and migrating from `v2026.04`. See [docs/INDEX.md](docs/INDEX.md).
- [method/](method/): the five-stage method and cross-cutting disciplines (including the twelve knowledge disciplines, project lifecycle, instruction inheritance, and harness decoupling). Start with [method/00-overview.md](method/00-overview.md) and [method/INDEX.md](method/INDEX.md).
- [prompts/](prompts/): runtime-neutral generator prompts, including [prompts/bootstrap-interview.md](prompts/bootstrap-interview.md), [prompts/compile-source.md](prompts/compile-source.md), and [prompts/capability-project.md](prompts/capability-project.md). Full list in [prompts/INDEX.md](prompts/INDEX.md).
- [prompts/reviewers/](prompts/reviewers/): Tier 1, paired Tier 2, and optional-primitive reviewers that audit generator outputs and instances. See [prompts/reviewers/INDEX.md](prompts/reviewers/INDEX.md).
- [templates/](templates/): artefact templates referenced by the method and prompts (frontmatter, daily log, archive header, plan folder convention, capability doc, instance declaration, skill template, and registers scaffold). See [templates/INDEX.md](templates/INDEX.md).
- [contracts/](contracts/): delivery capability schema, graceful degradation rules, versioning policy, presets, and runtime profiles. See [contracts/INDEX.md](contracts/INDEX.md).
- [adapters/](adapters/): runtime-specific wiring for [Claude Code](adapters/claude-code/README.md), [Codex](adapters/codex/README.md), [Antigravity](adapters/antigravity/README.md), and [GitHub Copilot](adapters/copilot/README.md). See [adapters/INDEX.md](adapters/INDEX.md).
- [worked-example/perivale-asset-management/](worked-example/perivale-asset-management/): the worked example demonstrating every method stage end to end. For reading only, not adoption.

## Licence

MIT. See [LICENSE](LICENSE).
