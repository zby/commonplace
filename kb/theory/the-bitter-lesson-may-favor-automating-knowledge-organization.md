---
description: "Why spend more computation reorganizing a wiki when a model could learn which relationships matter? A conjecture about how the results of one search could improve the next."
type: types/note.md
traits: [title-as-claim, synthesis, has-external-sources]
tags: [discovery, learning-theory, improvement-loop, self-improving-systems, continual-learning]
---

# The Bitter Lesson may favor automating knowledge organization over abandoning it

Why spend years deciding which concepts belong in a knowledge base, how to classify findings and which relationships to record? Train a model on the material and let it discover for itself which relationships matter. Its weights may encode distinctions that none of us would have thought to write down.

That’s one possible reading of [Richard Sutton’s *The Bitter Lesson*](../sources/sutton-the-bitter-lesson-original-essay.ingest.md#quotes). Sutton argues that methods such as search and learning win in the long run because they can keep exploiting more computation. If each new field requires experts to design a classification and each surprise sends the agents back to those experts for a revision, more computation won’t relieve the team of that dependence.

But why give up the classification rather than the job of designing it? [How a team discovers a useful distinction and where it retains it](./the-bitter-lesson-selects-production-methods-not-representational.md) are separate questions. Agents could use computation to discover explicit ways of organizing knowledge: a grouping of reports, for example, or a rule for choosing which reports to read together.

Our conjecture goes beyond Sutton’s argument. As more computation becomes available, **agents could discover more problems by improving a shared organization of the evidence than by organizing it afresh for each investigation.** A comparison found once can serve several later inquiries. A better way of finding comparisons can be tried on the entire collection. Both advantages depend on later investigators making use of what earlier ones left behind.

## A failed classification can supply a test for another investigation

Imagine a team studying an assistant that warns people about missing equipment. A program scores each warning for timeliness. An agent suspects that a warning comes too late if the person in charge has already left home. It groups reports on a wiki page by whether the warning arrived before or after departure.

In [two reports about a choir short of a stool](./a-knowledge-base-can-organize-proposals-for-its-own-reorganization.md), the director had already left when the warning arrived. Yet one warning helped. A singer still at home had also received it and brought a stool. A second agent looking for exceptions could regroup the reports under a new question: *Could anyone who received the warning still act?*

The first grouping put two cases together that the second separates. A reviewer with time to check two scores but not to search a season’s reports can now ask whether the scoring program distinguished those cases. The earlier agents were trying to find a deadline. They left behind a test of the program.

That saves a search before one rehearsal. More computation might make the search cheap enough to repeat every time. Why expect the value of keeping the comparison to grow too?

## One comparison can suggest where to look in thousands of reports

Suppose both warnings earned full marks. An agent looking back at the episode might propose a way to find blind spots in other tests:

> Put cases together when they earned the same high score but turned out differently in use. Ask what the test treated as interchangeable.

Applied to backup software, the instruction might bring together two backups that passed every file check. One restores a working database. The other contains files copied at different stages of an update and won’t load. The comparison suggests testing whether a backup can be restored. It doesn’t establish the cause of the failure. A mistyped password could also explain a failed restore.

The opportunity grows when a collection keeps acquiring new reports **and** investigators keep discovering new ways to compare them. Each new comparison rule can send agents back through old reports looking for problems nobody thought to investigate when those reports were filed. Each new report can challenge an old rule. If one search uncovers a defect in a widely used test, every investigation that relied on that test becomes a candidate for review.

We supplied the instruction in this example. Could agents [propose their own alternatives](./questions/does-llm-guidance-speed-up-the-search-for-new-concepts.md) and [judge which ones travel to unfamiliar tasks](./questions/can-an-llm-recognize-a-useful-new-concept.md)? They could start with cases that earlier investigators have diagnosed. Hide the diagnoses from fresh reviewers, show them the cases each instruction selects and see which errors they rediscover.

That exercise can screen proposals, but searching harder may just find instructions tailored to the archive. The stronger test is what agents uncover on new work. Independently confirmed failures there could supply new cases for the next round of search.

## Why not leave all of this to the weights?

A trained model might notice that a database restore and a rehearsal raise a similar question without retrieving a single instruction. It can use many relationships at once without naming them. And training offers a general way to adjust weights in response to error. When a team misses a discovery, [which link, grouping or instruction should it change](./credit-assignment-without-a-chain-rule-is-a-debugging-problem.md)?

An explicit rule gives investigators a place to start. If the backup cases never appeared together, did the rule exclude one, or did the agent never try the rule? Investigators can inspect the selected records, change one condition and replay the selection. Comparing two model versions can also reveal a difference in behavior. With the written rule, the team can additionally give either model the exact same proposed change to try.

That advantage has limits. The team still has to locate the relevant rule. Old groupings may obscure better ones, and a change that helps with one test may hurt another. If agents can’t identify and retire unhelpful arrangements, maintaining the wiki may consume the computation it was supposed to save.

## What would count against the conjecture?

Consider one application: finding flaws in tests. Give three teams the same fixed model, reports, initial comparison method and budgets for computation and human help. All can retain their verdicts and supporting evidence and search the original records. What varies is whether they can also pass on arrangements of cases and ways of constructing them.

- One team assembles comparisons anew for each investigation.
- A second can also keep and reuse the groupings its starting method produces.
- A third can keep the groupings and revise the method that proposes them.

Let each team spend whatever it saves on further investigation. Charge for proposing, checking, finding and pruning groupings as well as pursuing false leads. Give no team hints about which distinctions to try. Judge the methods by [what they bring to further investigation](./a-search-controller-is-tested-by-what-it-brings-to-stronger-evaluation.md): on fresh tasks, how many distinct flaws can independent reviewers reproduce?

Comparing the first two teams tests the value of reuse. Comparing the last two tests the value of revising the method. If the first team keeps matching or beating the third as budgets rise, that counts against our conjecture for this work. If the third beats the first but not the second, we have a case for reuse without a case for spending more on method revision.

## Scope

The argument requires records rich enough to challenge earlier judgments. No arrangement of pass counts can recover who received a warning. And if agents need a person to [supply each productive new distinction](./a-bootstrap-fits-the-bitter-lesson-only-if-learning-outgrows-it.md), the experiment hasn’t shown how to automate that part of inquiry.

The comparison holds weights fixed. It cannot tell us whether [further training would yield more discoveries](./questions/can-a-fixed-model-create-and-use-concepts-stated-outside-its-weights.md#unsettled). A model might learn better ways to propose and evaluate groupings while the resulting comparisons remain available to everyone in the wiki.
