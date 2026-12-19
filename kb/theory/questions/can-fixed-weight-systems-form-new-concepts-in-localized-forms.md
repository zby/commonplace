---
type: types/note.md
description: "How to tell whether a system discovered a useful distinction, merely applied one it was given, or failed to recognize a good proposal before its search budget ran out."
traits: [has-external-sources]
tags: [learning-theory, continual-learning, discovery]
---

# Can fixed-weight systems form new concepts in localized forms?

Suppose a knowledge base keeps getting complaints about missing entries. Adding more entries fixes some complaints. Others recur even after the list doubles in length.

An agent inspecting the complaints proposes a distinction: **does an omission tell the reader anything?** A reading guide can leave out an excellent paper. A complete register of eligible papers cannot. Only if the register lives up to its promise can a reader infer from absence that a paper is ineligible. The agent writes down the distinction and proposes a check: for any list that licenses that inference, compare its contents with the full set selected by its membership rule.

Now suppose the agent applies the same distinction to an incident report. Does “no failures listed” mean no failures occurred, or did the report include only incidents someone chose to discuss?

What did the agent have to discover? If a person supplied the distinction, the second case tests whether the agent can **use** it. If the agent proposed it from the complaints and chose it over “make every list longer” before seeing the incident report, we have a case worth investigating for **formation**. The example is hypothetical. The distinction itself is familiar, so success here would not show that the model lacked it before deployment.

## What stays open when the weights stay fixed?

Can a system keep originating useful distinctions from experience after its model weights stop changing? The question concerns [localized forms](../definitions/representational-form.md#applying-the-labels): the system can state a distinction in words or express it in a rule that software applies. Neither a new name for an old distinction nor a longer list of exceptions need change what the system can distinguish.

In a discussion of continued weight updates, Richard Sutton and Khurram Javed put the challenge this way: "Well, so think of all the structuring and generation of new concepts that went into creating the large language models. All that is the weight learning. And you want to be able to continue doing that." ([Sutton and Javed](../../sources/sutton-javed-why-ai-models-stop-learning.ingest.md), verbatim)

**We know how to reach a candidate in principle. We do not know how far a fixed-weight system can judge and find the distinctions it will need.** Even if we could deliver every retained rule at no cost and guarantee its correct application, the system would still have to come up with the rule. That separates formation from [the recurring cost of using what is already known](../one-case-for-continued-weight-updates-rests-on-the-recurring-cost-of.md).

[Generate and verify](../generate-and-verify-reaches-any-finite-configuration.md) starts with a specified problem. Enumerate finite strings and interleave their trials so no stalled test blocks the rest. If a verifier without an answer key accepts some valid candidate in finite time and never accepts an invalid one, the search will find a solution. No language model is required. This argument even covers searching for new parameter values without gradient descent. That would change the weights. For our question, there must instead be a usable formulation in words or code with the weights held fixed.

That last condition matters. A search allowed to vary only the length of a list will never propose changing what the list promises. [Proposing a distinction in words](../unformalized-improvements-need-a-pre-formal-stage-in-the-loop.md) can open a possibility that the current settings exclude. Whether every needed distinction has a formulation the system can use remains open.

## Can a language model judge an unfamiliar concept?

[Limits on what the model generates](../manifold-arguments-bound-llms-as-generators-not-generate-and-verify.md) need not limit what a separate generator can put before it. But if the judge rejects every useful formulation, wider search buys nothing. The [range of proposals a judge can reliably distinguish](../warranted-autonomy-is-bounded-by-oracle-domain.md) matters more here than its average score.

**Hold the proposals fixed.** Give the judge rival explanations of the same observations. Include a distinction first documented after training, where possible. Ask the system to commit to a choice and its consequences before an independent evaluator reveals new cases. In the example, use both a short but adequate guide and a long but incomplete register. Length and completeness must come apart for the test to distinguish the explanations.

Three difficulties affect what a success means:

- **The model may already know the answer.** A later publication date does not rule out an earlier equivalent idea. Withholding the target from the judge tests selection among supplied rivals, not invention. Even [finding a hidden historical target](../known-target-discovery-benchmarks-show-reachability-not-discovery.md) leaves open whether the system would have picked the problem.
- **The judge may share the generator's blind spot.** [Repeating the same biased check](../error-correction-works-above-chance-oracles-with-decorrelated-checks.md) can reproduce the error. Compare judgments before and after the system can inspect new evidence, such as a reader's decision based on an omission. Credit any gain to the procedure tested, not to the unaided model.
- **The evidence may not separate the rivals.** If every short list seen so far is defective and every long one adequate, both explanations may fit. If no permitted observation distinguishes two situations requiring opposite decisions, updating weights on those same observations cannot reliably choose between them either. Can the system devise a probe that breaks the tie?

A judge can also reject a useful idea too early. A check for completeness makes little sense until someone specifies which items qualify. Retry rejected proposals after their prerequisites become available. Count the cost of retries, the useful proposals still rejected and the bad ones accepted across the whole search. A few impressive choices do not establish the error-free verifier assumed above.

## Does guidance make search fast enough?

**Hold the judge fixed.** Compare model-guided and unguided search on the same problems under the same total budget, including guidance, probes and verification. Count solutions that pass an independent check by the deadline. Compare both with the rate the intended work requires. A speedup can still be too small.

A separate audit asks **what each procedure missed**. Give comparable follow-up budgets to samples of proposals the judge rejected, candidates from outside the guide's suggestions, and favored candidates. Develop them and score their consequences independently of the original judge. A valuable rejection implicates the selection decision at that stage. A valuable outside proposal suggests a line the guide missed. Neither finding alone measures speed.

Reserving trials for exhaustive enumeration can preserve eventual coverage if each candidate continues to get time. It does not say how to [divide scarce effort before decisive evidence exists](../open-ended-improvement-allocates-search-before-evaluation.md). Which apparently poor suggestions are prerequisites for much better ones?

## What would count as formation?

Start again without the supplied rivals. Give two fresh copies of the same fixed-weight system the same job: inspect the knowledge base, identify a problem worth fixing and propose a change. Give both the same resources and time. Only one gets the history of complaints. Tell neither to classify lists. Before either sees the transfer cases, record the problem each chose, the distinction it proposed and what it predicts. Across repeated trials, does access to the complaints make the distinction more likely to emerge?

Now test the retained rule separately. Give fresh copies the same new cases and the same background record, with the proposed rule included for one and withheld from the other. Does the rule change their decisions, and do those changes improve the results by an independent check?

These comparisons ask different questions. Did the experience help elicit the distinction? Does the stored rule do any work? Neither comparison proves that the underlying idea was absent from the model. Report what people supplied, including the objectives, candidate language and tests. [Six reported self-improvement methods](../evidence/six-reported-self-improvement-paths-expose-bounded-redesign-surfaces.md) illustrate how much of a method can remain fixed while the system changes its own artifacts.

A failure also needs interpretation. If supplying the system's own earlier rule directly restores performance, investigate retrieval and context before blaming formation. If only a human-written rule works, the failure could still lie in proposing, judging or expressing the distinction. The tests above separate some of those possibilities.

The harder question is whether the system can do this **repeatedly**, as new problems call for distinctions that earlier ones did not supply. Where would a system allowed to update weights pull ahead under comparable evidence and resources? What would show that the fixed-weight system lacked a usable way to express the concept, rather than a way to find it in time? A failed search alone cannot establish that ceiling.
