---
type: types/note.md
description: "Can a language model judge which new concepts are worth testing and which are reliable enough to use? How much depends on who finds the evidence?"
tags: [learning-theory, discovery, evaluation, llm-reliability]
---

# Can an LLM recognize a useful new concept?

A new concept might suggest a quantity to measure, a relationship to investigate or a distinction to make. Can a language model recognize what the concept makes possible before anyone has demonstrated its value?

Here the model is given the proposals to judge. [How quickly it could find them itself](./does-llm-guidance-speed-up-the-search-for-new-concepts.md) is a separate question.

## What would the model have to recognize?

Suppose a team proposes several ways to classify software failures. Each classification explains the incidents on record, but they disagree about which failures will recur after a patch. **Can a language model tell which distinction is worth keeping before the next incident settles the disagreement?**

A new concept can be worth **testing** before it is worth **relying on**. One classification might suggest a cheap way to reproduce the failure. That could make it the best lead to pursue even if the test ultimately rules it out. Would we trust the same model to decide which failures the patch has eliminated?

The [generate-and-verify argument](../generate-and-verify-reaches-any-finite-configuration.md) assumes an ideal judge, or *oracle*. Without an answer key, it accepts at least one valid solution to each problem in its domain in finite time and never accepts an invalid one. How far could a fallible judge take us instead?

When choosing experiments, how often does the judge spend the budget on tests that cannot tell the rivals apart, or pass up the one test that could? When choosing what to rely on, how many bad predictions does it endorse? Are there useful concepts for which it rejects **every formulation it sees**?

A high average score could hide a [systematic blind spot](../warranted-autonomy-is-bounded-by-oracle-domain.md). When [another process proposes an idea the model would never generate](../manifold-arguments-bound-llms-as-generators-not-generate-and-verify.md), does the model reject it because it conflicts with what the model expects? Would another model expose it, or would [repeated judgments share the same bias](../error-correction-works-above-chance-oracles-with-decorrelated-checks.md)?

## Who finds the decisive evidence?

If two classifications make identical predictions for every case on record, those outcomes alone cannot distinguish them. Training on the same outcomes would not supply the missing observation either. With the rival proposals held fixed, what can the model do at each point?

- **Before a test:** Can it spot the disagreement and propose a case in which the classifications predict different outcomes?
- **Given the result:** Can it use the observation to overturn its initial preference, even when the less familiar proposal wins?
- **Without a person choosing the test:** Can it obtain the evidence itself, or recognize when the available checks leave the choice open?

The difference matters when attributing success. A person who selects the one revealing incident may have done much of the judging. Conversely, an idea rejected at first may become intelligible once another concept is available. When would revisiting it change the verdict?

## How unfamiliar was the winning idea?

Could a model trained before a discovery pick the later insight from plausible rivals, with the answer withheld? A publication date cannot rule out an equivalent idea in training. And [matching a hidden historical answer](../known-target-discovery-benchmarks-show-reachability-not-discovery.md) might reward resemblance to the answer rather than better predictions.

Where can we instead record the model's choice while the outcome is still unknown, then check the predictions against independent observations? How often would the model favor an unfamiliar concept **when it works**, without also favoring an equally surprising one when it fails?
