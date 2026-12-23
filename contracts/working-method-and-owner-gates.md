---
name: Working method and owner gates
description: A fillable agreement for decisions, proportionate review, recovery, and release authority.
type: contract
tags:
  - type/contract
  - scope/koine-os
aliases:
  - Working agreement
---

# Working method and owner gates

## Vocabulary

- An **owner** is the person or group authorised to set strategy, approve material plans, and accept outcomes.
- A **gate** is a decision reserved for the owner or another explicitly authorised decision maker.
- A **lane** is the review and verification route selected by the scope and boundaries of the work.
- A **blind reader** is an independent reviewer given the brief, acceptance clauses, and result, without the builder's reasoning or transcript.
- A **deep batch** is a detached, reproducible check of a wider set of changes against a known base.
- A **delivery lock** is exclusive control over updating the private delivery branch while its current base is checked and the update is made.

## Adopt the agreement

This is a method for teams doing human and agent work. Fill the fields, agree the authority and limits with the owner, and adapt the checks to the actual risks and tools. It describes practices to establish, not features already deployed. Legal duties, organisational policy, and existing safety controls still apply. Do not use automatic recovery where the team cannot establish its authority, evidence, or ability to undo the change safely.

| Field | Team entry |
|---|---|
| Owner and delegate, including limits | [name or role, scope, expiry] |
| Work and boundaries | [products, records, systems, exclusions] |
| Authority already granted | [approved plan, decisions, scope and duration] |
| Lanes and sensitive boundaries | [criteria and responsible reviewers] |
| Checks and evidence location | [commands, environment, results, owner] |
| Delivery and release authority | [private branch, lock, approver, release target] |
| Recovery authority and limits | [permitted actions, excluded effects, escalation contact] |

## Decisions and owner gates

The owner sets strategy, signs off material plans, and accepts outcomes. Reuse an approval within its stated scope and continue independent work while a decision is pending. Local staging and preview are reversible working steps when authorised; they do not approve release.

Stop the dependent action and ask the owner or the named authorised delegate before production deployment, publication or external contact, use of real records of children or schools, irreversible or destructive acts, material changes to scope, cost or architecture, access or input only that person holds, and starting unapproved material work. Other decisions belong to the team within its authority. Do not request a secret in a conversation; use the team's approved access channel.

Ask once with the action, applicable rule, decision needed, cost of the options, recommendation, and a reversible default. State what can continue independently. A default does not authorise a gated action. Record the decision and its scope so later work can reuse it. For each new or changed restriction, record the owner decision, applicable policy, or demonstrated technical need and its scope; an existing control or passing test alone does not establish a mandate. Check an authorised case and a prohibited case while preserving genuine safeguards.

### Keep work moving while a decision is pending

The agent carries out the authorised work itself, including routine checks and approved private delivery steps. It does not hand those tasks to the user or ask again for permission it already holds.

When a real decision arises, ask for it asynchronously where the runtime supports that. Record the dependency, pause only the affected step and continue every independent task. When the answer arrives, apply it to the recorded step without repeating the question. A pending request grants no permission, and silence is not approval.

Stop when one of these is true:

- the requested outcome is verified;
- the user has cancelled or interrupted the work; or
- every remaining step is genuinely blocked.

When blocked, name the exact dependency, who can resolve it and what has already been done. "Waiting for a decision" alone is not enough. A cancellation covers the work the user cancelled, so separate authorised work continues unless the user stops that too.

This rule applies throughout the task in every runtime. Claude Code and Codex users can add an [optional end-of-turn check](../adapters/INDEX.md#optional-end-of-turn-check) that looks for clear breaches in the last reply. The check supports the rule and does not replace it.

## Brief and lanes

For material work, obtain approval of a brief with these six parts before starting. For a routine edit, state the intended result and a way to check it. Use the other fields when they help.

1. **Outcome and example:** [what changes for whom, with a concrete before and after].
2. **Scope:** [included work, exclusions, and binding limits].
3. **Decisions and authority:** [owner gates, approvals already held, and decisions delegated].
4. **Uncertainty and first executable probe:** [key unknown and a bounded action that can test it].
5. **Next verifiable slice and dependencies:** [smallest useful result, acceptance clauses, prerequisites, and blockers].
6. **Evidence and rollback:** [checks, evidence location, safe reversal, and its limits].

Choose the lane by scope. A sensitive boundary takes precedence over file type. Work affecting one requires a blind reader and a relevant specialist, including document and configuration changes.

| Lane | Scope and review |
|---|---|
| Direct | Documents, configuration, or a narrow correction with a covering test, outside sensitive boundaries. Check that the result meets the request. |
| Small implementation | Work within established patterns and outside sensitive boundaries. An independent blind reader checks the result. |
| Sensitive boundary | Work affecting a named boundary, such as access, personal data, payments, destructive actions, or public release. A blind reader and a relevant specialist check it. |
| Campaign | A frozen, approved set of work with its lane checks for each item and a whole-journey check at the agreed slice boundary. Changes to material scope return to the owner. |

The blind reader checks each acceptance clause separately against the delivered evidence, records pass or fail and the reason, and identifies missing evidence. A failed clause receives a bounded correction and a fresh covering check. Keep correction rounds finite and record unresolved findings for a decision or follow-up without treating them as a pass. Recheck the final change and evidence before accepting the outcome.

When the same rule has been breached twice while it was in force, require fresh evidence from real use and add a concrete preventive mechanism, such as a targeted check, hook, or safe tool default. Verify that it allows an authorised case and blocks the prohibited case. A repeated note alone is not a mechanism.

## Verification and recovery

Use blocking, hermetic checks for the changed work, with a target of 120 seconds or less. They should run without external state and produce a clear result. Run detached deep batches at an agreed cadence and at close. Record the exact base, changes, environment, command, and result. If a batch fails, reproduce the failure against a known green baseline and isolate the responsible change before recovery. A failure without a reproducible cause remains open.

Automatic recovery is limited to authorised private delivery, a verified first-parent history, unchanged concurrent state, and effects that can safely be undone. A revert of repository content does not undo external effects. Hold recovery if history, authority, dependencies, or the effect of reversal is uncertain, or if another change has advanced the base. Continue independent work and escalate only a genuine owner gate.

For a proven culprit, prepare a targeted revert in a detached checkout. For this procedure the merge must have exactly two parents. Verify that parent one was the private branch tip and parent two introduced the change. In that case, `git revert -m 1 <merge>` keeps the first parent's line of development. Hold if the parent roles are unclear. If the revert conflicts, set the conflicted attempt aside. Start a clean detached checkout at the same verified tip and reverse only a proven dependent tail, in reverse order through the culprit. Do not remove unrelated work. Require the identical deep check to pass on the proposed revision before any push. Keep private delivery on hold if it fails or cannot complete. Under the delivery lock, check the exact current private base and verify that it still matches the proposal's base before a non-force push of the verified private revert. If it changed, hold and reassess.

Once the remote revision is verified, assign a new builder at the highest authorised tier to the repair. Start the builder in a fresh worktree at the verified post-revert revision. Give that builder the original brief, the reverted diff, and bounded evidence of the failing batch, without the earlier builder's transcript. Require a new correction and independent verification against each acceptance clause. Escalate only decisions that fall within a real owner gate.

## Release

Record an immutable release ref and its exact commit SHA. Preview can inform the decision, but approval must name the exact SHA and release target independently of preview. If the candidate changes, obtain approval for the new SHA. Verify the approved SHA and relevant checks at release; local staging or a previous approval does not authorise a different candidate.

## Worked example

Perivale's fictional team wants a clearer internal handover template. The owner has approved a plan to revise the template and run local checks, with no external contact.

1. **Outcome and example:** a handover names its next action. A blank action becomes "confirm the valuation date".
2. **Scope:** change the template and its local checks. Exclude real client records and publication.
3. **Decisions and authority:** the team may stage and review the revision. The owner decides any public release.
4. **Uncertainty and first executable probe:** check whether the template's existing link test finds a deliberately broken local link.
5. **Next verifiable slice and dependencies:** add the action field and check that a synthetic handover can be completed and the link test passes.
6. **Evidence and rollback:** record the check and diff. Restore the prior template if the change causes trouble, provided no external effect has occurred.

The team treats the document change as direct work, verifies the synthetic handover, and stages it locally. A request to publish it is a separate owner gate. The team asks for a decision naming the candidate SHA, target, cost, recommendation, and default of keeping the draft private. Approval for the local revision does not cover publication.

## Related files

- [INDEX.md](INDEX.md): contracts index
- [../method/00-overview.md](../method/00-overview.md): the adoption method
