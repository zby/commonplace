---
description: "How comparing two satisfactory explanations can suggest a research question before anything breaks. A fallback and an indexing precaution suggest a test for when better logs will help."
type: types/note.md
traits: [title-as-claim, has-external-sources, has-comparison]
tags: [discovery, learning-theory, improvement-loop, self-improving-systems, observability]
connected: "2026-12-15"
---

# Unexpected simplicity is a heuristic for finding opportunities for compression progress

A learner can describe a regularity before it can explain it. That gap suggests [what to investigate when nothing has gone wrong](./questions/what-gaps-remain-in-our-learning-loop.md). Even if every case in a knowledge base has a satisfactory explanation, **the resemblance among the explanations may itself need explaining**.

Here is the conjecture for open-ended intellectual work. Look for an inference that keeps recurring in arguments the learner still has to work out separately. The repetition suggests what a better explanation might save: it could let the learner derive the inference once and say when it applies. The learner can see that opportunity before it knows the rule.

## What the learner can notice before it has a theory

[Jürgen Schmidhuber’s account of curiosity](../sources/driven-by-compression-progress.ingest.md) gives the learner an objective: seek experiences it expects will improve its ability to compress its history. How can it anticipate an improvement without already knowing the better explanation?

[Jean-Louis Dessalles](../sources/dessalles-algorithmic-simplicity-and-relevance.ingest.md) compares how hard a situation is to generate under an observer's assumptions with how easy it is for that observer to describe. [Phil Maguire and colleagues](../sources/seeing-patterns-in-randomness.ingest.md) give a related answer for a probability model. When the model would take many bits to encode an observation that has a short description, the difference (*randomness deficiency*) suggests that the model has missed structure. They explicitly connect this heuristic to curiosity and compression progress. The observer can notice the discrepancy before thinking of a rival model. The [lottery example](./a-remarkable-lottery-result-interests-a-compression-progress-seeker.md) shows why that order matters.

In a library of explanations we seldom have probabilities for the arguments we will encounter. The proposed analogy uses a weaker expectation: **which cases does our present account give us reason to treat alike?** Compare the conclusions of arguments that the account treats separately. Look for a short way to state what keeps recurring *without dropping the conditions that make it true*.

## When would better logs help?

Consider two explanations of what a successful task tells us.

- An agent retrieves a page. [A fallback can mask a broken helper](./final-task-success-does-not-establish-intended-path-health.md): the agent may have tried the prescribed tool, got an error and retrieved a cached copy instead.
- An editor finds a note written five minutes ago. [Rebuilding the index after every edit](./a-guard-against-a-conjectured-requirement-removes-the-experiment-that.md) leaves us wondering whether a slower update would have mattered. Faced with a missing result, would the editor have written a duplicate or checked recent additions?

Both cases involve software. That description is short, but in a collection about software we expected the match before reading either argument. It gives us no reason to investigate this pair.

Now compare what each explanation says we *cannot infer*. **A year of successes still leaves us unable to tell whether a precaution made the difference.** Did the fallback rescue the fetch? Did immediate indexing prevent a duplicate? A learner that explains the first uncertainty by the tool’s reporting convention and the second by the editor’s behavior has no common account of why the evidence falls short. Yet it can already ask whether one remedy would work twice. Would better logs suffice?

If the agent recovered from a helper error, that error occurred on the run we want to understand. Recording each attempt would distinguish recovery from success on the first try. The editor's response to a miss never occurred. Even a log showing exactly which searches would have missed under hourly indexing cannot tell us how the editor would have responded.

So the first guess, *log the steps behind each success*, works only once. But its failure suggests one rule for deciding both cases. **Did the procedure omit an observation from the record, or prevent the occasion for it?** Logging the missing observation works in the first case. In the second, we need another way to learn the response, unless we already know it independently.

That distinction gives the learner something else to [recognize](./recognition-not-linking-is-the-hard-problem-in-knowledge-systems.md). Suppose the agent starts consulting a cache *before* trying the helper. Now a cache hit puts the helper in the same position as the editor: it never faces the test. Even a perfect record of attempts cannot tell us whether the helper would have worked on that request. Changing the order of two steps changes which explanation applies.

## Finding a pattern changes what we can look for

The proposed rule unifies the decisions by explaining why their answers differ. It also changes which cases look alike. A cache consulted first now belongs with immediate indexing rather than with the same cache used as a fallback. A distinction invented to explain one resemblance becomes a means of spotting others.

There are precedents for seeking patterns actively. [Saillenfest, Dessalles and Auber](../sources/role-of-simplicity-in-creative-behaviour.ingest.md) use unexpectedness to guide moves toward simple patterns within reach on a pixel grid. [Schmidhuber](../sources/schmidhuber-formal-theory-creativity.ingest.md) includes regularities in the learner's own computations among the possible objects of curiosity. Here the learner changes how it compares explanations it already has. It needn't wait for a new observation to supply the surprise.

The resemblance suggests [where to investigate, not which rule to adopt](./lightweight-search-control-does-not-license-adoption.md). The chance to settle many otherwise separate decisions helps justify spending more. To establish compression progress, the old and revised accounts must cover [the same history](../sources/driven-by-compression-progress.ingest.md). In this qualitative comparison, the shared rule must save more than it costs to [define its terms](./comparing-explanation-lengths-requires-fixing-the-unit-vocabulary.md), show how each case fits and explain the exceptions. If we still need both full arguments to decide whether logging helps, the rule has only added words.

## Scope

A short description can be costly to find. And a striking match picked from thousands of pairs may be just what we should expect from searching so many pairs. If an archive already selects for cases where success hides a problem, that resemblance alone needs no further explanation. What remains worth asking is whether the distinction [predicts where logging will help outside the selected examples](./first-principles-reasoning-selects-for-explanatory-reach-over.md).

This comparison illustrates how to originate a question. It measures neither a net saving nor how often the search pays off. To assess the heuristic, [compare what different searches turn up on the same budget](./a-search-controller-is-tested-by-what-it-brings-to-stronger-evaluation.md), counting the cost of fruitless searches too. That differs from asking whether [reports that attract conversational interest](./conversational-interest-favors-cases-likelier-to-shorten-explanations.md) yield shorter explanations more often than other reports.
