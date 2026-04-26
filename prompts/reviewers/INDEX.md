---
name: Reviewer Prompts Index
description: Index of the runtime-neutral reviewer prompts in the Koine-OS pack; seven Tier 1 reviewers plus four optional-primitive reviewers
type: index
tags:
  - type/index
  - project/koine-os
aliases:
  - Reviewers Index
---

# Reviewer prompts

Runtime-neutral reviewer prompts. Reviewers run paired with a generator (per the Koine Loop) or as Tier 1 audits against an instance.

## Tier 1 reviewers

These seven are the universal Tier 1 set. Every Koine-OS instance runs them.

- [method-reviewer.md](method-reviewer.md), audits compliance with the Koine Loop, plan-before-generator, durable drafts, paired-reviewer-present, explicit output paths
- [ownership-forcing-function-reviewer.md](ownership-forcing-function-reviewer.md), audits named owners, deputies, forcing-function cadence, first-cycle audit trail
- [knowledge-discipline-reviewer.md](knowledge-discipline-reviewer.md), audits the eleven knowledge disciplines on an instance
- [context-architecture-reviewer.md](context-architecture-reviewer.md), audits root context size, INDEX coverage, the five-minute navigability test
- [runtime-neutrality-reviewer.md](runtime-neutrality-reviewer.md), audits leakage of runtime-specific syntax across neutral surfaces (method, prompts, templates)
- [writing-quality-reviewer.md](writing-quality-reviewer.md), audits AI fingerprints, practitioner voice, credential calibration, prior art
- [plain-language-reviewer.md](plain-language-reviewer.md), audits adopter-facing content for assumed-knowledge issues; asks "can a non-AI-native reader follow this"

## Optional-primitive reviewers

Lifted into Tier 1 when the instance adopts the corresponding optional principle.

- [org-neutrality-reviewer.md](org-neutrality-reviewer.md), audits whether artefacts assume a specific org chart, regulatory context, or institutional shape
- [unilateral-usability-reviewer.md](unilateral-usability-reviewer.md), audits whether a single practitioner can adopt the pack without org-wide buy-in
- [cycles-first-class-reviewer.md](cycles-first-class-reviewer.md), audits whether ongoing cycles are first-class citizens in plan files
- [findability-register-reviewer.md](findability-register-reviewer.md), audits compliance with the findability-by-register optional principle

## Where to next

- The generator prompts these reviewers pair with live in [../](../). See [../INDEX.md](../INDEX.md).
- The Koine Loop convention that pairs them lives in [../../method/the-koine-loop.md](../../method/the-koine-loop.md).
