---
description: "Would combining training with written instructions and code still help as computing budgets grow? A review experiment separates that prediction from which route matters more."
type: types/note.md
traits: [title-as-claim, has-comparison]
tags: [learning-theory, continual-learning]
---

# Combining training with written methods may keep an advantage as compute grows

**We expect teams that can both train their model and revise instructions or code to outperform teams restricted to either route.** Consider long investigations that require recurring judgments and frequently revised rules. Start with the same model and hold expert hours fixed. Our conjecture is that the advantage persists as computing budgets grow over a range where useful checks still compete for computation and expert attention.

## A test case for the conjecture

Suppose a team reviews thousands of screening studies. Reviewers need to catch a misleading comparison. A test can detect more cases while detecting a smaller fraction of the cases present. One study reports that a new test detected 90 cases where the old test detected 80. If the new test found 90 out of 120 and the old one found 80 out of 100, the detection rate fell from 80% to 75%.

Suppose the starting model often misses this error. The division is easy to automate. Recognizing which counts in a paper belong in the denominator can take judgment. The team also keeps discovering how different archives label the follow-up tests that confirm a case. Every few papers it revises its instructions for locating those results. The standard for confirmation stays fixed.

The team could train the model to recognize a missing denominator, write down where to find the test results and let a program do the arithmetic. Would it catch more serious errors this way?

## How many uses before the next revision?

Why wouldn’t a larger computing budget let the team train on every correction? Experts still have the same number of hours to check what else an update changed. If a correction fits one instruction and the team knows the few places it affects, checking a written rule [can stay local](./localized-retention-pays-where-change-is-sparse-in-a-matching.md). By the time experts finished checking a model update across many tasks, the rule might have changed again. Getting it right sooner could prevent an error on the very next paper.

Why train at all if the team can afford longer instructions? Suppose reviewers must recognize the same mistake across thousands of papers that describe the results in different ways. Training might save the [work of finding and interpreting the right instruction](./one-case-for-continued-weight-updates-rests-on-the-recurring-cost-of.md) on every review. Training might also help the model spot a misleading comparison when nothing prompts it to look up the instruction. A short reminder that works just as well would weaken the case for training.

At equal reliability, training repays its extra computation over a written instruction when the savings across uses exceed the extra computation for preparing and checking the update. Count uses until the rule changes or retires. If one update teaches several rules, count the savings across all of them. For steps the team can specify exactly, [a program may undercut both alternatives](./with-intermediate-setup-and-per-use-costs-training-wins-only-at.md).

Combining the routes could save expert hours by avoiding repeated training on local corrections and save computation by avoiding repeated explanation of stable judgments. Experts could investigate disputed cases and the model could check more papers against their appendices. We conjecture that these extra checks will catch enough errors to justify the work of choosing what to train, reconciling versions and checking interactions.

## What would count as an advantage?

The test asks how much each way of passing on new methods adds when a team can already use the other.

### What can cross from one review to the next?

Three systems start with the same model and tools. One can retain new lessons only by updating weights. Another can revise instructions and code while keeping the weights fixed. The third can do both.

An agent interprets an instruction and software executes a rule. The two [representational forms](./definitions/representational-form.md) differ in how the system uses what the team wrote. We group them together to measure the value of passing on methods outside the model’s weights. This test cannot isolate their individual contributions.

All three systems receive the same study criteria and can use scratch notes while reviewing a paper. After each paper, experts give all three the same assessment and a chance to update. Investigators then clear the working contexts. They keep review logs and the original review team’s search instructions out of reach. Each system keeps only the updates its route allows. Otherwise the system restricted to training could look up a written lesson on the next paper.

### Which comparisons count?

Choose independent sequences of papers before comparing systems. Specify what counts as frequent and infrequent reuse and the minimum share of each. Include recurring judgments that the starting model struggles with and for which the team has no reliable program. To estimate how often each rule was used before it changed, match the original team’s dated instructions to the papers they applied to.

Hold the starting model, expert hours and allowable false alarm rate fixed. Use a low reference budget where frequent training is unaffordable. Choose several larger budgets that permit frequent training but still force choices among useful checks. Fix these budgets before testing. For example, on practice sequences identify extra checks that uncovered serious errors and set the upper budget below the cost of running them all with the starting system.

Give each approach equal resources for development and tuning. At each budget select its best version on separate practice sequences.

### What would change our minds?

Count an error as serious if it would change a study’s conclusion. Have independent reviewers identify such errors on fresh sequences, including kinds the team never trained on. Measure what share of those errors each system catches.

Count computation for training, editing, retrieval, inference, checking and repair. Charge expert time spent checking proposed updates against the same limit for all three systems. Each system can spend its entire budget on the activities available to it.

Before testing, specify the smallest worthwhile gain in the average share of serious errors caught and how to estimate uncertainty across sequences. We predict that the mixed system beats **each** alternative by at least that margin at **every** selected budget above the reference budget. Even a positive lead counts against the prediction if it falls reliably below the margin in one comparison. An estimate too uncertain to distinguish those outcomes is inconclusive.

## Which route matters more?

A lead over both alternatives leaves open which restriction hurts more. Suppose the mixed system catches 90% of serious errors, the system using instructions and code alone catches 85% and the system using training alone catches 70%. Losing training costs five percentage points. Losing instructions and code costs twenty. Swap the two restricted systems’ results and the larger loss switches sides. The mixed system still leads its closest competitor by five points.

Commonplace is a project on how people and agents organize research. Its [research program](../articles/research-program.md#what-would-change-our-minds) asks which loss is larger as **starting models get stronger**. All teams there can keep observations and scores. The outcome is how many useful conclusions survive independent scrutiny and help later work. [That comparison](./questions/will-stronger-models-dissolve-off-weights-improvements.md#which-loss-would-hurt-more) could favor training even if combining the routes keeps paying here.

## Scope

A win across these budgets would not establish a permanent advantage or tell us where the next research investment will yield the greatest return.

A workload qualifies only if it includes both recurring judgments and frequently revised rules. Once the sequences and budgets qualify, keep them in the comparison. If extra computation automates enough verification to make frequent training cheap, or the team discovers how to program a check it previously had to train, a lost lead still counts against the prediction.
