---
type: types/note.md
description: "With the same judge and budget, does a language model bring useful ideas to trial sooner? Which lines of inquiry does it leave unexplored?"
tags: [learning-theory, discovery, evaluation, goal-prioritization]
---

# Does LLM guidance speed up the search for new concepts?

Suppose engineers can test whether a proposed way of grouping software failures predicts which ones will recur after a patch. What they lack is a useful grouping. They have time to try only a few before the next release. **Would asking a language model where to look help them find one in time?**

Keep the test the same. The question here is what reaches it, and when. [Can an LLM recognize a useful new concept?](./can-an-llm-recognize-a-useful-new-concept.md) asks what happens when we give the model the proposals instead.

## Where could guidance save time?

The team might start by grouping failures by the component that reported the error. A model might suggest looking across components at what happened just before each failure. Did the failures that survived the patch all follow an interrupted update?

There are two possible contributions here. The model might propose the useful distinction directly. Or it might [direct attention to a comparison](../open-ended-improvement-allocates-search-before-evaluation.md) that helps someone else discover it. Which, if either, gets a useful proposal to the test sooner?

[Exhaustive search](../generate-and-verify-reaches-any-finite-configuration.md) eventually tries every finite candidate in the chosen representation if each gets its turn. The practical bet is about the order. Does starting with familiar ideas help the system find a stepping stone to an unfamiliar one, or [keep it close to what the model already favors](../manifold-arguments-bound-llms-as-generators-not-generate-and-verify.md)?

## Faster than what?

On the same problems, with the same judge, how long does it take to find the first solution that passes an independent check? By a fixed deadline, **what fraction of problems remain unsolved** with and without guidance? Looking only at completed searches would leave out the cases where the guide never found a way forward.

What happens when the budget includes the cost of consulting the model, gathering evidence, retrying and checking proposals? Does the model beat a simple ordering of the same candidates? Does it beat the best available alternative without an LLM? Even then, is the gain enough to change what the team can do before release?

[One Commonplace revision](../evidence/commonplace-revision-used-theory-guided-computational-search.md) illustrates the missing comparison. A model drew on retained theory to propose changes; a person judged how they fit the larger project. We can see how the search was guided. We cannot tell how long an equally useful result would have taken without that help.

## What did the search pass over?

A promising line might never reach the judge. Another might reach it too early, before a prerequisite idea makes its value apparent. Can we tell these losses apart?

How often does [further investigation](../a-search-controller-is-tested-by-what-it-brings-to-stronger-evaluation.md) pay off for ideas another search found but the model never suggested? For ideas the judge rejected? How do both compare with ideas the system pursued, given similar follow-up effort and an independent check? These comparisons look for missed opportunities. They do not measure speed.

Reserving trials for exhaustive search can preserve eventual coverage. How much time would that leave for promising leads today?

## Who supplied the distinction?

Giving a system a new definition and timing how quickly it applies it measures use. Giving it a list of possible definitions and timing its choice measures selection. **When does the clock start if the system has to invent the distinction?**

In the software example, did someone tell the model to compare interrupted updates, or did it pick that comparison from the incident histories? Could it [propose a category in words](../unformalized-improvements-need-a-pre-formal-stage-in-the-loop.md) that the current reporting tool cannot express? [Which parts of the search did people design in advance](../evidence/six-reported-self-improvement-paths-expose-bounded-redesign-surfaces.md)?

This matters for the debate over continued weight updates. With weights fixed, do earlier incidents help the system propose a useful distinction sooner than it would on the same task without that history? Does supplying its earlier rule directly restore performance on later cases? That would point us toward [the separate problem of using retained knowledge](../one-case-for-continued-weight-updates-rests-on-the-recurring-cost-of.md).

A quick result might draw on an idea already familiar to the model. A timeout cannot tell us whether the system lacked a usable formulation in [words or code](../definitions/representational-form.md#applying-the-labels) or simply needed longer to find one. On which problems would updating weights change the outcome under comparable conditions?
