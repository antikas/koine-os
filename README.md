# Koine-OS

A runtime-neutral operating system for small expert teams running with AI
assistants. Ships as a pack: method documents, prompts, reviewers,
templates, and adapters for Claude Code and GitHub Copilot. Built for
copy-and-own adoption.

## The name

*Koine* (Κοινή, "common") was the shared Greek of the Hellenistic world
after Alexander. It was the everyday register that carried contracts,
letters, and the New Testament across the eastern Mediterranean for
centuries. It is still the liturgical language of the Greek Orthodox
Church today. The name was chosen because the pack is a shared working
register for teams doing expert work with AI, and because a shared
working language that has carried meaning across centuries is the
right ancestor for a team OS.

## What this is

A pack of method documents, generator prompts, reviewer prompts,
templates, and adapters for small expert teams running with AI
assistants. It assumes one senior practitioner plus a few collaborators,
human or AI, and does not assume a specific platform, org chart, or
tooling stack.

The pack ships:

- A set of method documents. The numbered documents walk through
  artefact archaeology, bus-factor audit, minimum viable operating
  system, forcing-function handoffs, and the factory feedback loop.
  Three thematic documents sit alongside them: knowledge discipline,
  the Koine Loop, and intent-readiness separation.
- Generator prompts and reviewer prompts. The generators produce
  artefacts. The reviewers catch the common failure modes before they
  land.
- Templates and adapters. The templates are skeletons you can fill in.
  The adapters wire the same core to Claude Code and to GitHub Copilot.
- A worked example. A fictional Perivale Asset Management Data
  Platform Lab runs end-to-end through the pack and shows every piece
  working together.

The pack is author-coloured in places. The twelve agent archetypes that
appear in the worked example carry Greek names (Mnemon, Kritos, Chiron,
and the others). Each archetype is explained by what it does, and the
naming is offered as one instantiation of the capability-first agent
model, not as a required vocabulary. Replace the names with your own in
your fork if that reads better to your team.

## What this is not

- Not a product or a platform. There is nothing to host and nothing to
  install.
- Not a prescriptive framework. The method documents are opinionated in
  specific places and silent in most others.
- Not a training course.
- Not a complete methodology. The pack covers team operating
  disciplines for AI-assisted knowledge work and is silent on functional
  craft.
- Not evangelism. If you already have a working way of running your
  team, do not adopt this just because it exists.

## How to adopt

- Clone or fork this repository into your own. The supported model is
  ownership of a copy, not a dependency on this upstream.
- Run the bootstrap interview prompt
  (`prompts/bootstrap-interview.md`) against the person or small group
  who actually does the work. It produces an artefact map of what your
  team already makes.
- Pick one method discipline to try first. Artefact archaeology or the
  minimum viable operating system are the usual entry points. Do not
  adopt every discipline at once.
- Evolve your fork where the pack does not fit your context. Do not
  wait for upstream. The public repo is a snapshot, not a platform.
- If you find a real defect, open an issue. See
  [CONTRIBUTING.md](CONTRIBUTING.md).

## Where to start

The repository is small. Each major directory carries an `INDEX.md` that lists its files with a one-line description.

- [method/](method/), the nine method documents. Start with [method/00-overview.md](method/00-overview.md) for the at-a-glance map; the rest are listed in [method/INDEX.md](method/INDEX.md).
- [prompts/](prompts/), runtime-neutral generator prompts. The entry point for a fresh adoption is [prompts/bootstrap-interview.md](prompts/bootstrap-interview.md). Full list in [prompts/INDEX.md](prompts/INDEX.md).
- [prompts/reviewers/](prompts/reviewers/), six Tier 1 reviewers plus four optional-primitive reviewers. See [prompts/reviewers/INDEX.md](prompts/reviewers/INDEX.md).
- [templates/](templates/), artefact templates referenced by the method and the prompts: frontmatter, daily log, archive header, plan folder, instance shape, stage outputs, plus the skill-template and registers-scaffold subfolders. See [templates/INDEX.md](templates/INDEX.md).
- [adapters/claude-code/](adapters/claude-code/) and [adapters/copilot/](adapters/copilot/), runtime-specific wiring. Start with each adapter's `README.md`.
- [worked-example/perivale-asset-management/](worked-example/perivale-asset-management/), a fully-worked synthetic instance demonstrating every method stage end to end.

## Licence

MIT. See [LICENSE](LICENSE).
