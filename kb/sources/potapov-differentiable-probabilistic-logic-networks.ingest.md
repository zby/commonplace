---
description: "OpenCog researchers trained a probability inside a fixed inference rule. They explain how training the rule too could leave its predictions intact but change what the number means."
source: https://arxiv.org/pdf/1907.04592
captured: "2027-01-01"
capture: pdftotext
capture_scope: full-source
genre: scientific-paper
snapshot_sha256: c128a21106eb13b787f31b4f67740bb8ca21451aedb18194f05b83ac26ec867c
ingested: "2027-01-01"
type: types/ingest-report.md
domains: [OpenCog, probabilistic logic networks, tensor truth values, differentiable inference]
tags: [architecture, learning-theory]
learning_claims: true
---

# Ingest: Differentiable Probabilistic Logic Networks

## Classification

Alexey Potapov, Anatoly Belikov, Vitaly Bogdanov and Alexander Scherbatiy of the SingularityNET Foundation [describe their implementation of differentiable inference in OpenCog](https://arxiv.org/pdf/1907.04592) and a synthetic experiment. Potapov also lists ITMO University.

## Summary

OpenCog’s Unified Rule Engine chooses and chains symbolic rules. Potapov and colleagues rewrite the formulas that compute conclusion probabilities so each passes PyTorch tensors directly to the next. Even a conversion that copies every number correctly can break the path by which PyTorch propagates errors to earlier premises. The authors report a test with known fruit types and randomly assigned colors. They held the inference rule fixed and adjusted a number on a link such as “if apple, then green.” They say the number converged to the fraction of apples that were green. They argue separately that a trainable rule could learn to undo a transformation of the number. That would preserve the predictions but make the stored number misleading as a probability.

## Contribution assessment (our opinion)

The useful advance appears to be a way to reuse automatic differentiation across dynamically chosen rule applications without writing a backward formula for each rule. That could matter for long proofs, where deriving updates by hand becomes burdensome. Direct counting already solves the reported task, so the result checks the integration at its simplest point rather than demonstrating that advantage. The joint-training problem suggests a stronger test than prediction accuracy alone: can a second rule use the fitted values as probabilities?

## Quotes

> if one tries to implement formulas for URE rules, which convert truth values to tensors, perform some operations over tensors, and convert them back to truth values, chaining these formulas will give a broken computation graph, in which gradients cannot propagate from one part to another.
> --- `kb/sources/.snapshots/potapov-differentiable-probabilistic-logic-networks.md` @ `sha256:c128a21106eb13b787f31b4f67740bb8ca21451aedb18194f05b83ac26ec867c` — §3, conversion

> When URE passes these tensor truth values between formulas that perform PyTorch operations over them and set resulting tensors as truth values of implicand graphs, the dynamically constructed computation graphs are not broken and remain suitable for calculating gradients.
> --- `kb/sources/.snapshots/potapov-differentiable-probabilistic-logic-networks.md` @ `sha256:c128a21106eb13b787f31b4f67740bb8ca21451aedb18194f05b83ac26ec867c` — §3, tensor interface

> P(B) = P(B|A)P(A) + P(B|¬A)P(¬A), (1) where P is the strength of the truth value that corresponds to probability (we don’t consider the confidence component of truth values here). Let us imagine that we ask PLN to infer if a particular apple or banana is yellow, red, or green. It can be done in the context of visual question answering, but we will not consider the use of visual cues here. Thus, we have a set of facts, which look like EvaluationLink PredicateNode “apple” ConceptNode “apple-001” with certain tensor truth values (1.0, 1.0).
> --- `kb/sources/.snapshots/potapov-differentiable-probabilistic-logic-networks.md` @ `sha256:c128a21106eb13b787f31b4f67740bb8ca21451aedb18194f05b83ac26ec867c` — §4, equation 1 and fruit identity

> Each training query makes PLN to apply modus ponens rule to infer the truth value of the conclusion: EvaluationLink PredicateNode “green” ConceptNode “apple-001” The inferred truth value can be compared to the ground-truth fact: in our experiments, we sample the color of each fruit with predefined probabilities, which are unknown to OpenCog.
> --- `kb/sources/.snapshots/potapov-differentiable-probabilistic-logic-networks.md` @ `sha256:c128a21106eb13b787f31b4f67740bb8ca21451aedb18194f05b83ac26ec867c` — §4, training labels

> That is, gradient descent finds the optimal truth value of the implication link A(x)→B(x) as a fraction of examples N[A(x) is true and B(x) is true]/N[A(x) is true], e.g. the fraction of green, but not red or yellow, apples.
> --- `kb/sources/.snapshots/potapov-differentiable-probabilistic-logic-networks.md` @ `sha256:c128a21106eb13b787f31b4f67740bb8ca21451aedb18194f05b83ac26ec867c` — §4, reported estimate

> the considered simple task can be handled by PLN with the use of direct estimation of the frequencies.
> --- `kb/sources/.snapshots/potapov-differentiable-probabilistic-logic-networks.md` @ `sha256:c128a21106eb13b787f31b4f67740bb8ca21451aedb18194f05b83ac26ec867c` — §4, alternative

> However, a problem arises if we try to learn both the formula and unknown truth values simultaneously. The model will have too many degrees of freedom to learn some transformed quantities instead of P(B|A) and to account for this transformation in the formula. Although the final results of inference will be as precise as before, the inferred truth values of implication links will have no clear semantics. This problem can be bypassed by training the model on a richer dataset with different input probabilities provided as ground truth in different examples, so the formula will have to be consistent with different use cases, and thus the inferred truth values in one set of examples will be consistent with ground truth values in another set of examples.
> --- `kb/sources/.snapshots/potapov-differentiable-probabilistic-logic-networks.md` @ `sha256:c128a21106eb13b787f31b4f67740bb8ca21451aedb18194f05b83ac26ec867c` — §5, simultaneous fitting and proposed remedy

> We have conducted a basic experiment with the modus ponens rule, and have shown that an appropriate truth value of implication is learned by backward propagation of errors from the conclusions made by PLN to the truth values of premises.
> --- `kb/sources/.snapshots/potapov-differentiable-probabilistic-logic-networks.md` @ `sha256:c128a21106eb13b787f31b4f67740bb8ca21451aedb18194f05b83ac26ec867c` — §6, what the authors say they tested

> then P(B) as the probability for EvaluationLink PredicateNode “green” ConceptNode “apple-001” will simply be equal to P(B|A)=P(green|apple), i.e. the truth value of the corresponding implication link.
> --- `kb/sources/.snapshots/potapov-differentiable-probabilistic-logic-networks.md` @ `sha256:c128a21106eb13b787f31b4f67740bb8ca21451aedb18194f05b83ac26ec867c` — §4, certain antecedent

## Connections Found

This is a boundary case for [credit assignment without a chain rule](../theory/credit-assignment-without-a-chain-rule-is-a-debugging-problem.md). The calculation traces how a numerical change along a chosen proof affects the error. It does not evaluate the decision to use that proof. The paper also illustrates the [limits of learning inside a fixed decomposition](../theory/learning-inside-a-fixed-decomposition-inherits-its-mistakes.md): fitting the strength leaves the predicates and rule pattern untouched.

## Learning Claims (our opinion)

Two steps connect the stored value to a frequency. With the probability of “apple” set to one, equation 1 makes the probability of “green” equal to the apple–green link strength. To see why the observed frequency is the target, consider ordinary binary cross-entropy, the average penalty for assigning low probability to the observed color outcome. For a single probability shared by all apples, that penalty is smallest at the observed fraction of green apples. This checks the target, not how closely training approached it.

Under the [theory builder](../theory/definitions/theory-builder.md) conditions, the reported training loop has **localized content**: the named implication and its strength together state a conditional probability in the fixed case. **Consumption** is explicit: changing that strength changes the prediction directly. **Content-directed criticism** is not established. The labels test a consequence, but the optimizer states no objection to the implication that could itself be challenged against the data or rule. **Iteration** is clear for numerical updates within training: the next prediction uses the revised strength. The paper shows neither a further round taking up a stated criticism nor persistence across runs.

An [addressable theory](../theory/definitions/addressable-theory.md) lets a critic single out a commitment for revision. In the joint-training scenario, a critic could still change the number on one link without editing the formula. But the probability claim might now depend on both.

## Extractable Value

1. **Test a stored claim apart from its usual reader.** In the fruit example, compare the stored number directly with the sample fraction. Separately test a second rule whose answer depends on that number being a probability. Check its predictions against known answers. These are proposed checks, not reported results. [experiment]
2. **Distinguish two kinds of trace.** A symbolic proof can show which rules ran while omitting the operations needed to propagate error. Passing tensors between rules can preserve that path. It does not by itself tell us which operations a symbolic query can inspect. [just-a-reference]

## Limitations (our opinion)

The reported experiment concerns probability, not the separate confidence component. Direct counting would suffice. The authors state the expected frequency result but give no numerical comparison of fitted and observed values here. Do not infer a rate of convergence, an advantage on long proofs or improvement on new fruit. Supplying known input probabilities across examples is a proposed remedy for joint training, not a measured comparison of remedies.

## Recommended Next Action

Add the argument about a jointly adjustable link and rule to [Addressable theory](../theory/definitions/addressable-theory.md) as a boundary example distinguishing an editable value from a separately interpretable claim.
