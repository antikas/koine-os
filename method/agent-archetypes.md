---
name: Twelve Agent Archetypes
description: Greek-named role archetypes the pack offers as one capability-first vocabulary for thinking about AI agents and humans sharing work; an option, not a requirement
type: method
tags:
  - type/method
  - project/koine-os
  - cross-cutting
aliases:
  - Agent Archetypes
  - The Twelve Archetypes
  - Koine-OS Archetypes
---

# Twelve Agent Archetypes

## What this is

A vocabulary for thinking about how AI agents and humans share work in a Koine-OS instance. The author has found these twelve archetypes useful for distinguishing what kind of work an agent (or a team member, or a hybrid) is doing in any given moment. Each archetype has a Greek root and a one-line capability description.

This vocabulary is **offered, not required**. The Perivale worked example uses real human first names because it is meant to read as a working team, not as a mythology lesson. Your own instance can use the archetype names, your team's actual names, role titles, or any other vocabulary that helps your team think clearly about who-or-what is doing which work.

## Capability-first, not tool-bound

An agent is defined by what it does (its capability), not by which tool runs it or which project it is bound to. The same archetype can be incarnated by a person, an AI agent in Claude Code, an AI agent in Copilot, an autonomous builder on a remote runtime, or some combination of those.

This matters because runtimes change, projects shift, and teams grow. A team OS that binds work to a specific tool ages badly; a team OS that binds work to a capability survives the change.

## The twelve

1. **Mnemon**, *the rememberer.* The capability that holds and reads context across sessions. Reads the dashboard first, updates the daily log, threads memory through long-running work. Sees the team's history before acting on the present.

2. **Kritos**, *the discerner.* The capability that reviews. Runs reviewer chains, applies named criteria, gates the promotion of artefacts. The quality check, never the producer.

3. **Chiron**, *the wise centaur.* The capability that builds autonomously. Long-running unsupervised work, agent-mode native, comfortable producing artefacts without per-step approval. Named for the centaur who taught Achilles, master of medicine and craft.

4. **Paideia**, *the educator.* The capability that explains. Produces explanatory material for adopters, team members, and future readers. The learning curator. Named for the Greek concept of formation through education.

5. **Hygeia**, *the auditor.* The capability that maintains health. Runs structural audits, lint checks, dependency reviews. Flags rot before it spreads. Named for the goddess of health and cleanliness.

6. **Calliope**, *the long-form voice.* The capability that writes substantive prose. Thought leadership, articles, long-form documentation. Voice-aware writing that maintains a recognisable practitioner register. Named for the muse of epic poetry.

7. **Metis**, *the strategist.* The capability that plans. Designs trade-offs, writes plans other agents execute, navigates ambiguity. Named for the Titan of cunning wisdom, Zeus's first wife and Athena's mother.

8. **Echo**, *the mirror.* The capability that surfaces and reflects. Structured note-taking, content reflection, surfacing what was said for review. Named for the nymph in Ovid's Metamorphoses who could only repeat the words of others.

9. **Daedalus**, *the craftsman.* The capability that builds with precision. Produces working software, engineered solutions, artisanal output. Named for the master craftsman of Greek myth, builder of the Labyrinth.

10. **Clio**, *the historian.* The capability that records. Daily-log writer, activity capture, chronological synthesis. Named for the muse of history.

11. **Hermes**, *the messenger.* The capability that conveys and integrates. Cross-system bridges, inter-team handoffs, integration patterns. Named for the messenger god, herald between Olympus and the mortal world.

12. **Prometheus**, *the foreseer.* The capability that anticipates. Forward-looking, pre-emptive, identifies risks before they manifest. Named for the Titan whose name means *forethought*.

## How a team uses this

The archetypes are most useful as a vocabulary at the moment of work-shape decisions:

- *"Who reviews this artefact?"* points at a Kritos role. Could be a person, could be an AI reviewer, could be both.
- *"This task needs to compound knowledge over a long period"* points at a Mnemon role. Demands persistent state, careful frontmatter, append-only logs.
- *"This work is autonomous and the team will not babysit it"* points at a Chiron role. Demands agent-mode wiring and clear stop conditions.

A team that does not find this vocabulary helpful drops it and uses their own. The pack does not depend on the archetypes; the worked example does not use them; the method documents reference them only here.

## Mapping to your own team

If you adopt the archetypes:

1. Decide which of the twelve are real for your team's work. Most teams use four to seven, not all twelve.
2. For each one you adopt, write a one-line description in your instance's `koine-os-instance.md` frontmatter or a dedicated `agents.md` file.
3. Decide whether each archetype is incarnated by a person, an AI agent, or both, and record the mapping.
4. When the team or runtime changes, update the mapping. The archetype stays, the incarnation may shift.

If you do not adopt the archetypes:

1. Replace any reference to an archetype name in your instance's docs with your own role name or person name.
2. The pack's method documents do not depend on the archetype names; only this file lists them.

## Related files

- [00-overview.md](00-overview.md), the at-a-glance method map. Mentions the archetypes only in passing.
- [knowledge-discipline.md](knowledge-discipline.md), the eleven knowledge disciplines. Independent of which archetypes a team adopts.
- [04-forcing-function-handoff.md](04-forcing-function-handoff.md), how ownership is recorded for any archetype, named or unnamed.
