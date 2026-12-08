---
description: "Next-token log loss measures prequential code length. Synthetic tasks show when that objective favors simple predictors and where rapid adaptation fails."
source: https://arxiv.org/abs/2410.14086
captured: "2026-12-08"
capture: pdftotext
capture_scope: full-source
doi: "10.48550/arXiv.2410.14086"
genre: scientific-paper
snapshot_sha256: 9af56780ec5bf999b39b7e1fd9a56dfa155b7531df459de4410a696ce0ccc4f6
ingested: "2026-12-08"
type: types/ingest-report.md
learning_claims: true
domains: [in-context-learning, prequential-coding, minimum-description-length, meta-learning]
tags: [learning-theory]
---

# Ingest: In-Context Learning and Occam’s Razor

## Classification

Eric Elmoznino and colleagues at Mila, Université de Montréal and NVIDIA combine a coding argument with controlled experiments on synthetic tasks. The [ICML 2025 paper](https://arxiv.org/abs/2410.14086) specifies the training objectives, task generators and baselines.

## Summary

A prequential code transmits each observation using probabilities inferred from earlier observations. Its total ideal length in bits equals cumulative next-token log loss measured in base two. A learner that discovers a predictive rule after few examples saves bits on every subsequent observation it predicts well. The authors interpret this incentive as a preference for simple, well-fitting rules. Holding a bottlenecked Transformer and task distribution fixed, they trained it to answer either fresh queries or queries drawn from the examples already in context. Training on fresh queries improved prediction on unseen examples, especially with few observations. The advantage had limits. On Mastermind with many examples, a neural network fitted by gradient descent surpassed the in-context learner.

## Contribution assessment (our opinion)

The paper gives a testable answer to why next-token training can reward rapid inference. Two predictors can reach the same final error yet incur different costs while learning. The matched query experiment shows that changing which predictions earn credit affects generalization. Its support is strongest for that training incentive. The link to the shortest program for an inferred predictor is indirect, so the broader interpretation of what makes a rule easy to learn remains open.

## Quotes

> for a small context length (15) train-risk ICL overfits the data by fitting complex models with high polynomial order, whereas prequential ICL fits simple functions that are more robust to noise.
> --- `kb/sources/.snapshots/in-context-learning-and-occams-razor.md` @ `sha256:9af56780ec5bf999b39b7e1fd9a56dfa155b7531df459de4410a696ce0ccc4f6` — Figure 3 discussion

> The total number of bits that it takes to compress D using prequential coding is the sum of how many bits it takes to compress each datapoint using a model that was trained on all previous ones.
> --- `kb/sources/.snapshots/in-context-learning-and-occams-razor.md` @ `sha256:9af56780ec5bf999b39b7e1fd9a56dfa155b7531df459de4410a696ce0ccc4f6` — §2.2, sequential code

> The prequential code length given by Equation (4) conditions on the choice of a learner T .
> --- `kb/sources/.snapshots/in-context-learning-and-occams-razor.md` @ `sha256:9af56780ec5bf999b39b7e1fd9a56dfa155b7531df459de4410a696ce0ccc4f6` — §2.2, shared learner

> the next-token prediction loss used to train in-context learners is directly equivalent to a data compression technique called prequential coding, and that minimizing this loss amounts to jointly minimizing both the training error and the complexity of the model that was implicitly learned from context.
> --- `kb/sources/.snapshots/in-context-learning-and-occams-razor.md` @ `sha256:9af56780ec5bf999b39b7e1fd9a56dfa155b7531df459de4410a696ce0ccc4f6` — abstract, authors’ interpretation

> on the Mastermind task, SGD performs better in large-data regimes.
> --- `kb/sources/.snapshots/in-context-learning-and-occams-razor.md` @ `sha256:9af56780ec5bf999b39b7e1fd9a56dfa155b7531df459de4410a696ce0ccc4f6` — SGD comparison

> GPT-4 (gray) performs far worse than small ICL models trained on a distribution of Mastermind tasks (blue) and a naive baseline that predicts the marginal class distribution over the context (purple).
> --- `kb/sources/.snapshots/in-context-learning-and-occams-razor.md` @ `sha256:9af56780ec5bf999b39b7e1fd9a56dfa155b7531df459de4410a696ce0ccc4f6` — Figure 5

## Connections Found

This paper gives an experimental counterpart to [Grünwald’s tutorial on minimum description length](./grunwald-mdl-tutorial.ingest.md). A two-part code charges explicitly for a model and for the data encoded with it. Here the reader can measure the price of slow adaptation from successive predictions without specifying a code for the fitted model itself. [Von Oswald and colleagues’ regression study](./transformers-learn-in-context-by-gradient-descent.ingest.md) addresses a complementary question. It identifies an update attention can implement, while the matched query experiment here isolates a training objective that rewards effective updates.

## Learning Claims (our opinion)

Across training tasks, gradient updates change sequence-model weights. Within a task, those weights stay fixed while each new example changes the context used to predict the next answer. With a polynomial prediction head the investigators can read coefficients from the bottleneck and see how the inferred curve changes. This supplies localized formal content in that variant, and the head demonstrably consumes it to compute predictions. For ordinary hidden activations the study establishes predictive use without identifying comparable units that state a rule.

Against Commonplace’s [theory builder](../theory/definitions/theory-builder.md) criteria, the loss scores a prediction, but the study shows no criticism that identifies an error in a particular claim about the task. Later predictions use earlier examples, and later training rounds use the updated weights. Neither observation establishes iteration on a retained content-directed criticism. Improved held-out prediction nevertheless provides evidence of learning within familiar task families. The fitted predictor persists through its context, while the capacity to infer such predictors persists across tasks in the trained weights.

## Extractable Value

1. **Measure the cost of reaching a useful predictor.** Score each fresh example before revealing its answer and sum the log losses across context lengths. This distinguishes methods with the same final accuracy when one needs more demonstrations. Comparisons require a common task distribution, ordering protocol and prediction interface. [experiment]
2. **Separate recovery of examples from generalization.** In the matched Transformer comparison, changing only the choice of query exposed how well fitting a supplied example can coexist with poor prediction on a new one. This supplies a control for evaluations that treat success on demonstrations as evidence of learning a rule. [quick-win]

## Limitations (our opinion)

The code length is relative to a learner shared by encoder and decoder. A task family familiar from training can be cheap for that learner even when the weights embody considerable prior knowledge. The polynomial head makes fitted coefficients visible by imposing a polynomial representation. Its plots support a simplicity judgment within that family. The shortest program for an unrestricted hidden predictor remains unknown.

The difficult Mastermind task exposes two boundaries. With enough examples, gradient descent could fit a better predictor than the in-context learner. On a novel Mastermind variant, the tested GPT-4 configuration incurred greater cumulative loss than a baseline using only observed label frequencies. These comparisons bound transfer. They leave open how much of the failure arose from task familiarity, representation or computational budget.

## Recommended Next Action

File this paper as a source reference for evaluating how quickly demonstrations improve prediction on fresh examples.
