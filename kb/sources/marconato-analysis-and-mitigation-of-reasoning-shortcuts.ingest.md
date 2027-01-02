---
description: "Marconato et al. show why even exhaustive label checks can miss wrong learned concepts and how a second task can distinguish rival mappings. A comparison for outcome-only review."
source: https://arxiv.org/pdf/2305.19951
captured: "2027-01-01"
capture: pdftotext
capture_scope: full-source
genre: scientific-paper
snapshot_sha256: 52170a870ba5d9d14d97a20db62e29a011884ca3db969069d078e8d6c60a361b
ingested: "2027-01-01"
type: types/ingest-report.md
domains: [neuro-symbolic prediction, reasoning shortcuts, concept supervision, disentanglement]
tags: [learning-theory, evaluation, constraining]
learning_claims: true
---

# Ingest: Not All Neuro-Symbolic Concepts Are Created Equal — Reasoning Shortcuts

## Classification

Emanuele Marconato, Antonio Vergari, Stefano Teso and Andrea Passerini [analyze which learned interpretations can give correct answers](https://arxiv.org/pdf/2305.19951). They also test ways to reduce these errors. The comparisons below concern parity and handwritten digits.

## Summary

A model learns to recognize inputs, then uses rules to answer questions about them. Marconato and colleagues call a learned distribution over concepts a *reasoning shortcut* when it maximizes the likelihood of the training labels but differs from the true concept distribution. The authors show how the final operation can hide errors even when every input occurs. They also show how asking a second question about the same inputs can expose a shortcut that survives the first.

## Contribution assessment (our opinion)

The paper helps predict which wrong meanings a proposed remedy still permits. That matters for reusing a predictor’s answers under new rules. Counting the alternatives does not tell us how often training finds them. The experiments help distinguish these questions.

## Quotes

> DeepProbLog (DPL) [7], which implements a sound probabilistic-logic reasoning layer on top of the neural predicates.
> --- `kb/sources/.snapshots/marconato-analysis-and-mitigation-of-reasoning-shortcuts.md` @ `sha256:52170a870ba5d9d14d97a20db62e29a011884ca3db969069d078e8d6c60a361b` — §2, predictor

> Definition 1. A reasoning shortcut is a distribution pθ (C | X) that achieves maximal log-likelihood on the training set but does not match the ground-truth concept distribution,
> --- `kb/sources/.snapshots/marconato-analysis-and-mitigation-of-reasoning-shortcuts.md` @ `sha256:52170a870ba5d9d14d97a20db62e29a011884ca3db969069d078e8d6c60a361b` — Definition 1

> Example 3 (XOR task). Consider a task with three binary ground-truth concepts G = (G1 , G2 , G3 ) in which the label Y is the parity of these bits, that is K = (Y = G1 ⊕ G2 ⊕ G3 ). Each label Y ∈ {0, 1} can be inferred from four possible concept vectors g, meaning that knowing y is not sufficient to identify the g it was generated from. In this case, it is impossible to pin down the ground-truth distribution p∗ (C | G; K) even if all possible combinations of inputs x are observed.
> --- `kb/sources/.snapshots/marconato-analysis-and-mitigation-of-reasoning-shortcuts.md` @ `sha256:52170a870ba5d9d14d97a20db62e29a011884ca3db969069d078e8d6c60a361b` — Example 3

> XOR MNIST-Addition DPL SL LTN DPL SL LTN – 100% 100% 100% 96.7% 82.9% 100% DIS 0% 0% 0% 0% 0% 0% Table 2: Q1: Disentanglement (DIS) can be very powerful to lower the frequency of RSs on XOR and MNIST-Addition data sets (the lower the better). Results are averaged over 30 optimal runs.
> --- `kb/sources/.snapshots/marconato-analysis-and-mitigation-of-reasoning-shortcuts.md` @ `sha256:52170a870ba5d9d14d97a20db62e29a011884ca3db969069d078e8d6c60a361b` — Table 2, order of methods and frequencies

> To this end, for each NeSy architecture, we train several models using different seeds and stop as soon as we obtain 30 models with likelihood ≥ 0.95. Then, we measure the percentage of models that have acquired a RS. We do the same also for models modified to ensure they are disentangled (DIS in the Table), see Appendix C for details.
> --- `kb/sources/.snapshots/marconato-analysis-and-mitigation-of-reasoning-shortcuts.md` @ `sha256:52170a870ba5d9d14d97a20db62e29a011884ca3db969069d078e8d6c60a361b` — §6 Q1, stopping criterion

> Table 3: Q2: Impact of mitigation strategies. We report the F1 -score on the labels (Y) and concepts (C). All tested methods incorporate DIS and are averaged over 10 runs. Top: NeSy methods combined with R, C, H on MNIST-EvenOdd. Bottom: evaluation on single tasks vs MTL on MNIST-AddMul.
> --- `kb/sources/.snapshots/marconato-analysis-and-mitigation-of-reasoning-shortcuts.md` @ `sha256:52170a870ba5d9d14d97a20db62e29a011884ca3db969069d078e8d6c60a361b` — Table 3, measurements and runs

> MNIST-AddMul A DD M ULT M ULTI O P DPL F1 (Y)
> --- `kb/sources/.snapshots/marconato-analysis-and-mitigation-of-reasoning-shortcuts.md` @ `sha256:52170a870ba5d9d14d97a20db62e29a011884ca3db969069d078e8d6c60a361b` — Table 3, task order

> 68.1 ± 6.7 0.0 ± 0.0 99.5 ± 0.2 0.0 ± 0.1 67.4 ± 0.1 100.0 ± 0.0 37.6 ± 0.2 100.0 ± 0.0 76.1 ± 11.7 98.1 ± 0.5 100.0 ± 0.0 99.8 ± 0.1 100.0 ± 0.0 99.8 ± 0.1 98.3 ± 0.2
> --- `kb/sources/.snapshots/marconato-analysis-and-mitigation-of-reasoning-shortcuts.md` @ `sha256:52170a870ba5d9d14d97a20db62e29a011884ca3db969069d078e8d6c60a361b` — Table 3, lower panel, first columns are DeepProbLog label then concept F1, Add, Mult and MultiOp

> Label and concept quality is measured using the F1 score on the macro average measured on the test set. From here onward, all models are disentangled by construction
> --- `kb/sources/.snapshots/marconato-analysis-and-mitigation-of-reasoning-shortcuts.md` @ `sha256:52170a870ba5d9d14d97a20db62e29a011884ca3db969069d078e8d6c60a361b` — §6 Q2, test metric

> Next, we evaluate the impact of multi-task learning on an arithmetic task, denoted MNIST-AddMul. Here, the model observes inputs x ∈ {( , ), ( , ), ( , )} and has to predict both their sum and their product, either separately (no MTL) or jointly (MTL).
> --- `kb/sources/.snapshots/marconato-analysis-and-mitigation-of-reasoning-shortcuts.md` @ `sha256:52170a870ba5d9d14d97a20db62e29a011884ca3db969069d078e8d6c60a361b` — §6 Q2, AddMul task (inline digit images missing from extraction)

> When considering disentanglement, we processed each digit with the encoder in Table 7 and then stacked the two concepts together.
> --- `kb/sources/.snapshots/marconato-analysis-and-mitigation-of-reasoning-shortcuts.md` @ `sha256:52170a870ba5d9d14d97a20db62e29a011884ca3db969069d078e8d6c60a361b` — Appendix C, separate digit processing

> For multiplication, we have that since α(1) · α(3) = 3 it can be either α(1) = 1 or α(1) = 3. In both cases, it holds that α(0) = 0 and α(2) can be arbitrary. Hence, there are in total 2 · 4 possible det-opts. In MTL, the reasoning shortcut for the addition does not hold since it leads to a sub-optimal solution for multiplication.
> --- `kb/sources/.snapshots/marconato-analysis-and-mitigation-of-reasoning-shortcuts.md` @ `sha256:52170a870ba5d9d14d97a20db62e29a011884ca3db969069d078e8d6c60a361b` — Appendix C.2.4, incompatibility of the shortcut

> The idea is to train a NeSy predictor over T tasks sharing the same ground-truth concepts G but differing prior knowledge K(t) , for t ∈ [T ]. E.g., one could learn a model to predict both the sum and product of MNIST digits, as in our experiments (Section 6). Intuitively, by constraining the concepts to work well across tasks, MTL leaves less room for unintended semantics.
> --- `kb/sources/.snapshots/marconato-analysis-and-mitigation-of-reasoning-shortcuts.md` @ `sha256:52170a870ba5d9d14d97a20db62e29a011884ca3db969069d078e8d6c60a361b` — §5.1, rationale for joint learning

> In MNIST-Addition (cf. Example 1) the goal is to correctly predict the sum of two MNIST digits, e.g., x = ( , ) and y = 3. In both tasks, the training set contains examples of all possible combinations of concepts, i.e., supp(G) = G.
> --- `kb/sources/.snapshots/marconato-analysis-and-mitigation-of-reasoning-shortcuts.md` @ `sha256:52170a870ba5d9d14d97a20db62e29a011884ca3db969069d078e8d6c60a361b` — §6 Q1, training coverage; digit images missing from extraction

> Figure 13: CM on the product task. (Left) DPL picks a RS where it fails to capture the correct semantics of all digits, except 0, (Middle, Right) SL, and likewise LTN, acquires a RS where it never predicts correctly the digit 2. Figure 14: CM on MTL. Once the predictors are trained for solving addition and multiplication jointly through MTL, they all successfully acquire the concepts with the intended semantics: all confusion matrices are very close to being diagonal.
> --- `kb/sources/.snapshots/marconato-analysis-and-mitigation-of-reasoning-shortcuts.md` @ `sha256:52170a870ba5d9d14d97a20db62e29a011884ca3db969069d078e8d6c60a361b` — Appendix C.8, product and joint predictions

> For the joint prediction, i.e., without disentanglement, we used the encoder in Table 6.
> --- `kb/sources/.snapshots/marconato-analysis-and-mitigation-of-reasoning-shortcuts.md` @ `sha256:52170a870ba5d9d14d97a20db62e29a011884ca3db969069d078e8d6c60a361b` — Appendix C, original two-digit input

## Connections Found

[An exhaustive outcome check can establish a rule without identifying its mechanism](../theory/checked-outcome-licenses-episode-retention-not-abstraction.md). Example 3 sharpens the problem: even if we know exactly how the final step works, we may not know what its inputs mean. Suppose the last step reports whether an odd number of three bits are set. Inverting the first two bits changes the count by zero or two. Every one of the eight answers stays correct. This particular inversion is our illustration.

## Learning Claims (our opinion)

Consider DeepProbLog (DPL), which applies probabilistic logic to the outputs of a neural network. On MNIST-Addition, the model must give the sum of two handwritten digits. The authors report shortcuts in 96.7% of the selected DPL models without the architectural restriction, versus none when the model processed each digit separately. They trained until they had 30 models per condition with likelihood at least 0.95 (Table 2). These are rates among qualifying models, not among all attempts.

For the predictor and training procedure, excluding the researchers, the [theory-builder conditions](../theory/definitions/theory-builder.md) split as follows:

- **Localized content:** The supplied rules state identifiable commitments. Naming a digit output does not state the learned rule for recognizing that digit in the weights.
- **Consumption:** The addition rule uses the predicted digits to determine which sums they support.
- **Content-directed criticism:** An error on a sum does not itself state an objection to the addition rule or explain which digit the network misread. The researchers, not the predictor, question the setup.
- **Iteration:** Weight updates affect subsequent predictions through training and evaluation. No retained criticism of a stated rule shapes a subsequent revision. Independent runs do not demonstrate accumulation across runs or problems.

On a restricted set of digit pairs (MNIST-AddMul), the researchers kept separate digit processing and changed what the model had to predict. In the multiplication task, DPL recognized zero but confused other digits. With both addition and multiplication the predicted digits nearly matched the true ones (Appendix C.8). The second task can help by [constraining](../theory/definitions/constraining.md) what counts as a solution: Appendix C.2.4 gives a way to misread digits that preserves the sums but not the products. The comparison tests joint training, not transfer to an unseen operation.

## Extractable Value

1. **Look for changes the final operation hides.** If the change preserves every possible answer, adding cases to that test cannot expose it. [quick-win]
2. **Choose a second check by the error it exposes.** A learner that flips two bits can still give the right parity. Asking whether the first bit is set exposes that error but leaves other paired flips possible. [experiment]

## Limitations (our opinion)

Separate processing alone need not solve the parity problem. With different rules at different positions, two rules can each invert one bit. With the same deterministic rule at all three positions, inversion changes parity, and a constant answer cannot handle both odd and even inputs. This is a restriction on the available rules, not a prediction about how readily a network will learn one.

The Table 2 comparison changes the architecture. It does not isolate a single cause of the difference. Table 3 reports averages over ten runs, not shortcut frequencies. The extracted text separates some columns from their headings and drops digit images. Use the original table for numerical comparisons and the figure captions for the qualitative contrast.

## Recommended Next Action

Add the paired-bit flip to the exhaustive-testing paragraph of [A checked outcome licenses retaining an episode, not abstracting its explanation](../theory/checked-outcome-licenses-episode-retention-not-abstraction.md) as a worked example of two intermediate errors that no additional input to the same outcome check can expose.
