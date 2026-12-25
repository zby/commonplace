---
description: "A stable lesson can repay training over many uses. A rule revised after every trial may not. How to test whether a mixture keeps an advantage as computing budgets grow."
type: types/note.md
traits: [title-as-claim, has-comparison]
tags: [learning-theory, continual-learning]
---

# Learning in several forms may retain an advantage as compute grows

Suppose a review team’s model repeatedly misses a flaw in medical screening studies. It notices that a test found more cases but fails to ask whether it found a larger fraction of all cases. The team wants reviewers to ask how many people had the disease in total across thousands of papers. Meanwhile, every few papers the team revises its rule for deciding which follow-up tests count as confirmation of disease. Each revision changes how reviewers should count cases in later papers.

It might pay to train the model to ask the question and give it a written rule for answering it. Why would that division of labor survive if the team had much more computation for training?

**Our conjecture is persistent complementarity.** Consider long-running investigations where some lessons get thousands of uses and others change after only a few. We expect systems that update weights **and** revise instructions or code to retain an advantage over systems restricted to either kind of update as computing budgets grow. In the review example, we predict a meaningful gain in serious errors caught at the same limits on computation, expert time and false alarms.

## How many uses before the next revision?

Training can save the [recurring work of finding and interpreting an instruction](./one-case-for-continued-weight-updates-rests-on-the-recurring-cost-of.md). Suppose a weight update costs more to make and check than an edit to the instruction, but saves computation each time the model applies the lesson just as reliably. Training repays the difference when the savings over successive uses exceed the extra initial cost. What matters then is the number of uses **between revisions**, not the lifetime of the project.

A larger computing budget lets a team train more often. It does not give experts more time to check what else an update changed. An expert may still need to examine cases where the old behavior was right. If a written rule applies only to a short list of studies, the expert may be able to check it more narrowly. Our prediction depends on enough rules remaining cheaper to check in writing that training cannot repay the difference in just a few uses.

That expectation can fail in either direction. A targeted weight edit may be easier to verify than a sentence that [affects a whole collection of dependent instructions](./localized-retention-pays-where-change-is-sparse-in-a-matching.md). Conversely, a [reusable check in code](./rediscovery-costs-on-recurring-tasks-can-justify-gated-code-reuse.md) may cost so little to run that training never pays, even for a stable rule.

We expect new questions to keep introducing short-lived rules as others settle. A particular rule need not stay in writing. If the team saves computation or expert time this way, it can spend the savings on extra checks for missed errors. We are betting that those checks find enough errors to justify the work of choosing what to train, reconciling conflicting versions and checking their interactions. If neither resource limits useful checks, the savings alone give no reason to expect better reviews.

## What would count as an advantage?

If one system catches more serious errors but needs more expert time, neither system wins outright. Both can be on the **efficient frontier**: no other system catches at least as many errors while using no more computation or expert time and doing strictly better on at least one measure. A redundant checklist could also qualify by tying a simpler system. To test whether both ways of learning contribute, we ask for a gain at matched limits.

### What can cross from one review to the next?

Start three systems with the same model and tools. One can retain lessons only by updating weights. Another can revise both instructions and code but must keep the weights fixed. The third can do both kinds of update. The comparison groups two [representational forms](./definitions/representational-form.md) together as explicit guidance: an agent interprets an instruction and software executes a rule. The alternative is to change the weights the model combines to produce its answer.

Each system can use scratch notes while reviewing a paper. After the review, give each the same expert assessment of the paper and let it update. Then clear the working context. Keep audit logs for the investigators, but don’t feed them or the experts’ evolving rules back to the systems. Otherwise even the system restricted to weight updates could carry a written lesson into the next review.

### What would change our minds?

Choose independent sequences of papers before comparing systems. Specify what counts as frequent and infrequent reuse and the minimum share of each. Use the review team’s dated rule changes and the papers each rule applies to, not the systems’ scores, to select qualifying sequences.

Give each approach equal resources for development and tuning. For the test, fix a ceiling on false alarms, a limit on expert hours and several increasing computation budgets. Include budgets large enough for frequent weight updates but small enough that teams still have to choose which checks to run. This tests access to more computation, not a fall in the cost of a particular training method.

At each budget select the best version of each approach on separate practice sequences. Count training, revising instructions and code, retrieval, inference, checking and repair during the sequence. Let each system spend resources it saves by forgoing an update method. Compare the average share of serious errors caught on fresh sequences.

Before testing, specify the smallest gain worth pursuing and how to estimate uncertainty across sequences. We predict that the mixed system beats **each** alternative by at least that margin at **each** budget above the starting one. A shrinking lead still qualifies while it clears the margin. A well-established shortfall against either alternative at even one of those budgets counts against the prediction. An estimate too uncertain to distinguish those outcomes is inconclusive.

## Scope

A win across the tested budgets would not establish a permanent advantage. If all the rules stabilize, the workload no longer tests the proposed mechanism. If both kinds of rule persist but improvements in either training or explicit guidance erase the advantage of combining them, that counts against the conjecture.

This is a different question from where the next research investment will yield the greater return. Training could benefit most from the next year of research while tools for revising instructions remain worth maintaining. Conversely, better tools for revising instructions could pay off now even if cheaper training eventually replaces them.
