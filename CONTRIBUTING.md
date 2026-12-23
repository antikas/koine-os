# Contributing

Koine-OS is a snapshot of a working practitioner's team OS. The public
repository is the externalised version; the working version lives in the
author's private vault and evolves there first. New snapshots are cut
periodically.

The intended adoption model is **fork-and-own**. Clone or fork the pack
into your own repository, adapt it to your team's context, run it, evolve
it there. The public repo is a reference, not a hosted platform.

## Issues are welcome

Open an issue for any of the following:

- A real defect: an internal contradiction between two method documents,
  a reviewer prompt that does not produce useful output on a real
  artefact, a worked-example path that breaks.
- A clear question the documentation does not answer.
- A typo, a broken link, a formatting error.
- A report on what happened when you ran the pack against your own team,
  especially if something surfaced that the documentation could be
  clearer about.

Issues get read. Responses may be slow. No commitment on resolution
timeline.

## Pull requests are selectively accepted, if at all

The pack's substance moves through snapshots from the author's private
working version, not through external PRs. That means:

- PRs for typos, broken links, and obvious formatting errors will
  usually be merged.
- PRs for substantive changes (new reviewers, new method documents, new
  worked examples, restructured directories, new dependencies) will
  usually be closed with thanks and a suggestion to fork.

If you want to evolve the pack for your own context, fork it. That is
the supported path and the one the pack is designed for. Your fork is
yours; change it however you like.

## Voice and register

The pack is written in a practitioner register: first-person, specific,
opinionated, no consultant voice, no marketing copy. Contributions in a
different register will not be merged.

Concretely: no "unlock the power of", no em dashes, no rhetorical
tricolons, no bullet lists of adjectives, no "the future of knowledge
work", no sentences whose subject is the pack rather than the reader's
problem.

## How content enters the pack

Content originates in the author's private working environment and is promoted through a review ritual before being published as a snapshot. The ritual defines what qualifies for promotion and how instance-specific context is stripped. Pack instances pull from the published snapshot rather than from any private environment directly.

## Scope of the public pack

The public pack contains the runtime-neutral core, a fictional worked
example, adapters for Claude Code, Codex, Antigravity, and GitHub Copilot,
and scaffolding for plans, daily logs, learnings, and status. It does not contain:

- The author's private working vault.
- The author's private data and service configuration. The [memory guide](docs/memory-and-composition-overview.md) describes how to use koine-memory, which is available separately.
- Any derivative pack built for a specific employer.
- Any worked example from a real team.

Issues and PRs that touch those boundaries will be closed politely.

## Licence

MIT. By opening a pull request, you agree your contribution is licensed
on the same terms.
