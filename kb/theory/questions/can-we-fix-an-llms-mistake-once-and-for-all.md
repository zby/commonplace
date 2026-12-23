---
description: "We rely on an LLM to interpret a prompt without specifying the procedure, yet want to correct a mistake once and prevent it from recurring. What would justify that confidence?"
type: types/note.md
traits: [has-comparison]
tags: [llm-reliability, evaluation, learning-theory]
---

# Can we fix an LLM’s mistake once and for all?

We can ask a language model to find a weakness in an argument without having an algorithm for finding weaknesses in arguments. We can ask it to improve an explanation without possessing a satisfactory theory of explanation.

When the model makes a mistake, we want to fix it the way we sometimes fix a bug in a program. We want to find the faulty step, change it once and know that **the same mistake won’t recur**, even in cases we haven’t thought of yet.

We want the model to supply the part of the procedure we don’t know how to write. Can we also expect to correct that part as if we’d written it ourselves?

## What makes two mistakes the same?

Suppose we ask an agent to criticize this argument:

> Our reviewers found twice as many errors this month as last month. Our new review method must be better.

The agent points out that the reviewers may have checked twice as many documents. We tell it they checked the same number. It now accepts the conclusion. It missed the possibility that this month’s documents contained twice as many errors to begin with. The reviewers could have found twice as many while catching exactly the same fraction.

We add an instruction to the review prompt: “Before crediting a method with detecting more errors, check whether there were more errors to detect.”

Next time, the agent catches the flaw. But suppose it later credits a new screening method with detecting a disease more reliably because doctors found twice as many cases in a population of the same size. It never considers whether the disease had become more common.

We’d call that the same mistake. In both cases the agent assumed that finding more meant catching a larger fraction of what was there. **The two answers share a flaw in reasoning. Do they also share a cause?**

## When one fix covers many cases

Consider a narrower problem. A program reports the fraction of known errors a reviewer caught. We discover that one routine divides the number found by the number of documents. Every report uses that routine. We can replace the divisor with the number of known errors and verify that no path through the routine uses the document count instead.

Here we know what the faulty reports have in common: they all run the same faulty calculation. As long as they go through the corrected routine, we can rule out that particular bug. [Even in ordinary programs](../symbolic-specification-does-not-guarantee-affordable-inspection.md), it can be hard to establish that every relevant case goes through the code we changed.

A language model also runs on ordinary digital processors. There is an algorithm behind its interpretation of our prompt. But knowing how to perform every arithmetic operation in that computation doesn’t tell us [which part, if any, checks a comparison of detection rates](./how-do-llms-differ-from-interpreters-and-compilers.md#2-white-box-executor-inspectability-depends-on-usable-intermediate-rules-rather-than-exact-primitives). Adding a permanent instruction to the prompt still leaves the model to interpret the correction.

## What could we change?

One reason to want interpretability is to find out whether several failures share a cause we can correct. Perhaps the agent treats equal numbers of documents as sufficient for a fair comparison. Or perhaps it takes the user’s correction as a cue to agree. The second explanation could account for the exchange about reviewers without explaining the mistake about screening.

The two explanations [suggest a way to tell them apart](../competing-causal-theories-can-guide-distinguishing-experiments.md). Give the agent the same facts about the reviewers, once as a correction and once in the original request. Repeat both versions to check [how much answers vary under unchanged instructions](../llm-debugging-starts-with-retry-versus-rewrite-triage.md). If the agent accepts the conclusion mainly after a correction, we have a reason to investigate the effect of the exchange rather than just teaching it more about rates.

We could also change the model itself through fine-tuning or by editing its weights. Even if we locate a shared cause, we still need to [check what else the change affects](../locating-an-intervention-point-does-not-establish-safe-repair.md). We want the agent to keep raising its first, valid objection when the number of documents is unknown.

## What can we promise after a repair?

We can sometimes narrow the job we leave to the model. For example, we could ask about the quantities compared in **every** review, rather than expecting the agent to decide when to run a special check. It still has to identify what the numbers mean. If a report supplies verified counts in separate fields, a program can take over the division. That settles the arithmetic, not whether the counts measure what the writer claims.

For some uses, a measured reduction in errors is enough. We could [compare prompts and retain the one that did better](../testing-model-generated-instructions-can-yield-a-reusable-choice.md), then measure how often it misses the flaw on fresh arguments about document review and disease screening. That would give us an error rate on those cases. Even a perfect score would leave open what happens in a third field.

Which parts of the task can we take out of the model’s hands so that one fix covers every relevant case? Where we still rely on its judgment, what would justify extending that confidence beyond the cases we tested?
