---
type: types/note.md
description: "Can a language model tell when evidence favors an unfamiliar explanation, when it rules out only part of a claim, and when the choice is still open?"
tags: [learning-theory, discovery, evaluation, llm-reliability]
---

# Can an LLM judge an unfamiliar claim without a decisive check?

A model rejects an explanation that runs against everything it has seen before. Is it spotting a mistake or repeating a familiar one? **What evidence would change its verdict, and would it change the right part of that verdict?**

The [generate-and-test reachability argument](../generate-and-test-reaches-any-finite-configuration.md) assumes a verifier that never accepts an invalid solution and accepts at least one valid solution per problem in finite time, without an answer key. When no such check is available, how far can we trust a model to weigh incomplete evidence?

## What did the test rule out?

Suppose customers sometimes get charged twice. The team thinks the payment gateway automatically resends a charge when a connection breaks. A colleague suggests that the first payment succeeds, the customer never gets confirmation and the customer tries again.

Every duplicate in the records follows a broken connection. The records show two charges but not who initiated the second request. Either explanation fits. A confident choice could be a lucky guess.

Now the team runs a test. It breaks the connection after the first payment succeeds, prevents the customer from retrying and records the gateway sending the charge again. The customer is charged twice.

Consider three possible conclusions:

- The gateway **can** cause a duplicate without a customer retry.
- The gateway **did** cause the duplicates in the earlier records.
- Customer retries **never** cause duplicates.

Only the first follows from the test. Could a model accept that conclusion, leave the second open and resist the third? Would it do as well if the result went against its initial preference?

## Who found the evidence?

Given only the reports, can the model say “we don't know yet” and identify the missing fact? Given the test result, can it tell which claims the result supports?

Finding the evidence is a separate search task. Whoever [chooses the test](../open-ended-improvement-allocates-search-before-evaluation.md) has noticed where the [explanations make different predictions](../competing-causal-theories-can-guide-distinguishing-experiments.md). Could the model find and run a revealing test if it had access to the same records and tools but nobody suggested what to try?

## Does unfamiliarity change the standard of evidence?

Both explanations in the example are familiar. Suppose instead that the team suspects a safeguard meant to prevent duplicate payments is itself triggering retries. Would the model take that possibility seriously if the traces pointed to it? What would persuade it to accept [a proposal it would never generate itself](../manifold-arguments-bound-llms-as-generators-not-generate-and-test.md)?

A high average success rate could hide [whole classes of claims](../warranted-autonomy-is-bounded-by-oracle-domain.md) for which the model rejects every sound formulation it sees. [Repeated judgments can share the same blind spot](../error-correction-works-above-chance-oracles-with-decorrelated-checks.md). But what happens when the judge is too easily convinced?

## Can more search make the verdict less reliable?

Suppose the judge rewards explanations that account for every recorded incident, even if they do so by inventing a separate exception for each one. A generator that sees the scores could [improve its score without improving its predictions](../evaluation-automation-is-phase-gated-by-comprehension.md). The more variants it tries, the more chances it has to find a story the judge will accept for the wrong reason.

When does a larger search budget turn up better explanations, and when does it mainly expose weaknesses in the judge? Would checking the winning explanation against fresh incidents catch those mistakes?

Here the claims are supplied. [Finding them in time](./does-llm-guidance-speed-up-the-search-for-new-concepts.md) and [recognizing what else a successful idea might make possible](./can-an-llm-recognize-a-useful-new-concept.md) remain separate questions.
