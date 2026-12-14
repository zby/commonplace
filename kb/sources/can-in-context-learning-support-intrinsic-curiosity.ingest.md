---
description: "A frozen predictor can reward informative queries in independent trials. In stateful environments, predicting what happens next need not mean learning the rules that produced it."
source: https://openreview.net/pdf?id=aHSKeImV3Z
captured: "2026-12-08"
capture: pdftotext
capture_scope: full-source
genre: scientific-paper
snapshot_sha256: a7564cc164e11c1aa3b110b5d89cda4fc94d7efe02fdf27369385e043b23d371
ingested: "2026-12-08"
type: types/ingest-report.md
tags: [learning-theory, evaluation]
learning_claims: true
domains: [intrinsic curiosity, in-context learning, Bayesian experimental design, information gain]
---

# Ingest: Can In-Context Learning Support Intrinsic Curiosity?

## Classification

[Elmoznino, Bhardwaj and colleagues](https://openreview.net/pdf?id=aHSKeImV3Z), researchers at Google, Mila and Université de Montréal, give an impossibility proof, derive bounds under narrower assumptions and test the resulting rewards in three simulated environments.

## Summary

Can an agent tell which observation taught it the most without retraining its predictor? The authors score an observation by how much including it, rather than masking it, improves the frozen predictor’s log-likelihood for the rest of the episode. Even an exact Bayesian predictor cannot supply a universally unbiased measure of information gained about the environment’s hidden rules from finitely many trajectory likelihoods: knowing the current state can help predict the next even when the rules are already known. When outcomes instead depend only on the chosen query and a fixed hidden environment, the expected summed score bounds information gain from below and approaches it as enough future trials identify the environment. In Gaussian function estimation, Mastermind and a version of Alchemy with freely chosen starting stones, policies trained with this reward collected more informative data under noise than policies rewarded for surprise alone.

## Contribution assessment (our opinion)

The strongest result is a limit on what the predictor’s outputs can tell us, not a claim that one curiosity reward wins everywhere. Two environments can agree on the distribution of every trajectory up to a fixed horizon yet differ in how much a transition reveals about their dynamics. This rules out repairing the general estimator just by choosing a cleverer function of those likelihoods. Extending an earlier single-future-outcome score to the whole remaining episode matters because, in independent trials, a long future can distinguish environments that one outcome cannot. The experiments show useful policies at short horizons, not optimal exploration in general.

## Quotes

> Here, rsur is classical predictive surprisal.
> --- `kb/sources/.snapshots/can-in-context-learning-support-intrinsic-curiosity.md` @ `sha256:a7564cc164e11c1aa3b110b5d89cda4fc94d7efe02fdf27369385e043b23d371`

> To measure the quality of the collected trajectory hT , we evaluate on a set of validation points on the grid. Let (Xval ,Yval )={(x̃j ,ỹj )}M j=1 be a random subset of the episode’s ground-truth GP inducing points. Regardless of whether ρ is a Bayesian oracle or a trained PFN, we validate by conditioning PM 1 ∗ the oracle ρ∗ on the trajectory hT and report the mean log-likelihood
> --- `kb/sources/.snapshots/can-in-context-learning-support-intrinsic-curiosity.md` @ `sha256:a7564cc164e11c1aa3b110b5d89cda4fc94d7efe02fdf27369385e043b23d371`

> Since the environment contains aleatoric noise, we observe a stark divergence in performance between the rewards. As shown in Figure 2, both the random baseline and the policy trained with rsur perform significantly worse than those trained with rdl and rsum. We note that the validation log-likelihood steadily decreases over training, despite rsur increasing (Figure E.2).
> --- `kb/sources/.snapshots/can-in-context-learning-support-intrinsic-curiosity.md` @ `sha256:a7564cc164e11c1aa3b110b5d89cda4fc94d7efe02fdf27369385e043b23d371`

> The abductive term captures kernel-mediated coupling between st and the next observation st+1 that is not explained by their common dependence on θ.
> --- `kb/sources/.snapshots/can-in-context-learning-support-intrinsic-curiosity.md:330-331` @ `sha256:a7564cc164e11c1aa3b110b5d89cda4fc94d7efe02fdf27369385e043b23d371` — Section 4.2, Theorem 3

> Among ρ-implementable rewards in F, no finite-horizon estimator identifies BIG (Theorem 1); rsur and rsum exemplify the bias structure, the former acquiring an aleatoric “noisy TV” offset (Theorem 2) and the latter a persistent one-step abductive (Theorem 3).
> --- `kb/sources/.snapshots/can-in-context-learning-support-intrinsic-curiosity.md:346-348` @ `sha256:a7564cc164e11c1aa3b110b5d89cda4fc94d7efe02fdf27369385e043b23d371` — Section 4.2 summary

> We now consider Bayesian Experimental Design (BED) environments, where the transition kernel satisfies p(st |st−1,at−1,θ)=p(st |at−1,θ) — the effect of action at depends on θ but not on the current state. This covers any sequential experiment with trials conditionally independent given θ and the action sequence, such as active learning. Aleatoric biases remain, and rsur’s decomposition is unchanged (Theorem 2). But, any abductive bias of the form seen in Theorem 3 vanishes structurally, simplifying rsum:
> --- `kb/sources/.snapshots/can-in-context-learning-support-intrinsic-curiosity.md:360-364` @ `sha256:a7564cc164e11c1aa3b110b5d89cda4fc94d7efe02fdf27369385e043b23d371` — Section 4.3, BED setting

> Thus rsum is an asymptotically unbiased BIG estimator in BED.
> --- `kb/sources/.snapshots/can-in-context-learning-support-intrinsic-curiosity.md:368-368` @ `sha256:a7564cc164e11c1aa3b110b5d89cda4fc94d7efe02fdf27369385e043b23d371` — Section 4.3, Corollary 3.1

> Our goal is to train a policy πϕ(at | ht,st) under a “meta-RL” setting (Duan et al., 2016) in which episodes are rolled out from environments sampled from p(θ). Crucially, there is no notion of “task” or “extrinsic” reward.
> --- `kb/sources/.snapshots/can-in-context-learning-support-intrinsic-curiosity.md:86-88` @ `sha256:a7564cc164e11c1aa3b110b5d89cda4fc94d7efe02fdf27369385e043b23d371` — Section 2, intrinsic curiosity objective

> We assume that ρ has been pretrained offline to perform next-state predictions on trajectories of BAMDPs sampled from prior p(θ) with uniform action selection — ρ is then frozen when training the policy.
> --- `kb/sources/.snapshots/can-in-context-learning-support-intrinsic-curiosity.md:101-103` @ `sha256:a7564cc164e11c1aa3b110b5d89cda4fc94d7efe02fdf27369385e043b23d371` — Section 2, frozen in-context learner

> We retain the BAMDP setup of Section 2 and additionally write ht′ \t for the history ht′ with st replaced by a “mask” token — a counterfactual manipulation of ρ’s context used by learning-progress-style rewards.
> --- `kb/sources/.snapshots/can-in-context-learning-support-intrinsic-curiosity.md:170-171` @ `sha256:a7564cc164e11c1aa3b110b5d89cda4fc94d7efe02fdf27369385e043b23d371` — Section 4.1, context masking

> Corollary 3.1 (Decomposition of rsum in BED). Under (i)–(v), E[rtsum |ht,at:T −1] = I(st;θ |ht) − I(st;θ |ht,at:T −1,st+1:T ), i.e., the abductive of Theorem 3 vanishes structurally. As T →∞, E[rtsum]→I(st;θ |ht).
> --- `kb/sources/.snapshots/can-in-context-learning-support-intrinsic-curiosity.md:365-367` @ `sha256:a7564cc164e11c1aa3b110b5d89cda4fc94d7efe02fdf27369385e043b23d371` — Section 4.3, Corollary 3.1

## Connections Found

The noisy Gaussian function experiment gives a controlled comparison for [testing a search controller by what it brings to stronger evaluation](../theory/a-search-controller-is-tested-by-what-it-brings-to-stronger-evaluation.md). Every policy’s observations went to the same Bayesian predictor for evaluation on held-out function values. As the surprise-seeking policy earned more reward, its validation score fell: it sought noisy locations. This separates the score for choosing a query from the usefulness of its answer for prediction. It does not measure whether the answer changes a KB decision.

## Learning Claims (our opinion)

Two things adapt on different timescales. Within an episode, each query and outcome enters the history, changing the predictions of a model pretrained on randomly sampled trials. The inferred function, code or rule set is specific to that episode. Across training episodes, reward updates a separate policy’s weights; what persists is a way to choose queries, not what the last secret code was. Better validation results than random querying in the noisy tasks support improved capacity to gather useful observations within the tested task families.

Against the [theory-builder conditions](../theory/definitions/theory-builder.md), the learned predictor exposes individual observations and predictions, but no stated conjecture about the hidden rules. There is direct evidence of consumption: predictive scores determine the policy’s training reward. Masking tests an observation’s contribution to a prediction, not a criticism of what a conjectured rule says. New observations shape later queries and policy updates shape later episodes, but neither loop is shown to retain a criticism for the next round. The result supports learning without establishing theory building.

## Extractable Value

1. **Keep the evaluator fixed when comparing query policies.** The Gaussian experiment uses the same held-out targets and oracle even when the training reward comes from a learned predictor. That design can expose a policy that gets better at earning its score while collecting worse evidence. [quick-win]
2. **Ask what the later prediction is about before crediting an earlier observation.** In independent trials with an exact Bayesian predictor, the expected benefit on future predictions bounds information gain from below. In a stateful transcript, an observation may instead predict its immediate consequences. Removing a KB note and rescoring the rest of the transcript would not, by itself, distinguish these explanations. [just-a-reference]

## Limitations (our opinion)

The positive bounds assume a predictor calibrated to the environment prior, including when information is withheld. The alternative reward that rescores the observed outcome after hypothetically repeating its query gives an upper bound in independent trials; its bias vanishes as the past grows, when the information left to gain also vanishes. Neither bound certifies a particular finite-episode score. A policy trained to maximize a learned score can seek histories rarely seen during random-query pretraining. In noisy Mastermind and Alchemy, even the validation predictor is learned, unlike the independent oracle check in the Gaussian experiment. The comparisons vary rewards within the supplied query interfaces, not the choice of interface: Alchemy would no longer have independent trials if the next potion had to act on the preceding output stone.

## Recommended Next Action

Add the noisy Gaussian function experiment to [the search-controller evaluation note](../theory/a-search-controller-is-tested-by-what-it-brings-to-stronger-evaluation.md) as a worked example of rising selection reward alongside falling held-out predictive quality.
