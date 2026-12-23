# Koine-OS

Koine-OS helps you build an AI coworker for a job you know well. You give it the context it needs to understand the work, tools it can use and instructions for doing the job. You can keep that knowledge when you change AI software.

If you work on your own, you can delegate parts of a recurring job without having to explain your business from scratch every time. In a team, you can share the way you do the work and the checks you rely on.

This repository contains methods, prompts and templates in plain text. You can try a review in a chat window. To put a coworker to work in your business, you supply the connections to your systems and the code that controls access.

## Start with one result you trust

Choose a piece of work you do regularly. Put a result you accepted beside an earlier draft you had to correct. Use material you have permission to share with your AI tool.

**Context comes first.** What did you know that helped you catch the mistake? Find the record that establishes the fact and explain how to tell whether it still applies. A decision in your notes might explain what you agreed to deliver. Only the delivery record can tell you whether it arrived.

**Choose the tools.** Give the coworker a way to look up the evidence it needs. Use code for calculations and hard checks. If the same inputs should always produce the same answer, write the rule once and test it. Keep permissions in the service that performs the action.

**Write a skill.** Describe how you do the job. Include which tools to call, what requires judgement and when to involve you. Put the review questions in a separate file so you or a fresh assistant can check the result independently.

Try the job in a new conversation. Give the coworker the request and the sources you chose. Keep your accepted result for comparison. If it gives the wrong answer, check whether it had the right facts and could use the right tools before changing its instructions.

## Two ways to try it

- [Check supplier payments](docs/checking-supplier-payments.md). An invoice shows a new bank account. Find which other payments need attention, including one already in the queue. The guide uses invented records and describes permission checks you can try in your own simulator.
- [Review an agreement for a fund manager's daily holdings file](worked-example/perivale-asset-management/koine-loop-run/draft-v1.md). Give the fictional firm's draft agreement to an assistant. Ask whether each team knows exactly when the file is due. Compare its answer with the [review](worked-example/perivale-asset-management/koine-loop-run/review-spec-reviewer.md) and the [agreed specification](worked-example/perivale-asset-management/koine-loop-run/final.md).

## Set up your own coworker

Use the [Agent Contract](contracts/agent-contract-v0.md) to specify a job, who is responsible for it and how to test it. The [working agreement](contracts/working-method-and-owner-gates.md) helps you decide what the coworker may do while it waits for a decision.

Keep your instructions in a project folder you control. [Point your AI tools at the same files](docs/harness-decoupling-guide.md) so that a correction is available in the next session, whichever tool you use.

Two companion projects are available separately. [koine-memory](https://github.com/antikas/koine-memory) lets you search your notes and check the original passage behind an answer. [Kanon](https://github.com/antikas/kanon-checker) checks a website against your design rules.

- [Choose a job to start with](docs/architecture-overview.md) or [interview a team lead](prompts/bootstrap-interview.md).
- [Find a drafting prompt](prompts/INDEX.md) and its [review instructions](prompts/reviewers/INDEX.md).
- [Check which sources to trust](docs/memory-and-composition-overview.md) and [explore the guides](docs/INDEX.md).
- [Browse the templates](templates/INDEX.md), [working methods](method/INDEX.md) and [technical specifications](contracts/INDEX.md).

You can adapt and share the files under the [MIT licence](LICENSE). See [how to contribute](CONTRIBUTING.md).
