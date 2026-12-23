---
description: "Elkan derives when to act on an uncertain two-class case from the costs of both errors; for trying research ideas, the break-even chance of success depends on a single cost ratio"
source: https://cseweb.ucsd.edu/~elkan/rescale.pdf
captured: "2026-12-23"
capture: pdftotext
capture_scope: full-source
genre: scientific-paper
snapshot_sha256: e17fae2d64988d0e438a81f0ba62422801ab411a6e50a615d21b64b597bf161b
ingested: "2026-12-23"
occasion: "How promising must an uncertain research idea be before trying it is worth the cost, when wrongly trying a bad idea and wrongly turning down a good one have different costs, and which of the method's inputs would we have to estimate?"
type: types/ingest-report.md
learning_claims: true
tags: [evaluation, learning-theory]
domains: [cost-sensitive-learning, decision-threshold, misclassification-costs, opportunity-cost]
---

# Ingest: The Foundations of Cost-Sensitive Learning

## Classification

A theoretical conference paper: it derives a decision rule, proves three theorems, and argues from prior work about how standard learning methods behave. It reports no new experiments.
Author: Charles Elkan, Department of Computer Science and Engineering, University of California, San Diego. The captured version is marked as to appear in the IJCAI 2001 proceedings.

## Summary

The paper asks how to make decisions when different classification errors have different costs. The rule is to choose the action with the lowest expected cost, given the probability of each class. This can mean acting as if the less likely class were true. With two classes and a cost matrix in which each error costs more than the matching correct decision, the rule reduces to one probability threshold: `p* = (c10 - c00) / (c10 - c00 + c01 - c11)`, where the first index is the prediction and the second the true class. The paper warns that costs measured from different baselines give an incoherent matrix, using a published credit dataset as its example, and recommends counting benefits from the state before the decision. It then proves how to change the share of negative training examples so that a learner with a fixed threshold behaves as if it used another one, and how a correct probability changes when only the base rate changes. Finally, it argues that such rebalancing has little effect on standard Bayesian and decision-tree learners. It recommends training on the data as given and computing decisions from the estimated probabilities, smoothing them or setting the threshold empirically where needed.

## Contribution assessment (our opinion)

The problem is important because accuracy treats all errors alike, while most practical decisions do not. The expected-cost rule itself is standard decision theory. The paper's contribution seems to be the compact account of when a cost matrix is coherent, the general rebalancing formula, which it says had not been published, and the base-rate theorem behind it. The criticism of rebalancing may matter most: it compares a common practice with a simpler rival and gives reasons to prefer the rival for two families of learners. The theorems hold under their stated assumptions. The claim that rebalancing has little practical effect is weaker, since it rests on arguments and cited experiments rather than a new test. From background knowledge, we guess that the paper became a standard reference, but we have not checked the later literature or the priority claim.

## Quotes

> In the two-class case, the optimal prediction is class 1 if and only if the expected cost of this prediction is less than or equal to the expected cost of predicting class 0
> --- `kb/sources/.snapshots/elkan-foundations-of-cost-sensitive-learning.md` @ `sha256:e17fae2d64988d0e438a81f0ba62422801ab411a6e50a615d21b64b597bf161b` — section 1.3

## Connections Found

For the question about trying research ideas, the source is a technical basis. It supplies the form of the calculation but none of the inputs. The paper concerns classifiers, loans and card transactions, so every application to research ideas or KB gates below is our inference.

It **compares with** [A complete record of our choices can hide good ideas we rejected](../theory/a-complete-record-of-our-choices-can-hide-good-ideas-we-rejected.md) on when to act although success is unlikely. The note says a trial is worth it when expected benefit exceeds cost, and counts both the idea's yield and what the result teaches. Elkan turns the first part into a break-even probability. The rule prices only the decision at hand and has no term for what a trial teaches.

It also **compares with** [The Selective Labels Problem](./selective-labels-problem-unobservables.ingest.md) on what a yes/no rule needs. Elkan takes the probabilities as given or adjusts them empirically. Lakkaraju and colleagues study cases where refusals remove the outcomes that such an adjustment needs. Theorem 2 does not fill that gap: it corrects for a changed base rate only if the cases within each class are distributed as before. Choosing ideas by how promising they look is likely to break that condition.

Two KB claims about evaluators gain a bounded basis. The source **is evidence for** the point in [Thresholding fixed monotone transforms of one probability does not add an independent check](../theory/thresholding-monotone-transforms-does-not-add-an-independent-check.md) that a cutoff's usefulness depends on the consequences of errors, because it derives the cutoff from them. It also **is evidence for** separating a score's use for ranking from its reading as a probability of being right, as in [Generation confidence does not by itself certify soundness](../theory/generation-confidence-does-not-by-itself-certify-soundness.md). The paper cites earlier work that naive Bayesian classifiers give too-extreme estimates and says that they still tend to rank examples correctly. That is a parallel case, not evidence about language models.

It limits a possible misreading of [False-positive generation is filtered; false-positive acceptance becomes operative](../theory/false-positive-generation-is-filtered-before-retention.md), with which it **compares** on how evaluator errors are ranked. The note ranks errors by whether anything downstream catches them. Elkan weighs them by cost, so a wrongful rejection can matter more than a wrongful acceptance. The two answer different questions.

## Learning Claims (our opinion)

The paper separates learning from deciding. A learner estimates the probability of each class from labelled examples, and a fixed calculation then combines that estimate with stated costs. Its main claim about learning is that costs are better applied in the second step than pushed into the first by changing the training mix. For a Bayesian learner that models each class separately, changing class frequencies changes only the estimated base rates. For decision trees, the argument covers tree growth, where the effect is absent for one splitting criterion and said to be usually small for others. Pruning is different: the paper says standard pruning is highly sensitive to class frequencies, and advises against pruning when the tree is used to estimate probabilities.

In Commonplace terms, the learned estimate and the acceptance policy are separate parts. A change in costs can be met by revising the policy without relearning the estimate. This supports keeping an evaluator's judgment of how likely a candidate is to be good apart from the decision to accept it. The support is a derivation for two classes and arguments about two families of learners, not evidence about LLM judges.

The system described is not a [theory builder](../theory/definitions/theory-builder.md) on the evidence here:

- **Localized content:** partly met. The cost matrix is stated, and a decision tree has readable splits. The paper does not treat either as a theory to be examined.
- **Consumption:** met by construction for the costs and estimates, since both determine the decision.
- **Content-directed criticism:** not shown for the learner. Elkan criticizes a cost matrix by drawing out its consequences for a bank's assets, but the author does this, not the system.
- **Iteration:** not described. Training happens once, and no result of criticism shapes a later round.

A trained classifier is retained and alters later decisions, so it counts as learning. The paper does not measure improvement. The two classes, the costs and the available actions are fixed outside the learner. Better probability estimates cannot repair a wrong cost or a missing third action, such as a cheap partial trial. This is a case of the limit described in [Learning inside a fixed decomposition inherits its mistakes](../theory/learning-inside-a-fixed-decomposition-inherits-its-mistakes.md).

## Extractable Value

1. **A break-even chance of success for trying an idea** -- let `k` be the full cost of a trial and `V` the value of a good idea once tried, counted before subtracting `k`. Suppose a bad idea yields nothing and turning an idea down leaves us where we were. Elkan's formula then gives `p* = k / V`: try the idea if its chance of being good is at least `k / V`. If success is worth ten times the trial's cost, a 10% chance breaks even. This substitution is ours. It has high reach because it needs only two outcomes and two actions, and it makes the complete-record note's "benefit exceeds the cost" usable. [quick-win]
2. **Which inputs we would have to estimate** -- all of them, though the cost side reduces to one ratio. We need `p`, the chance that this idea is good; `k`, including the value of the work the trial displaces; and `V`. The costs matter only through the net loss from trying a bad idea relative to the net gain from trying a good one, so a rough ratio is enough and no common currency is required. When `p` is clearly above or below the plausible range of `k / V`, better estimates would not change the decision. [quick-win]
3. **What a trial teaches needs an added term** -- if a trial also gives information worth `I` whether or not the idea works, our extension of the formula gives `p* = (k - I) / V`. When `I` is at least `k`, the trial is worth making whatever the idea's chances. This matches the paper's case in which one of its cost conditions fails and the same action is always best. Elkan does not discuss learning value, and `I` may be the hardest input to estimate. [experiment]
4. **Count a missed opportunity once, from one baseline** -- the paper shows that charging a lender for lost profit on a refused good customer, while recording no gain on an approved one, misstates total results. By our calculation, that matrix still gives the correct threshold of 5/6, because the threshold depends only on differences between actions for the same true class. The threshold does change if the same profit is counted twice, as a gain from trying and a loss from refusing: it falls to 5/7. For research ideas, put the value of displaced work in `k` or in the value of turning the idea down, not both. [quick-win]
5. **A score can rank well and still be a poor probability** -- the paper advises finding a cutoff empirically when estimates are too extreme but the order is sound. For research ideas, a ranking helps choose which to try first, but comparing a score with `k / V` requires it to mean a probability. Finding the cutoff from results needs outcomes for ideas near it, including some we would otherwise reject. [experiment]
6. **Keep the estimate separate from the cost policy** -- record how likely an idea seemed separately from the decision and the assumed costs. The decision can then be recalculated when costs change, and the estimate can be checked against results. The paper supports the separation for classifiers; its use in decision records is our proposal. [just-a-reference]

## Limitations (our opinion)

- **The formula moves the difficulty into its inputs.** The threshold is optimal only if the probability and costs are right. The paper offers no method for estimating costs and points to other work for cases where costs and probabilities are both unknown. It does not analyse how errors in the inputs affect the decision.
- **It treats each decision alone.** The rule has no budget, queue or later choice. With limited effort, an idea above its threshold may still lose to a better one unless the cost includes what is displaced. It also gives no value to stopping a trial early or learning from it.
- **It assumes two classes and known consequences.** Research ideas vary in worth, and their value may depend on how well they are developed. With graded outcomes, the general principle of comparing expected costs survives, but the single threshold on the chance of being "good" may not.
- **The base-rate result has a strict condition.** Theorem 2 assumes that only the proportion of positives changes. It cannot carry success rates from chosen ideas to rejected ones when choice depended on their apparent quality.
- **The case against rebalancing is narrow and untested here.** It covers Bayesian and decision-tree learners. The decision-tree part relies on cited experiments and on the similarity of splitting criteria, and the recommended procedure is not compared with rebalancing on data. The threshold formula does not depend on this argument.
- **The captured equations are transcriptions.** The PDF's mathematics did not extract as text. We checked that `p*` follows from the stated break-even equation and that Theorem 2 agrees with the proof's intermediate formulas in a numerical case. We did not compare the transcription with the PDF or check the proof of Theorem 3.

## Recommended Next Action

Update [A complete record of our choices can hide good ideas we rejected](../theory/a-complete-record-of-our-choices-can-hide-good-ideas-we-rejected.md): in "When to try ideas we would otherwise turn down", add the break-even rule `p* = (k - I) / V`, define its four quantities, say that all of the inputs are estimates and that the learning term `I` is our extension, and cite this ingest for the underlying threshold.
