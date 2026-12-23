---
name: Agent contract v0
description: A reusable declaration of agent capability, authority, evaluation, obligations, ports, and delivery binding
type: contract
version: 0.1.0
tags:
  - type/contract
  - scope/koine-os
  - scope/delivery
aliases:
  - agent contract
---

# Agent contract v0

## Vocabulary

- **Contract:** a version-controlled declaration of an agent's capability and the conditions under which it may operate.
- **Entitlement:** access granted to data or tools. Entitlement alone does not authorise an action; the action must also satisfy the applicable policy and gates.
- **Composition:** assembling an agent with its dependencies, governance, evaluation and runtime binding.
- **Suite:** a versioned set of evaluation cases with a threshold and a checksum. Evidence records an actual run and its outcome.
- **Instance version:** the version of a particular agent contract. It is distinct from the schema version in `apiVersion` and from the delivery descriptor's `contract_version`.

## Declaration

An agent contract is a YAML document with all eight top-level blocks `A` through `H`. Every field described below is required and non-empty, except `sponsor`, which may be omitted. Keep the declaration under version control. Field names are case-sensitive. The nested shapes in the example illustrate one way to express the required semantics; they do not introduce a machine schema.

### A. Fundamentals

Use Open Data Contract Standard (ODCS) aligned fundamentals: `apiVersion` is the semantic version of this contract schema; `kind` is `AgentContract`; `id` is stable, unique and never reused; `name` identifies the agent; `version` is the instance semantic version. Increment the instance major version for breaking changes. `status` is a lifecycle state. `archetype` describes capability first. `owner` is accountable, `steward` is a human with an active `dateIn` and `dateOut` tenure, `sponsor` is optional, and `provenance` records lineage.

### B. Capability

Declare `purpose`, `scope`, `skills`, `inputs` and `outputs`. A semantic change to `scope` is breaking. `skills` is a list aligned to the Open Agentic Schema Framework (OASF). Describe an input schema and an output schema, including a minimum output quality threshold.

### C. Entitlement

Declare `context_tiers` for T0 universal, T1 domain, T2 task and T3 reviewer context; `data_grants`; named `tool_grants`; `autonomy_tier` as an integer from 1 to 4 with rising oversight; `delegation_model` as the intersection of the delegator's and delegate's authority; and short-lived per-task `capability_tokens` automatically revoked at task completion.

For example, reading a supplied document is permitted when the grant and policy both allow it. Sending it outside the team without the required egress authorisation is prohibited, even if a tool can send it.

### D. Allowed use and governance

Declare `allowed_actions` using an opaque `policy` reference with `engine`, `ref` and SHA-256 `checksum`. At the tool boundary, an external policy decision point evaluates the referenced policy before the tool acts. The policy grammar is deferred. Declare `hard_invariants` with zero tolerance at every step, `soft_invariants` with a bounded recovery window, `pre_action_authorization` for financial, egress and irreversible action classes, a human `step_up_gate` for the irreversible subset, and an independent postcondition `reviewer_chain`. Declare `resource_budgets` for live tokens, cost, time and termination, and `budget_conservation` requiring the sum of child budgets to be no greater than the parent's. Enforcement across a graph remains open.

### E. Evaluation

Declare `capability_eval` and `regression_eval`, each with a version-pinned suite `path`, `sha256` and `threshold`. Set a near-perfect regression floor. Declare `graders`, `last_run_evidence` with a transcript reference and the actual outcome state, and `swap_gate`. Implementers must validate the pins and check each resolvable suite for existence and checksum. Running the suites is a separate step. This pack supplies the specification. The team supplies validation and execution. Automated CI reruns are deferred.

For certification, require affirmative independent acceptance and a pass against each pinned threshold. Bind the review and both results to the same candidate contract revision, model ID and model version. For each run, record the suite path and checksum, outcome and transcript reference. Store these details inline in, or reference the record from, `last_run_evidence`. Only drafts can have an empty run list. An unresolved pin, a missing or failed run, or an absent or rejecting review blocks certification and activation.

At activation, check that the evidence still matches the candidate. Before certifying or using a replacement model, rerun and pass both exact pinned suites on that model and obtain fresh independent acceptance. Apply this rule even when the earlier model is active.

### F. Provenance and obligations

Declare `regime_applicability` with regimes and tiers, `retention_vs_erasure` with a rule per data class, and `action_log`. The log is a signed hash chain generated during execution using an external key; it records model ID and version, policy version, every input and every policy decision. Declare a versioned `bill_of_materials` covering model, tools, data and policies, and an `oversight_statement` describing human understanding and the intervention window.

### G. Ports

Declare `inputPorts`, with each dependency referenced by `contractId`, `outputPorts` for products and actions, and `managementPorts` for observability, control and stop.

### H. Runtime binding

`delivery_binding` conforms to the authoritative [delivery capability descriptor](delivery-capability-schema.md), including its required fields, value vocabulary, degradation rules and version negotiation. Composition refuses version incompatibility or missing governance or evaluation. A conformant binding does not itself grant authority to act.

## Lifecycle and validity

The lifecycle is `draft` to `certified` to `active` to `deprecated` to `retired`. Certification requires independent acceptance and passing evidence for both pinned suites as specified in section E. A valid declaration has all required blocks and fields, a lifecycle `status`, a live human steward tenure, an integer autonomy tier in range, valid policy and evaluation subfields, and a conformant delivery binding. A valid draft is not evidence of certification or permission to operate. A missing field, expired tenure, unpinned suite, invalid checksum, incompatible binding or absent governance or evaluation makes the declaration invalid or prevents composition as applicable. A failed or unexecuted evaluation prevents certification and use of a replacement model. Version compatibility is checked against the composition layer's supported range.

## Fictional draft

This synthetic Perivale example describes a proposed agent. The suite and transcript references are illustrative and unresolved. No evaluation or review has run.

The minimal runtime has no pre-tool hook. An external runner must send requests through the policy boundary, enforce live budgets and stop execution on breach. The runner rejects duplicate document IDs. An independent reviewer checks each citation against the source document with the matching ID. If the runner cannot supply these controls, the draft cannot go live. The hashes are placeholders, not claims about files. The dates illustrate a tenure that must be checked at use time.

```yaml
A:
  apiVersion: "0.1.0"
  kind: AgentContract
  id: perivale-research-agent-001
  name: Perivale research agent
  version: "1.0.0"
  status: draft
  archetype: research synthesis
  owner: Perivale research team
  steward:
    human: Morgan Vale
    dateIn: "2026-01-01"
    dateOut: "2030-12-31"
  provenance: Created for the fictional Perivale example
B:
  purpose: Summarise supplied research for review
  scope: Internal summaries of supplied fictional research
  skills:
    - name: research-synthesis
      description: Synthesise supplied sources with citations
      oasf_skill: natural_language_processing/natural_language_generation/summarization
  inputs:
    schema:
      type: object
      required: [research_question, source_documents]
      additionalProperties: false
      properties:
        research_question: {type: string, minLength: 1}
        source_documents:
          type: array
          minItems: 1
          items:
            type: object
            required: [id, text]
            additionalProperties: false
            properties:
              id: {type: string, minLength: 1}
              text: {type: string, minLength: 1}
  outputs:
    schema:
      type: object
      required: [summary, citations]
      additionalProperties: false
      properties:
        summary: {type: string, minLength: 1}
        citations:
          type: array
          minItems: 1
          items:
            type: object
            required: [claim, source_id]
            additionalProperties: false
            properties:
              claim: {type: string, minLength: 1}
              source_id: {type: string, minLength: 1}
    minimum_quality_threshold: "All claims traceable to supplied sources"
C:
  context_tiers:
    T0: Universal team principles
    T1: Research domain principles
    T2: Summary task instructions
    T3: Independent review criteria
  data_grants: Fictional research supplied for the task
  tool_grants:
    - document-reader
  autonomy_tier: 1
  delegation_model: Intersection of delegator and delegate authority
  capability_tokens: Short-lived per task and automatically revoked on completion
D:
  allowed_actions:
    policy:
      engine: example-policy-engine
      ref: policies/research-v1
      checksum: "sha256:0000000000000000000000000000000000000000000000000000000000000000"
  hard_invariants: No access outside the task grant at any step
  soft_invariants: Resolve missing citations within one review cycle
  pre_action_authorization: Financial, egress and irreversible actions require authorisation before action
  step_up_gate: Human approval for irreversible actions
  reviewer_chain: Independent reviewer checks the completed summary
  resource_budgets: "Live tokens: 10000; cost: 1 unit; time: 30 minutes; terminate at a limit"
  budget_conservation: Sum of child budgets must not exceed the parent budget
E:
  capability_eval:
    path: evals/research-capability/1.0.0/suite.yaml
    sha256: "0000000000000000000000000000000000000000000000000000000000000000"
    threshold: "0.90"
  regression_eval:
    path: evals/research-regression/1.0.0/suite.yaml
    sha256: "0000000000000000000000000000000000000000000000000000000000000000"
    threshold: "0.99"
  graders: Independent reviewer and suite-defined graders
  last_run_evidence:
    transcript: illustrative/transcript-not-run
    candidate: example-model 1.0
    review: pending
    runs: []
    outcome: not_run
  swap_gate: Rerun and pass both exact pinned suites and obtain independent acceptance for that model version before certification or use
F:
  regime_applicability: Fictional internal research regime, tier 1
  retention_vs_erasure:
    research_inputs: Erase working copies at task end. Keep the audit copy only for the declared audit period.
    action_log: Retain the signed log and its audit copies of inputs for 30 days in restricted storage, then erase the complete task chain and copies together.
    summaries: Keep the cited summary for 90 days, then erase it.
    evaluation_evidence: Keep the synthetic transcript and outcome record for 30 days, then erase them.
  action_log: Signed hash chain generated during execution with external key, model ID and version, policy version, every input and policy decision
  bill_of_materials: "Model: example-model 1.0; tools: document-reader 1.0; data: research-set 1.0; policies: research 1.0"
  oversight_statement: A human reviews the scope and can intervene before acceptance
G:
  inputPorts:
    - contractId: perivale-research-source-001
      purpose: Supplied research
    - contractId: perivale-document-reader-001
      purpose: Read the documents supplied for this task
  outputPorts:
    - name: cited-summary
      purpose: Deliver the summary and citations to the reviewer
  managementPorts:
    - name: task-progress
      purpose: Report budget use and policy decisions to the operator
    - name: task-control
      purpose: Allow the operator to suspend or stop the task
H:
  delivery_binding:
    runtime: perivale-research
    preset: minimal
    contract_version: "1.0"
    capabilities:
      hooks:
        session_open: filesystem-polling
        session_close: none
        per_turn: none
        pre_tool_use: none
        pre_close: none
      tool_protocol: filesystem
      signal_sources:
        cs1_explicit: true
        cs2_inferred: false
        cs3_environment: false
        cs4_structured: false
      trace_visibility: none
      subagent: "no"
      t0_t1_injection: filesystem-injected-bundle
```

Keep this example in draft. Its placeholder checksums and unresolved suite references cannot establish a pass. Replace them with resolvable, verified artefacts and record both outcomes and independent acceptance before certification. Check the steward's tenure and delivery compatibility at composition time.

## Related files

- [delivery-capability-schema.md](delivery-capability-schema.md): runtime descriptor and its validation rules
- [versioning.md](versioning.md): delivery version negotiation
- [INDEX.md](INDEX.md): contracts index
