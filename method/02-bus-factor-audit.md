---
name: Stage 2, Bus-Factor Audit
description: Identify tacit-knowledge risks the OS should capture first; rank by damage-on-loss, not nice-to-have
type: method
tags:
  - type/method
  - project/koine-os
  - stage/2
aliases:
  - Bus Factor Audit
  - Stage 2
---

# Stage 2: Bus-Factor Audit

## Purpose

The productivity framing for a team OS is real but weak. The continuity framing is stronger. Teams adopt a team OS not because it saves them time, they adopt it because they can feel the risk of losing a key person.

Stage 2 converts the artefact map from Stage 1 into a prioritised list of tacit-knowledge gaps. For each gap, the team decides: capture this, or accept the risk. Both are valid answers, but they must be made explicitly.

## Two-pass audit for multi-consumer instances

The standard Stage 2 audit assumes the team's consumers are human team members. Many real instances have mixed consumers: human team members plus AI agents (Claude Code, Copilot in agent mode, autonomous builders, or coding agents loading knowledge-base content as context for related repos). The single-practitioner reference instance surfaced this pattern, and it generalises.

When an instance has agent consumers (which includes every instance that uses Koine-OS itself, every instance whose content is loaded by coding agents in development repos, and every instance where *Architecture as Context* style dual-audience artefacts are in scope), run the bus-factor audit in two passes.

### Pass 1: Human bus-factor audit

The traditional framing. For each team member, ask: *if they disappeared tomorrow, what would we lose? If they disappeared permanently, what would be unrecoverable?* Rank capturable gaps by damage-on-loss. Produce an uncapturable list explicitly.

### Pass 2: Agent consumption audit

A different question with a different failure mode. Ask: *what does this content assume a human will fill in that an agent cannot? What would be unrecoverable if the current agent skill set evolved away from current assumptions? Which artefacts are designed for agent consumption and need to survive agent model drift?*

Pass 2 surfaces gaps the human audit will not:

- **Frontmatter completeness** on files agents load as progressive context. A missing frontmatter block is invisible to a human scanner but silently degrades agent performance.
- **Index drift** where content exists but is not indexed. Humans tolerate partial indexes (they remember what is there); agents do not.
- **Cross-linking between clusters** where related content lives in multiple top-level locations. Humans follow cross-references by intuition; agents follow them only if they are explicit.
- **Dual-audience artefacts** where a document serves both human readers and coding agents loading it as context. If the document reads fine for one but not the other, the weaker consumer fails silently.
- **Skill-to-artefact pairing gaps** where a generator exists without a reviewer. Agent consumers of the generator's output cannot validate it; human consumers might catch the problem, agent consumers cannot.

### Combining the two passes

After both passes, combine the ranked lists and deduplicate. Items that appear in both passes are the highest priority; items unique to the human pass are human-facing additions to the MVO; items unique to the agent pass are agent-facing additions.

The 5-minute navigability test in Stage 3 should include at least one agent-consumer query when the instance has agent consumers.

**When to run the two-pass version:**

- Any instance where agents directly consume knowledge-base or team-OS content (the single-practitioner reference case is universal; derivative pack instances will also have this)
- Any instance where the team produces content explicitly designed for dual human and agent consumption (architecture as context artefacts, published technical content, reusable patterns)
- Any instance where the team uses a significant number of AI-authored artefacts and wants to audit whether agents can re-read their own work

**When to run the single-pass version:**

- Early-stage instances where the team has no agent consumers yet and no plan to add them
- Domain-specific instances (legal, HR, operations) where content is exclusively human-consumed

The two-pass pattern was lifted from the single-practitioner reference audit, which is the first instance to formalise it. It comes from practice, not theory.

## Inputs

- The artefact map and context gap list from Stage 1
- Willingness from the team lead to be honest about who holds what knowledge
- A block of time to do this with the team, not for them

## Activities

1. **For each team member, ask:** if they disappeared tomorrow, what would we lose? Be specific. *"They know the product"* is not an answer. *"They are the only person who knows how our churn model was calibrated and what we decided to exclude"* is an answer.

2. **For each answer, classify:**
   - **Capturable:** a process, a pattern, a template, a checklist, a set of decisions, a rationale. The OS can hold it.
   - **Uncapturable:** taste, judgment, relationships, institutional memory that cannot be written down usefully. The OS cannot hold this and should not pretend to.

3. **Rank capturable gaps by damage-on-loss:** The top of the list is the highest-value skill candidate territory. The question is not *"what would be useful"* but *"what would hurt if we lost it"*.

4. **Cross-reference against the artefact map:** The highest-value gaps are often the artefacts the team depends on but only one person can produce competently.

5. **Produce the uncapturable list explicitly:** Acknowledging openly what cannot be captured is what separates a credible OS from a wishful one. The team will trust the pack more, not less, because the pack is honest about its limits.

## Outputs

- A **bus-factor gap list** ranked by damage-on-loss
- An **uncapturable list:** explicit, so the OS does not promise what it cannot deliver
- A **priority list for Stage 3:** the top three to five gaps that the minimum viable OS will address

## Anti-patterns

- **Pretending everything is capturable:** Some knowledge is not. Relationships are not. Judgement under ambiguity is not. Acknowledging this openly is a strength, not a weakness.
- **Ranking by nice-to-have:** The question is *damage on loss*, not *marginal value when present*.
- **Ranking privately:** The team lead must do this with the team, not for them. People who are not consulted do not support the OS.
- **Over-weighting the lead's own knowledge:** It is common for the lead to map the team's gaps onto themselves. Push back: most bus-factor risk sits in mid-level contributors who have been in role for years and are not thinking about leaving.
- **Skipping because "we all know what everyone does":** Teams that think they know always find surprises in this stage. Run it anyway.

## What the Tier 1 method reviewer checks

- Are the top three to five gaps clearly named?
- Is there an uncapturable list. has the team been honest about what cannot be captured?
- Does the priority list actually drive Stage 3's MVO scope, or is MVO scope drawn from somewhere else (wish list, competitor comparison, sponsor preference)?
- Are the gaps ranked by damage-on-loss, not by nice-to-have?
- Was the team consulted, or did the lead produce this alone?

## Related files

- [01-artefact-archaeology.md](01-artefact-archaeology.md): inputs
- `templates/skill-candidate.md`. the template for prioritised gaps
- [03-minimum-viable-os.md](03-minimum-viable-os.md): the next stage, which picks MVO scope from the ranked list