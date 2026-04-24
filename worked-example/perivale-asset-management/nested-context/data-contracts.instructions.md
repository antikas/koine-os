---
applyTo: data-contracts/**
description: Context loaded when editing files under data-contracts/. Covers the register conventions, the breaking-change taxonomy, and the review pipeline.
---

# data-contracts/ nested context

Loads when the active file is under `data-contracts/`.

## What lives here

- `register.md`, the index of every active contract with its version, owner, consumer list, and last review date.
- `<product-name>.contract.md`, one file per contract. Machine-readable YAML fields plus a human-readable rationale.
- `consumer-register.md`, the consumer-to-contract mapping. Tells you who to notify on contract changes.
- `archive/`, superseded contracts with provenance headers.

## Breaking-change taxonomy

A change is **breaking** if any of the following holds:

1. A field is removed or renamed.
2. A field's type changes (for example, `decimal(18,2)` to `decimal(22,6)`).
3. A field's nullability changes from nullable to non-nullable.
4. A value domain narrows (enum removes a value, numeric range shrinks).
5. The SLA tightens (earlier cutover, stricter latency).

A change is **non-breaking** when:

- A new optional field is added.
- A field's documentation is clarified without semantic change.
- The SLA loosens (later cutover, wider latency).
- The value domain widens (enum adds a value, numeric range expands).

Borderline cases, such as changing a field's default value or changing which upstream system populates a field, are flagged to Priya for governance assessment before the review runs.

## Review pipeline

Any proposed contract change invokes the `review-data-contract` skill through the Koine Loop. See [koine-os/prompts/reviewers/method-reviewer.md](../koine-os/prompts/reviewers/method-reviewer.md) for the paired reviewer that audits the review itself.

The review produces four named outputs:

1. **Assessment:** breaking or non-breaking, with the specific rule from the taxonomy cited.
2. **Affected consumers:** drawn from the consumer register, by name.
3. **Migration path:** the steps each affected consumer follows to move to the new contract version.
4. **Rollback plan:** what happens if the change is reverted after landing.

## Owner

Callum Diaz owns the contracts register. Priya Raman owns the governance assessment of any proposed change. Contract changes approved by Callum alone are flagged by the ownership reviewer as missing the governance sign-off.
