---
description: "InterContiNet preserves certified predictions on training examples without replay. Nested weight intervals protect a floor, not the current model’s accuracy on unseen inputs."
source: https://proceedings.mlr.press/v162/wolczyk22a/wolczyk22a.pdf
captured: "2027-01-01"
capture: pdftotext
capture_scope: full-source
genre: scientific-paper
snapshot_sha256: d27923d9709c40068cdadd35bf9a33facca7d346723e2662df4cc60ee8aae4b3
ingested: "2027-01-01"
occasion: "As a learner accumulates capabilities, when does the organization of earlier work make it affordable to add a capability while preserving earlier ones?"
type: types/ingest-report.md
domains: [InterContiNet, hyperrectangle training, interval bound propagation, catastrophic forgetting]
tags: [continual-learning, learning-theory]
learning_claims: true
---

# Ingest: Continual Learning with Guarantees via Weight Interval Constraints

## Classification

The [ICML 2022 paper](https://proceedings.mlr.press/v162/wolczyk22a/wolczyk22a.pdf) derives a loss bound, specifies a training algorithm and compares it with sequential training and regularization baselines on four image datasets. Maciej Wołczyk, Karol J. Piczak and colleagues report their own method and experiments.

## Summary

InterContiNet keeps an interval for each neural network weight. Together the intervals form a box. If the correct class’s lower score bound for a training image exceeds every rival’s upper bound, every model in the box classifies that image correctly. Fitting each new box inside its predecessor preserves those certified predictions without replay. The guarantee protects a floor, not the accuracy of the model at the box center. To decide when to stop tightening the box, the authors use estimates from recent batches rather than checking the whole training set (§4). On split FashionMNIST with a shared two-output classifier, they report faster shrinkage and worse adaptation to later tasks at higher thresholds (Figure 3). On split CIFAR-100, InterContiNet still acquired new classifications late in a 20-task sequence but trailed the comparison method Learning without Forgetting by a wide margin (Figures 4–5). That run used task-specific outputs and a target of only 0.05 times current training accuracy (Table 7).

## Contribution assessment (our opinion)

For applications that cannot retain old examples, the advantage over merely penalizing weight changes is a checkable statement about every permitted future model. That seems more significant than the accuracy results, which depend on the task setup. Even the polynomial-time result in Appendix B concerns intersecting given boxes, not finding a useful common solution whenever one exists.

## Quotes

> each task is represented by a hyperrectangle in the parameter space, fully contained in the hyperrectangles of the previous tasks.
> --- `kb/sources/.snapshots/continual-learning-via-weight-interval-constraints.md` @ `sha256:d27923d9709c40068cdadd35bf9a33facca7d346723e2662df4cc60ee8aae4b3` — Abstract

> Although explicitly representing the region of valid solutions is not tractable, we show that using interval arithmetic we can efficiently compute the upper bound of the worst-case loss in this region to facilitate practical implementations.
> --- `kb/sources/.snapshots/continual-learning-via-weight-interval-constraints.md` @ `sha256:d27923d9709c40068cdadd35bf9a33facca7d346723e2662df4cc60ee8aae4b3` — §3

> we use the worst-case accuracy acc ˆ described in Section 3 and minimize the worst-case loss ˆl until the condition acc ˆ ≥ acc · acc thresh is satisfied, with acc being the train accuracy on the current task. We use running averages on the last few batches to efficiently estimate acc ˆ and acc.
> --- `kb/sources/.snapshots/continual-learning-via-weight-interval-constraints.md` @ `sha256:d27923d9709c40068cdadd35bf9a33facca7d346723e2662df4cc60ee8aae4b3` — Training procedure

> Figure 4. Results for parameter regularization methods for splitCIFAR-100 with 20 tasks, averaged over 3 seeds. InterContiNet is still able to learn new tasks at the end of the training.
> --- `kb/sources/.snapshots/continual-learning-via-weight-interval-constraints.md` @ `sha256:d27923d9709c40068cdadd35bf9a33facca7d346723e2662df4cc60ee8aae4b3` — Figure 4

> we summarize it by reporting the sum of all radii. Confirming the intuition, the valid region for models with higher acc thresh shrinks much faster, while for lower thresholds the impact is not as noticeable.
> --- `kb/sources/.snapshots/continual-learning-via-weight-interval-constraints.md` @ `sha256:d27923d9709c40068cdadd35bf9a33facca7d346723e2662df4cc60ee8aae4b3` — §5, interval widths

> In practice, we evaluate the model at the interval centers, which can leave a lot of leeway for the accuracy to fluctuate above the defined threshold. Secondly, these guarantees are computed on the training set.
> --- `kb/sources/.snapshots/continual-learning-via-weight-interval-constraints.md` @ `sha256:d27923d9709c40068cdadd35bf9a33facca7d346723e2662df4cc60ee8aae4b3` — Limitations

## Connections Found

This is a narrow counterpoint to the validation argument in [The readable-artifact loop is the tractable unit for continual learning](../theory/readable-artifact-loop-is-the-tractable-unit-for-continual-learning.md). Even if every weight changes, containment preserves an already certified floor without identifying which weights implement each skill. The floor may cover few examples. This does not settle attribution, rollback or regressions outside that guarantee.

## Learning Claims (our opinion)

The authors fit interval centers to current labels, freeze them, then tighten the radii to reduce an upper bound on worst-case cross-entropy. The previous box limits both steps. We count this as learning across tasks within a run: retained centers change predictions and retained radii change which updates can follow.

The authors report opposite rankings on split MNIST (Table 1). With task identity supplied to select a separate output layer (head), final mean accuracy across five tasks was 98.93% for InterContiNet versus 97.03% for Learning without Forgetting. With a single ten-class head and no task identity, the corresponding figures were 40.73% versus 49.37%. The protocols change the information available at inference as well as the heads, so the contrast does not isolate head separation.

The trainer uses explicit weight limits but does not meet the [theory builder](../theory/definitions/theory-builder.md) conditions. It preserves a prediction without identifying an [explicit classification rule](../theory/definitions/addressable-theory.md) one can point to and criticize for what it says. Loss gradients guide later updates, but they pass on no stated criticism of such a rule or of the box itself.

Our concern about the [limits on possible updates](../theory/learning-inside-a-fixed-decomposition-inherits-its-mistakes.md) is whether the box admits the move the next task needs. Two weights might need to move together to keep an old prediction correct. A box containing both the old and new settings must also admit their independent combinations. If one combination breaks the prediction, a box protecting it cannot include both settings. This is a possibility, not an explanation tested by the threshold study.

## Extractable Value

1. **Account for the containment check separately from the search for a new model.** Check that both endpoints of each new interval lie inside the previous interval. No older boxes are needed. For a fixed number D of constrained parameters, the authors count 2D values stored alongside the model being trained: one previous center and radius per parameter (§4). This count excludes any extra heads added for new tasks. [quick-win]
2. **Measure remaining capacity by what the next task requires.** In the shared-head FashionMNIST study, the authors track the sum of radii alongside first-task and current-task accuracy. We would not use that sum alone: it can be large even if the weights needed next can barely move. Likewise, test a KB update policy by whether its permitted edits include a needed change that preserves the specified earlier behavior. [experiment]

## Limitations (our opinion)

The authors distinguish training-set guarantees from observed accuracy at the center. The running estimate does not tell us how many distinct images the retained box certifies. Even a full training-set check leaves the [question of regressions on unseen inputs](../theory/readable-artifact-loop-is-the-tractable-unit-for-continual-learning.md) open. Changes to inference state outside the guarantee can also invalidate it: the authors exclude batch normalization because future running statistics affect predictions.

Appendix B assumes suitable intervals for individual examples. Their intersection can be empty even when a solution exists outside the chosen intervals. Nor does late adaptation on split CIFAR-100 show that the method retains that capacity under strong protection.

## Recommended Next Action

Add the nested-box case to the validation-radius discussion in [The readable-artifact loop is the tractable unit for continual learning](../theory/readable-artifact-loop-is-the-tractable-unit-for-continual-learning.md) as a case where replay is unnecessary for already certified predictions but the batch estimate alone cannot establish how much earlier behavior is protected.
