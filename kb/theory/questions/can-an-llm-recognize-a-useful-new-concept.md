---
type: types/note.md
description: "Given rival ideas and no answer key, when can a model tell which distinction will matter in new cases? What changes if it can seek evidence before deciding?"
tags: [learning-theory, discovery, evaluation, llm-reliability]
---

# Can an LLM recognize a useful new concept?

Suppose someone proposes a new way to classify failures in a software system. Several classifications fit the incidents on record. One of them would help engineers predict which failures will recur after a repair. **Could a language model pick it out before seeing what happens after the repair?**

Here the proposals are already on the table. [Finding them in time](./does-llm-guidance-speed-up-the-search-for-new-concepts.md) is a separate problem. The model need not have invented any of them. Even if [another process can generate what the model would never propose](../manifold-arguments-bound-llms-as-generators-not-generate-and-verify.md), that helps little if the model rejects every useful formulation of an unfamiliar idea.

## How good would the judge have to be?

[Generate and verify](../generate-and-verify-reaches-any-finite-configuration.md) assumes a verifier, or *oracle*, that needs no answer key. For each problem in its domain it accepts at least one valid solution in finite time and never accepts an invalid one. The argument leaves open whether we have such a verifier for any particular class of new concepts.

A fallible judge might still be useful. Is it choosing which idea deserves an experiment, or deciding which distinction engineers should rely on? How many wasted experiments can we afford? How often would the judge discard the only promising idea? As the number of proposals grows, how many bad ones survive even a low false acceptance rate?

The [limits of the judge's discrimination](../warranted-autonomy-is-bounded-by-oracle-domain.md) may be hard to see in an average score. Does it do well on familiar variations while consistently rejecting proposals that overturn a familiar assumption?

## What evidence could change the verdict?

If two classifications predict the same outcome for every repair tried so far, the incident records alone cannot settle the choice between them. Training on those same records would not supply the missing observation either.

- Given the same rival proposals, can the model recognize when the evidence is insufficient? Can it suggest a repair for which the predictions differ?
- If an experiment, a mechanical check or a fresh observation contradicts the model's first choice, does it switch? How much of the result depends on a person choosing the decisive evidence for it?
- When the same model proposes and judges, do [repeated judgments share the same errors](../error-correction-works-above-chance-oracles-with-decorrelated-checks.md)? Which independent checks reveal them?
- Would a proposal rejected today make sense once a prerequisite concept is available? When is another hearing worth its cost?

## How unfamiliar was the idea?

One place to start is a distinction published after the model was trained. Can it select that distinction among plausible rivals before an independent evaluator reveals the later evidence? A publication date cannot rule out an equivalent idea in training. And [matching a hidden historical answer](../known-target-discovery-benchmarks-show-reachability-not-discovery.md) may reward resemblance to that answer rather than better predictions.

The harder case is one where nobody yet knows which proposal will work. Where can we record the judge's choice in advance and later check its consequences independently? In domains where such checks are scarce, what would justify trusting the choice?
