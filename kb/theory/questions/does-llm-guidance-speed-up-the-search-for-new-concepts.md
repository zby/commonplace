---
type: types/note.md
description: "Does LLM guidance help solve problems that would otherwise time out, or only speed up easy cases? What promising lines of inquiry does it miss?"
tags: [learning-theory, discovery, evaluation, goal-prioritization]
---

# Does LLM guidance speed up the search for new concepts?

A team needs a rule for identifying duplicate payments. It can check the final rule against independently investigated cases kept out of the search. That measures performance on those cases, not correctness on every future payment. **Would asking a language model where to look help the team find a rule that passes the check before the next release?**

A model might suggest looking for buyers who tried again after a charge succeeded but before confirmation arrived. Or it might simply suggest comparing the buyer's record of events with the bank's. The first supplies a candidate concept: the interval between success and confirmation. The second [directs attention](../open-ended-improvement-allocates-search-before-evaluation.md) to evidence that could help someone discover it.

## When does guidance make a practical difference?

[Exhaustive search](../generate-and-verify-reaches-any-finite-configuration.md) eventually tries every finite candidate in the chosen representation if each gets its turn. A deadline makes the order matter. Can a model bring useful candidates forward enough to repay the time spent consulting it and investigating its leads?

The comparison is with what the team would otherwise do, using the same evidence, budget and standard of success. Beating enumeration might still mean losing to a simple rule of thumb. And a shorter average search among solved cases could conceal a shift toward solving only the easy ones. **Which problems get solved in time only with guidance, and which only without it?**

It is easier to observe guidance than to measure its contribution. In [one Commonplace revision](../evidence/commonplace-revision-used-theory-guided-computational-search.md), a model used retained theory to propose changes and a person judged their fit. The episode does not tell us how long an equally useful result would have taken without that help.

Large-scale open-problem runs raise the same question at higher stakes. In OpenAI's `openai/math` repository, "the model was posed approximately 4,000 problems" ([OpenAI math repository](../../sources/openai-math-repository.ingest.md), verbatim) under a fixed procedure averaging "three hours of ChatGPT Pro thinking compute" ([OpenAI math repository](../../sources/openai-math-repository.ingest.md), verbatim) per result — including a claimed proof of the Extended Riemann Hypothesis for Dedekind zeta functions — yet the self-reported catalog leaves open how much depended on problem selection, exceptions to the fixed procedure, or unformalized steps, since "The repository has ~42% top-line results formalized" ([OpenAI math repository](../../sources/openai-math-repository.ingest.md), verbatim).

## What does the guide miss?

A familiar idea may be a stepping stone to an unfamiliar one. It can also keep the search circling among [variations the model already favors](../manifold-arguments-bound-llms-as-generators-not-generate-and-verify.md). When does reserving time for a broader search uncover a line of inquiry the model would have neglected?

A proposal the guide never suggested and one the judge rejected are different losses. [Independent follow-up](../a-search-controller-is-tested-by-what-it-brings-to-stronger-evaluation.md) might reveal that either was worth pursuing, perhaps only after another idea supplied a missing prerequisite. That tells us where to look for missed opportunities, not whether guidance saved time overall.

## Who supplied the distinction?

There are two ways to get to a useful rule sooner. If the team has already defined the interval between payment and confirmation, the model can suggest which thresholds to try first. If nobody thought to measure the interval, the model could instead propose a new quantity. The first changes the order of the search. The second changes which rules the team can express with its measurements.

How much of the apparent speedup depends on [choices people made in advance](../evidence/six-reported-self-improvement-paths-expose-bounded-redesign-surfaces.md)? If the reporting tool offers only totals per day, can the model [describe a new measure in words](../unformalized-improvements-need-a-pre-formal-stage-in-the-loop.md) and work out which events it needs to record?

For a system with fixed weights, a quick answer might reflect an idea already familiar to the model. A timeout does not tell us whether the system lacked a usable formulation in [words or code](../definitions/representational-form.md#applying-the-labels) or simply needed longer to find one.

Across a series of problems, would updating weights on earlier cases help the system find **new** concepts sooner on later ones? How could we distinguish that gain from [reducing the cost of using a concept already found](../one-case-for-continued-weight-updates-rests-on-the-recurring-cost-of.md)?

This question holds the check fixed. Whether a model can [judge a claim when the evidence is incomplete](./can-an-llm-judge-an-unfamiliar-claim-without-a-decisive-check.md) or [recognize uses beyond the original objective](./can-an-llm-recognize-a-useful-new-concept.md) is a separate matter.
