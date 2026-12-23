---
description: "When a decision-maker's refusals determine which outcomes exist, scoring a replacement on observed outcomes misleads; contraction recovers a bounded comparison from varied decision-makers"
source: https://www.cs.cornell.edu/home/kleinber/kdd17-selective.pdf
captured: "2026-12-23"
capture: pdftotext
capture_scope: full-source
doi: "10.1145/3097983.3098066"
genre: scientific-paper
snapshot_sha256: 54131459c56ee975bfb4ca2e49f83eadff3d217834b4da0db63a0a3f320fbb9e
ingested: "2026-12-23"
type: types/ingest-report.md
tags: [evaluation, warranted-autonomy]
domains: [selective-labels, missing-outcomes, human-vs-model-decisions, unmeasured-confounding]
---

# Ingest: The Selective Labels Problem

## Classification

A peer-reviewed KDD 2017 paper that formalizes an evaluation problem, proposes an estimator with a worst-case error bound, and tests it on synthetic and observational data.
Author: Himabindu Lakkaraju, Jon Kleinberg, Jure Leskovec, Jens Ludwig and Sendhil Mullainathan, a group spanning computer science and economics. The paper generalizes the authors' earlier study of judicial bail decisions.

## Summary

The paper asks how to compare a predictive model with human decision-makers when the humans' yes/no decisions determine which outcomes are observed. A judge who denies bail leaves no record of whether the defendant would have failed to appear or committed a crime. Judges may also use information the data do not record, so scoring only the labelled cases, or imputing the missing outcomes from recorded features, can mislead. The proposed method, contraction, starts from the cases accepted by the most lenient decision-maker and lets the model reject the riskiest of them until the acceptance rate matches a stricter decision-maker's. All remaining cases have observed outcomes, so the two failure rates can be compared. The method needs several decision-makers, effectively random assignment of cases among them, and different acceptance rates. It covers only acceptance rates up to that of the most lenient decision-maker. On synthetic data, where the true failure rate is known, contraction tracked it closely, while the imputation methods and the labelled-cases-only estimate made a model that was worse than the simulated judges look better than them. On bail, asthma-treatment and insurance data, contraction estimated lower failure rates for a gradient-boosted model than for the human decision-makers at every plotted acceptance rate. The true rates there are unknown.

## Contribution assessment (our opinion)

The problem looks important: consequential decisions often hide the outcomes needed to judge them, and randomizing the decisions may be unethical. The main contribution seems to be the general formulation together with a simple estimator whose dependence on leniency and agreement is explicit. The synthetic comparison is a useful criticism of the rival practice, because it shows a case in which imputation reverses the ranking of model and human. It demonstrates that such a reversal can occur, not how often it does. The real-data results are weaker support, since nothing there can expose an error in the estimate. That narrows the empirical claim without undermining the formulation or the bound. The authors present the work as an initial attempt and credit their own bail study with first handling the problem. From background knowledge, we guess that the formulation has been more influential than the estimator, but we have not checked the later literature.

## Quotes

> This results in a problem of selective labels: the process generates only a
> partial labeling of the instances, and the decision-maker’s choices—the very
> decisions we wish to compare the algorithm to—determine which instances even
> have labels at all.
> --- `kb/sources/.snapshots/selective-labels-problem-unobservables.md` @ `sha256:54131459c56ee975bfb4ca2e49f83eadff3d217834b4da0db63a0a3f320fbb9e` — Introduction, bail example

> suppose we wanted to predict which proposals for startup companies to fund,
> given data on early-stage investor decisions. Again, the challenge is that
> these investors generally obtain “soft information” from conversations with
> the founders that would be difficult to record as features, and we only learn
> the success or failure of the startup proposals that were in fact funded.
> --- `kb/sources/.snapshots/selective-labels-problem-unobservables.md` @ `sha256:54131459c56ee975bfb4ca2e49f83eadff3d217834b4da0db63a0a3f320fbb9e` — Introduction, startup-funding example

> A common strategy for addressing missing labels is to randomly acquire labels
> on hard-to-reach parts of the distribution, for example via experiments.
> (Consider for example the way in which one might acquire additional labels in
> a recommender system by showing suggestions that may not be ranked first by
> the underlying algorithm.) A key feature of our motivating applications,
> however, is that they arise in domains where such experimentation is simply
> infeasible. Exactly because these decisions—releasing a defendant or
> withholding treatments—is consequential, it is impractical and very often
> unethical to randomize decisions on a subset of instances simply to increase
> the variability in the evaluation data.
> --- `kb/sources/.snapshots/selective-labels-problem-unobservables.md` @ `sha256:54131459c56ee975bfb4ca2e49f83eadff3d217834b4da0db63a0a3f320fbb9e` — Introduction, third aspect of the problem

> Our framework makes use of the fact that many domains involving selective
> labels have the following features: (i) We have data on many decision-makers
> rather than just one; (ii) These different decision-makers have a similar pool
> of cases, so that it is as if the instances had been randomly assigned across
> them; and (iii) The decision-makers differ in the thresholds they use for
> their yes-no decisions.
> --- `kb/sources/.snapshots/selective-labels-problem-unobservables.md` @ `sha256:54131459c56ee975bfb4ca2e49f83eadff3d217834b4da0db63a0a3f320fbb9e` — Introduction, “The present work”

> To achieve this we make use of the heterogeneity among decisionmakers via
> technique, which we call contraction. Starting with the decision-makers of
> high acceptance rates, we use algorithmic predictions to “contract” the set of
> instances they accept until it is scaled back to acceptance rates matching
> that of stricter decisionmakers.
> --- `kb/sources/.snapshots/selective-labels-problem-unobservables.md` @ `sha256:54131459c56ee975bfb4ca2e49f83eadff3d217834b4da0db63a0a3f320fbb9e` — Introduction, “The present work”

## Connections Found

The source is a technical basis for claims about evidence that a decision removes. It says nothing about knowledge bases or software agents, so each application below is our inference.

It **is evidence for** [A guard can hide the evidence that would show it is unnecessary](../theory/a-guard-against-a-conjectured-requirement-removes-the-experiment-that.md). A refusal, like a guard, prevents the outcome that would test it. The paper adds a condition under which part of that evidence survives: comparable cases reach decision-makers of different strictness. The most lenient one then supplies outcomes for cases a stricter one would have refused. Cases that everyone refuses remain untested.

It **compares with** [False-positive generation is filtered; false-positive acceptance becomes operative](../theory/false-positive-generation-is-filtered-before-retention.md) on which evaluator errors later produce evidence. In the paper's setting a wrongful acceptance can show up as a failure, while a wrongful refusal produces no outcome. The note covers wrongful acceptance and search omissions, but not the evaluator's wrongful rejections. The paper exposes that gap without contradicting the note's claim.

For a design that relies on decision records, **see also** [Authority grades and learning from operator decisions](../reference/proposals/authority-grades-and-learning-from-operator-decisions.md). The proposal already warns that a record of only what reached the operator cannot show a wrongly declined finding. The paper shows what one correction would require. A single operator's record does not supply several decision-makers with different thresholds and comparable cases.

Two source terms differ from their use here. *Contraction* means shrinking an accepted set of cases, not contracting a system boundary to exclude human contributors. *Acceptance* means a yes decision that makes an outcome observable, not retention of a proposed change.

## Extractable Value

1. **A filter's refusals can hide its own errors** -- when refusal prevents the outcome, monitoring accepted cases can reveal wrongful acceptances but not wrongful refusals. This has high reach because it follows from the structure of the decision, not from bail. It applies to a KB gate only when rejection prevents the outcome from being learned; a retained candidate that can still be tried or judged is a different case. [quick-win]
2. **Varied strictness can recover part of the missing evidence** -- comparable cases sent to evaluators with different thresholds allow a stricter policy to be tested on the lenient evaluator's outcomes. This qualifies the guard note's account of lost evidence and suggests a design for gates or operators. Nothing can be learned this way about a policy more lenient than the most lenient evaluator. [experiment]
3. **What the comparison warrants about handing over decisions** -- contraction directly measures a hybrid policy: the lenient human decides first, then the model rejects more. A claim about the model acting alone also depends on what would have happened in cases the human refused and the model would accept. The error bound grows with the share of those cases, so a favorable result supports adding a model as a further filter more directly than removing the human. [just-a-reference]
4. **Scoring only cases with outcomes can reverse a ranking** -- in the synthetic data, the labelled-cases-only and imputation estimates understated the model's failures because the judges used information absent from the data. At one setting of the hidden variable's weight, contraction's mean absolute error was 6.4 times smaller than the best imputation method's. The warning transfers; the size of the difference belongs to that simulation. [just-a-reference]

## Limitations (our opinion)

- **Closeness to the truth is shown only on synthetic data.** The simulation satisfies random assignment and varied acceptance rates by construction, and its judges decide from the same recorded and hidden variables, with the same weights, that drive the outcome. It does not test judges who misuse hidden information or cases assigned non-randomly.
- **Real-data accuracy is inferred from agreement.** The model and the most lenient decision-makers agreed on 0.891, 0.932 and 0.718 of the refused cases for bail, asthma and insurance. The paper concludes that the estimates are close to the true values, but the text does not report the resulting error bounds or compare them with the human–model gaps. The insurance result has the least support from agreement.
- **The random-assignment check is indirect.** It tests whether decision-maker identity predicts an outcome estimate built from recorded features. It cannot detect assignment related to unrecorded features, which are the paper's central concern, and failing to reject the null hypothesis does not establish random assignment.
- **The bound does not cover every source of error.** It limits error from disagreement about refused cases if the three conditions hold. It does not address violations of those conditions, and the synthetic error also grew when the most lenient decision-maker had fewer cases.
- **The comparison fixes the decision structure.** Every case gets one yes/no decision, one recorded failure measure and, on real data, a reported gradient-boosted model. The results compare policies at matched acceptance rates within that structure. They do not compare other divisions of work, such as showing the model's score to the human, or establish that failure rate captures all the costs of a refusal.

## Recommended Next Action

Update [False-positive generation is filtered; false-positive acceptance becomes operative](../theory/false-positive-generation-is-filtered-before-retention.md): in "What the claim covers, and what it does not", add the evaluator's wrongful rejections as a separate error, state that they stay hidden when rejection prevents the outcome from being observed, and cite this ingest for the bail example and the varied-strictness condition.
