---
name: Checking a current fact and finding an earlier decision
description: How to choose a source for an answer, verify when it was current and decide what to keep.
type: guide
---

# Check whether an answer is still true

You need to tell a colleague whether today's file arrived late. A search turns up minutes from a meeting where the team agreed to change the deadline. They explain the decision. You still need the delivery record for today.

An AI assistant can help with both parts of the job if you tell it where to look and what to do when a source is missing.

## Try it with two records

Suppose the team agrees to deliver a file by 18:00 UK time each business day. On Friday the system records receipt at 18:12 UK time. The agreement allows an exception if a supplier is late.

1. Ask the assistant for the delivery time and the source of that time. It should quote Friday's entry in the delivery system.
2. Ask which deadline applied on Friday. Check the agreement's effective date. Check whether the team approved the proposal recorded in the minutes.
3. Ask whether the exception applied. If the supplier's record is unavailable, the assistant can report that the file arrived twelve minutes after the usual deadline. It cannot tell you whether the team broke its agreement.

Run the exercise again with the delivery record missing. An answer based on Thursday's file fails the check.

## Decide where the assistant can look

The systems that record deliveries or payments own those facts. The method calls them the [operational plane](../method/operational-vs-knowledge-plane.md). Ask the system that owns a fact to look it up or calculate the result. Keep the source and the time of the check with the answer.

The **knowledge plane** holds material people need to explain decisions and apply what they have learnt. Keep a link from each explanation to its evidence. A search index helps you find a note. You can rebuild the index without changing the note.

Your team decides which sources a person or assistant may use. An answer should make it possible to check the original record. If access is refused, a matching passage in an old index gives the assistant no permission to disclose it.

## Keep useful corrections

The team could add a review question asking authors to name the source that confirms a supplier delay. Someone responsible for the agreement should decide whether the change belongs in the shared instructions. That decision gives nobody permission to publish Friday's report.

Use the [working agreement](../contracts/working-method-and-owner-gates.md) to record who decides. The [agent contract](../contracts/agent-contract-v0.md) records which tools an assistant may request and the checks it must pass. The [supplier payments example](checking-supplier-payments.md) shows how to test these limits.

## Optional tools

[koine-memory](https://github.com/antikas/koine-memory) searches Markdown files and returns passages with their sources. It can run named queries against registered databases. A query run today on a SQLite snapshot made last week still describes last week's records. Check the age of the snapshot separately.

The service has its own settings for tool access. Its bearer token admits a caller to every tool and does not distinguish people. A team that needs separate access for each person must provide that control.

[Kanon](https://github.com/antikas/kanon-checker) checks a different part of the job. If you publish the result on a website, it can flag a heading that takes too many lines on a phone. It cannot tell whether the delivery time on that page is correct.

## For engineers

When you assemble evidence for an assistant, keep a record of where it came from and which checks it passed. The following labels map those responsibilities to the layers of the design.

| Layer | What to check |
|---|---|
| L0 | Keep the original records with their dates and sources. |
| L1 | Define the terms and scope, including what counts as a delivery. |
| L2 | Build search indexes that can be replaced from the originals. |
| L3A | Choose the material a job needs when work begins or changes. |
| L3B | Filter search results to the caller's permissions and purpose. |
| L4 | Assemble the relevant passages and current readings for the task. |
| L5 | Give the assistant only what its tools can handle safely. |
| L6 | Put proposed lessons to a person for review before changing the shared record. |
| L7 | Test the outcome and correct the instructions or the source that caused a mistake. |

These labels describe responsibilities. You can start with a shared folder and the delivery system you already use.
