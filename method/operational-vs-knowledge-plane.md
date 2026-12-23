---
name: Operational and Knowledge Planes
description: How to read current operational facts from their owner and retain durable understanding in shared knowledge
type: method
tags:
  - type/method
  - project/koine-os
  - cross-cutting
aliases:
  - Operational and Knowledge Planes
---

# Operational and knowledge planes

## Vocabulary

- The **operational plane** is the set of systems that hold current records and carry out work. Each fact has an owning system, such as a tracker, repository or service database.
- The **knowledge plane** is the team's collection of durable decisions, lessons and concepts.
- A **projection** is a reviewed account of what the team learned, with a reference back to its evidence.

## Choose the source for the question

For a question about current state, a count, ordering, or history, identify the system that owns the record and query it directly, or use a shared interface that sends the query to that system. Compute the answer from its records at read time. Return the source and the time or version of the read so a reader can judge freshness. A language model or a copied note cannot establish the current value.

For a question about why a decision was made, what the team learned, or how ideas fit together, search durable knowledge and synthesise the relevant sources. Cite those sources and distinguish interpretation from evidence. A question can require both modes. Retrieve the current facts from their owners, then use the knowledge sources to explain their significance.

The optional [pinax-tracker](https://github.com/antikas/pinax-tracker) is one example of a system that can own live work items and queue state. Teams can use another authoritative system. This method does not require a particular tool or a shared query interface.

## A fictional team's questions

The [Perivale Data Platform Lab](../worked-example/perivale-asset-management/README.md) is fictional. The minutes refer to a decision register outside the supplied illustration. In this extension, the team keeps work items in a tracker and decisions and lessons in shared knowledge.

Priya asks, "What is the current state of the data contract review?" The team queries the review item in its tracker using the item's identifier. The tracker returns its recorded state. The answer links to that item and states when it was read. A saved meeting note may explain an earlier decision, but it cannot establish the current state. If the team needs the sequence of transitions, it queries the tracker's history to establish the order.

Priya then asks, "What have we learned about getting data contracts reviewed?" The team searches its decision records and lessons, compares the reasons and evidence, and synthesises a response with links to the relevant records. If that response also says whether a review is open now, the team obtains that fact from the tracker at read time.

The team adds this lesson to shared knowledge.

> For a breaking change, name who will check migration progress, when they will check and who will act if it stalls. In the [governance minutes](../worked-example/perivale-asset-management/plans/2026-04-15-governance-meeting-1/minutes.md#discipline-3-contract-changes), Callum takes the follow-up with Regulatory Reporting. If migration has not progressed by the review date, the architecture team takes the escalation.

The tracker still holds the current review state. The lesson gives the next reviewer a practice to reuse.

## When a source is stale or unavailable

Check the owning system's freshness indicators and the scope of its result. If the source itself is delayed, report the last known observation and its time as stale, not as the current state. Seek the owner or a fresher authoritative source before relying on it for a current decision.

If the system cannot be reached, say the current fact is unavailable, identify the source and failed read, and retry or follow the team's recovery process. A dated note can be offered as historical context with its date and limitations, but cannot replace the missing live answer. If knowledge sources are unavailable or incomplete, say what could not be consulted and qualify the synthesis accordingly.

## Related files

- [knowledge-discipline.md](knowledge-discipline.md): practices for keeping shared knowledge useful
- [intent-readiness-separation.md](intent-readiness-separation.md): separate a decision from its operational readiness
- [project-lifecycle.md](project-lifecycle.md): retain durable reasoning as work moves into a build repository
