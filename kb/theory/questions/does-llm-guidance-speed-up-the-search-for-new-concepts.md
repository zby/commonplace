---
type: types/note.md
description: "Would a fixed search budget buy more independently verified discoveries with a language model guiding the search? Which promising lines might its guidance miss?"
traits: [has-external-sources]
tags: [learning-theory, discovery, evaluation, goal-prioritization]
---

# Does LLM guidance speed up the search for new concepts?

Suppose we have a way to test a proposed explanation of recurring software failures. We can check whether it predicts which failures will recur after a repair. We can afford to investigate only a few explanations before the next release. **Would asking a language model where to look get us a useful explanation in time?**

This is a different question from [whether a model can recognize a useful proposal](./can-an-llm-recognize-a-useful-new-concept.md). Even a perfect judge cannot choose an explanation it never sees.

## Where might the time saving come from?

[Exhaustive search](../generate-and-verify-reaches-any-finite-configuration.md) eventually reaches every finite candidate in the chosen representation if trials keep getting their turn. It says nothing about which ones we will see before the release.

A model could suggest a promising distinction early. It could also notice two failures that look unrelated and propose investigating what they have in common. Which helps more: proposing better answers, or [choosing better questions to pursue](../open-ended-improvement-allocates-search-before-evaluation.md)?

Familiarity could help or hurt. A familiar explanation might lead to a revealing exception, or keep us trying variations of the wrong idea. [Limits on what a model tends to generate](../manifold-arguments-bound-llms-as-generators-not-generate-and-verify.md) leave open how often a series of familiar steps leads to an unfamiliar result.

## Faster than what, and fast enough for whom?

For the same problems, with the same judge and total budget, how often does guided search find an independently verified solution by the deadline? How often does a simple search that tries candidates in order of length succeed? If model guidance beats that baseline, does it also beat the best available non-LLM guide?

The comparison includes time spent on guidance, investigation, retries and verification. [What eventually passes a stronger check](../a-search-controller-is-tested-by-what-it-brings-to-stronger-evaluation.md) matters more than how many proposals the guide makes or its own judge accepts. Even a large speedup may leave too few problems solved in time.

For example, [one Commonplace revision](../evidence/commonplace-revision-used-theory-guided-computational-search.md) shows a model using retained theory to guide proposals while a person made decisive judgments. How much work would the same result have taken without that guidance? The episode gives us no comparison.

## What does the guide miss?

Reserving some trials for exhaustive search can preserve eventual coverage. How much should we reserve when time is short? Would pursuing an initially unpromising idea uncover a prerequisite for a better one?

One way to look for missed opportunities is to give comparable follow-up effort to three samples: ideas the guide favored, ideas another search found but the guide never proposed, and proposals the judge rejected. Which lead to useful results under an independent check? A valuable idea in the second group points to a gap in search; one in the third calls the earlier judgment into question. This comparison alone does not measure speed.

## Who supplied the distinction?

A person might give the system a new definition and ask it to apply it. Or a person might supply a list of possible distinctions and let the system choose. Neither tells us how quickly the system would **originate** the distinction from experience.

What if a system can adjust thresholds for known failure categories but needs a new category? Could a model [state it in words before anyone writes a formal rule](../unformalized-improvements-need-a-pre-formal-stage-in-the-loop.md)? Can it do so without being told which anomaly matters or which two cases to compare? [How much of the method did people supply](../evidence/six-reported-self-improvement-paths-expose-bounded-redesign-surfaces.md)?

In the debate over continued weight updates, Richard Sutton and Khurram Javed ask how to sustain concept formation after training: "Well, so think of all the structuring and generation of new concepts that went into creating the large language models. All that is the weight learning. And you want to be able to continue doing that." ([Sutton and Javed](../../sources/sutton-javed-why-ai-models-stop-learning.ingest.md), verbatim)

With the model weights fixed, do earlier incidents help the system propose a useful distinction more often than it does on the same task without that history? On new cases, do fresh copies given the resulting rule make better decisions than otherwise identical copies without it? The first question concerns how the proposal arose; the second concerns its use. If supplying the rule directly restores performance, [retrieval or application](../one-case-for-continued-weight-updates-rests-on-the-recurring-cost-of.md) deserves attention before we blame formation.

Even a successful search could have elicited an idea already familiar to the model. A failed one leaves open whether a useful formulation in [words or code](../definitions/representational-form.md#applying-the-labels) was missing or merely hard to find. What difference would updating weights make on the same problems with comparable evidence and resources?
