---
name: Harness Decoupling and Tool-Server Safety
description: How Koine-OS keeps logic, enforcement, and tools apart across swappable execution lanes behind one harness port, with least-privilege tool-server safety boundaries
type: method
tags:
  - type/method
  - project/koine-os
  - cross-cutting
aliases:
  - Harness Decoupling
  - Logic Enforcement Tools
---

# Harness decoupling and tool-server safety

## Vocabulary

- **Logic** is the deterministic spine of a workflow: the steps, their order, the rules that decide what happens next, and the evidence each step produces.
- **Enforcement** is the set of gates, guardrails, validators, schemas, and tests that check prerequisites and evidence, then pass or refuse without carrying the workflow sequence.
- **Tools** are the external or variable execution mechanisms a workflow uses to act, such as agent harnesses, shells, package managers, trackers, file systems, model providers, and host operating systems.
- **Harness port** is the adapter interface through which a workflow invokes an agent execution lane without knowing which runtime or SDK backs it.
- **Tool server** is an external service that exposes named, typed operations to a bounded session and checks every call against policy outside both the model and the harness.

## Three layers

Every human-agent workflow and delivery system stays maintainable when three layers are kept strictly apart:

1. **Logic** defines what the system does: the steps, their order, the rules that decide what happens next, and the evidence each step produces. It is written once and stays unchanged wherever compatible adapters supply the capabilities it requires.
2. **Enforcement** checks that the logic may proceed and that its invariants held: gates, guardrails, validators, schemas, and tests. Enforcement inspects prerequisites and evidence, then passes or refuses. It never carries the workflow sequence itself.
3. **Tools** are the external or variable mechanisms the logic uses to act: harnesses, shells, package managers, trackers, file systems, model providers, and host operating systems. The logic reaches a tool only through an adapter interface chosen from configuration and declared capabilities.

An operating system, harness, or tool may appear in logic only when it is the domain subject being modelled as data (for example, a compatibility analyser deciding what advice to present). It never appears in logic as the branch that chooses how the system itself executes; mechanism selection stays behind the port.

Apply the **first-sentence test** before writing code or a plan: starting at the first sentence of any design with external boundaries, sort each sentence into the layer it belongs to. A sentence naming a step, order, domain rule, or required evidence belongs to logic. A sentence naming a check, schema, or pass/fail gate belongs to enforcement. A sentence naming a shell, harness binary, package-manager flag, path form, or host operating system as an execution mechanism belongs to a tool adapter and its tests. An execution mechanism named in logic is a defect at that sentence, and a workflow that forks its logic per runtime has already drifted.

**Adapters are not decoration.** Create a port only at a real boundary: external integration, implementation variance, policy boundary, side effect, or test-substitution seam. Do not wrap stable pure logic or an ordinary internal library call merely to add layers.

## Swappable execution lanes

A multi-runtime workflow separates orchestration from execution: one tracker, one coordinator, and multiple interchangeable execution lanes. Expensive judgment orchestrates and reviews; interchangeable executors perform the bounded work.

All execution lanes sit behind one **harness port**. The interface states what needs doing rather than how a vendor tool does it: spawn this seat with this brief, run this verification command, claim this item, or return this structured evidence. Configuration and each runtime's declared capability descriptor select which lane backs the port (for example, an agent CLI or an SDK runner).

Because the workflow speaks only to the harness port:

- The same task workflow runs across different agent lanes without forking its logic.
- Adding a new runtime means writing or selecting a compatible adapter and declaring its profile under [../contracts/delivery-capability-schema.md](../contracts/delivery-capability-schema.md), not editing the workflow.
- When a chosen lane lacks a capability (such as a per-turn hook or subagent isolation), the composition layer applies the declared fallback in [../contracts/graceful-degradation.md](../contracts/graceful-degradation.md) instead of adding a runtime-specific branch to the logic.

## Tool-server safety

Interactive developer sessions often run with broad local shell and filesystem access. Bounded or unattended roles require a stricter boundary so an instruction error or prompt injection cannot bypass policy.

In a bounded or unattended session, the runner gives the assistant no built-in shell or direct repository file tools. Instead, the assistant acts only through a typed **tool server** (for example, launched over standard input and output or exposed over a scoped protocol connection):

- **Named operations only.** The session calls explicitly declared, typed operations rather than arbitrary shell commands or raw filesystem paths.
- **Policy checks at the server boundary.** The tool server validates every read and proposed write against the active policy and role scope before anything reaches a durable record.
- **Staged decisions outside the session.** Actions that require a person's approval are staged as proposals and processed by the runner separately from the session that proposed them. The proposing session finishes without holding approval credentials or mutating protected state directly.
- **Least-privilege tool scoping per connection.** Each runtime connection exposes only the specific tools required for that seat (for example, through an explicit per-connection tool allowlist as documented in [../adapters/antigravity/README.md](../adapters/antigravity/README.md)).

Because enforcement sits in the tool server and runner outside both the model and the harness, swapping the underlying model or agent harness does not weaken or alter the safety boundary.

## Related files

- [instruction-inheritance.md](instruction-inheritance.md): four-layer instruction stack and shared skills across runtimes
- [the-koine-loop.md](the-koine-loop.md): the plan, generate, review, revise operating loop
- [../adapters/INDEX.md](../adapters/INDEX.md): concrete runtime adapters wired behind the harness port
- [../contracts/INDEX.md](../contracts/INDEX.md): delivery capability schema, graceful degradation, presets, and runtime profiles
