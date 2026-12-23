---
name: Migrating from v2026.12 to v2027.01
description: Steps for adopting the working agreement, agent contract and memory model in an existing fork
type: guide
tags:
  - type/guide
  - project/koine-os
  - scope/migration
aliases:
  - Upgrading to v2027.01
---

# Migrating from v2026.12 to v2027.01

Use these steps to evaluate v2027.01 in a separate copy of your v2026.12 fork. Check the [public tag list](https://github.com/antikas/koine-os/tags) for `v2027.01`. For a published upgrade, fetch the tag in a clone of the public repository and record the commit from `git rev-parse --verify "refs/tags/v2027.01^{commit}"`. Until the tag exists, keep any trial separate from a published upgrade. Teams on v2026.04 can first use [the earlier migration guide](migrating-from-v2026-04.md). Copy and own the materials. Retain local knowledge and history.

## Prepare and adopt

1. Record the current snapshot revision and back up or commit your fork and instance-specific changes. Compare the new pack with your copy before replacing files. Keep team registers, decisions, sources and local adapters intact.
2. Bring in the updated method and contract documents and these guides, resolving local edits deliberately. Read [operational and knowledge planes](../method/operational-vs-knowledge-plane.md), the [working agreement and owner gates](../contracts/working-method-and-owner-gates.md), the [agent contract](../contracts/agent-contract-v0.md), and the updated [feedback loop](../method/05-factory-feedback-loop.md). Agree who owns live facts, review decisions and escalation.
3. Fill the working agreement for your team, retaining approvals already granted within their scope. Test an authorised action and one that requires an owner decision. Define how to handle unavailable or stale authoritative sources.
4. If you use agent contracts, map each agent's capabilities, steward, governance, evaluation and delivery binding to the contract. Keep the agent in draft until an independent reviewer accepts the candidate and both pinned suites pass. Record the model ID and version, each suite path and checksum, its result and transcript, and the review decision. Complete certification before activation and check that the evidence still matches. A replacement model must pass both pinned suites again and receive fresh independent acceptance before use.
5. Use the [memory and composition overview](memory-and-composition-overview.md) to map existing sources, derived indexes, policies and review inboxes. Keep current-state queries with their live owners. Route proposed durable claims to human review. Rebuild deterministic indexes as needed.
6. Update local indexes and links, then record the adopted snapshot revision and commit the reviewed changes in your own repository.

## Compatibility and verification

The pack remains copy-and-own markdown. Existing team knowledge, v1 delivery descriptors and runtime adapters do not need a new memory service or a shared console to continue working. The agent contract is a separate declaration. Check its delivery binding against the existing [delivery capability schema](../contracts/delivery-capability-schema.md), [degradation rules](../contracts/graceful-degradation.md) and [versioning policy](../contracts/versioning.md). Check certification and the services available in your environment.

Verify local links and indexes. Run a representative session in each runtime in use and check its declared delivery and fallback. Query an authorised current fact from its owner and test an out-of-scope request under your policy. Simulate an unavailable owner and confirm the answer does not present a dated note as current. Submit a proposed lesson and confirm a human verdict precedes promotion. Separately check a consequential action follows its approval rule. Record the source, result and any remaining gap.

## Rollback

If adoption fails, restore the recorded snapshot revision and the affected local configuration from your backup or version control, preserving team records and any decisions made during the trial. Rebuild derived indexes from the restored sources and definitions. Check runtime loading and a live read again. External actions and delivered information survive a file rollback. Assess those separately and record follow-up with their owner.
