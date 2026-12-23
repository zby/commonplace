---
description: "Sah and Stiglitz model two fallible screens: accept-if-either loses fewer good projects, accept-if-both admits fewer bad ones; the better rule depends on what split verdicts are worth"
source: https://academiccommons.columbia.edu/doi/10.7916/D8Z328MW/download
captured: "2026-12-23"
capture: Ghostscript OCR with column splitting, from Internet Archive copy
capture_scope: full-source
doi: "10.7916/D8Z328MW"
genre: scientific-paper
snapshot_sha256: 9261d5367cd6b2bf12325532fc9a48ac30b4ed92d18bba7616e09dea49cd572f
ingested: "2026-12-23"
occasion: "When several fallible judges decide which uncertain research ideas to pursue, how does the way their judgments are combined change how many good ideas are turned down and how many bad ones are accepted, and when is each arrangement better?"
type: types/ingest-report.md
tags: [evaluation, learning-theory]
domains: [project-screening, hierarchy-polyarchy, serial-parallel-screening, organizational-economics]
---

# Ingest: The Architecture of Economic Systems: Hierarchies and Polyarchies

## Classification

A theoretical economics paper: it builds a formal model and derives propositions from it. It reports no data. Most proofs are left to a 1985 working paper.
Author: Raaj Kumar Sah (Yale) and Joseph E. Stiglitz (Princeton), in the *American Economic Review*, September 1986. The journal and the authors' standing in economic theory are strong signals, but they do not replace the omitted proofs.

## Summary

The paper asks how arranging fallible decision makers changes the errors of the whole system. Two screens each judge a project good or bad. In a "polyarchy" a project rejected by one screen goes to the other, so either can accept it. In a "hierarchy" both must accept it. If a screen accepts a project with probability `p`, and the two decisions are independent given the project's quality, the polyarchy accepts it with probability `p(2 - p)` and the hierarchy with `p²`. With identical screens, the polyarchy therefore accepts more good projects and more bad ones. Which arrangement yields more depends on the share of good projects, the gains and losses, and the screens' error rates. The paper then lets screens choose their own cutoffs on a noisy signal. Screens in a polyarchy set stricter cutoffs than those in a hierarchy, and stricter still if they coordinate. With chosen cutoffs the comparison is less settled: the authors give sufficient conditions and special cases rather than a full answer. They present the two arrangements as suggestive of market and bureaucratic economies.

## Contribution assessment (our opinion)

The problem is important: many organizations must choose among uncertain projects using people who make mistakes. The paper's main step is to treat the arrangement of decision makers as a cause of error in its own right, separate from their individual skill. It replaces two one-sided views, that decentralization gives good ideas more chances and that hierarchy provides checks, with a model in which both are true and the balance can be calculated. The result for fixed error rates is simple and follows from the stated assumptions. The result that screens should adjust to their place in the arrangement seems the deeper insight, because it shows that swapping the arrangement alone is not a fair comparison. The performance results with chosen cutoffs are weaker. They depend on special conditions, and our numerical check below did not reproduce one of them for three common noise shapes. From background knowledge, we guess that the paper became a starting point for later work on organizations and committees, but we have not checked that literature or the paper's originality.

## Quotes

> A polyarchy accepts a larger proportion of good as well as bad projects compared to a hierarchy
> --- `kb/sources/.snapshots/sah-stiglitz-hierarchies-polyarchies.md` @ `sha256:9261d5367cd6b2bf12325532fc9a48ac30b4ed92d18bba7616e09dea49cd572f` — after Proposition 1

## Connections Found

For the question about research ideas, the source is a technical basis. It shows how two rules for combining judges trade one error for the other, and what decides between them. It concerns economic projects, so applying it to research ideas or KB review is our inference.

Three terms need care. "Hierarchy" here means screens in series, not nested parts. A "Type-I error" is rejecting a good project and a "Type-II error" is accepting a bad one. In defect review the direction flips: a reviewer's flag counts against the candidate, so "either reviewer flags it" corresponds to the hierarchy.

The source **compares with** [False-positive generation is filtered; false-positive acceptance becomes operative](../theory/false-positive-generation-is-filtered-before-retention.md) on whether judging again can recover an error. The note says that a second pass with an unchanged oracle is not a second chance. In the source, a second screen with the same acceptance probabilities does provide one, because its decision is independent. The two agree once correlation is stated: if the second pass always repeats the first verdict, it changes nothing.

It also **compares with** [Error correction works with above-chance oracles and decorrelated checks](../theory/error-correction-works-above-chance-oracles-with-decorrelated-checks.md) on what a repeated check buys. The note describes votes over many checks, which can reduce both errors. With two equally strict checks under either of the source's rules, one error falls and the other rises.

[Empirical regularities can support higher-level explanations](../theory/empirical-regularities-can-support-higher-level-explanations.md) **compares** the same pair of rules for reviewers whose findings overlap. It measures overlap and counts only real defects. The source assumes independence but prices both kinds of error. Together they show what a full comparison needs.

It **compares with** [A complete record of our choices can hide good ideas we rejected](../theory/a-complete-record-of-our-choices-can-hide-good-ideas-we-rejected.md) on giving a rejected idea another chance. The source shows when a second selector raises expected output, counting the bad projects it also admits. It says nothing about what the outcome teaches about the first choice.

Two sources mark its edges. [Elkan on cost-sensitive learning](./elkan-foundations-of-cost-sensitive-learning.ingest.md) **compares** on setting a cutoff: Elkan derives one for a single decision, while here the best cutoff also depends on who judges before or after. [Siler, Lee and Bero](./siler-lee-bero-scientific-gatekeeping-20261223.ingest.md) **compares** as an observed case. Desk review followed by peer review resembles a hierarchy, and submission to another journal resembles a polyarchy. The mapping is ours, and resubmitted papers may have been revised, which the model does not allow.

## Extractable Value

1. **The choice between the rules is a choice about split verdicts** -- both rules accept an idea when both judges like it and reject it when neither does. They differ only when the judges disagree. The source shows that accept-if-either is better exactly when split-verdict projects are worth undertaking on average. For fixed error rates that means `α·z1·p1(1 - p1) > (1 - α)·z2·p2(1 - p2)`. Here `α` is the share of good ideas, `z1` the net gain from a good one, `z2` the net loss from a bad one, and `p1` and `p2` the chances that a judge accepts a good or a bad idea. This has high reach because it turns a question about organization into one about a visible set of cases. [quick-win]
2. **A usable rule for research ideas** -- this step is ours. Suppose a trial costs `k`, a good idea is worth `V` before that cost, and a bad one yields nothing. Then pursue split-verdict ideas when their chance of being good is at least `k / V`. For illustration, let one idea in ten be good, and let each judge accept 60% of good ideas and 20% of bad ones. About 14% of split-verdict ideas are then good. If a good idea is worth 20 trials, accept-if-either wins. If it is worth 5, accept-if-both wins. [quick-win]
3. **How much each error changes** -- with the same illustrative judges, accept-if-either turns down 16% of good ideas and accepts 36% of bad ones. Accept-if-both turns down 64% and accepts 4%. One judge alone turns down 40% and accepts 20%. By our calculation, one judge's expected yield always lies exactly midway between the two rules at fixed error rates, before counting the cost of judging. A second judge therefore helps under one rule and hurts under the other, except at a tie. [quick-win]
4. **Reset the judges' strictness when the rule changes** -- if either judge can accept, each should be stricter than if both must agree, because nobody will recheck an acceptance and some ideas have already been rejected elsewhere. Judges who ignore their effect on each other are not strict enough for the best joint result. Comparing two rules with unchanged instructions to the judges therefore compares the wrong things. This could be tested with LLM reviewers whose acceptance bar can be varied. [experiment]
5. **"Most ideas are bad" does not settle the choice** -- at fixed error rates, a worse mix favors accept-if-both. When judges reset their cutoffs, the paper's example with uniform noise and equal gains and losses gives the opposite: accept-if-either wins when fewer than half the projects are good. We reproduced that numerically. With normal noise the direction reversed again, and accept-if-both won at every share below one half that we tried. The conclusion depends on how the judges err, so it should not be quoted as a general result. [deep-dive]
6. **Independence is what the second judge contributes** -- this extension is ours. If two equally strict judges' verdicts have correlation `ρ` given an idea's quality, split verdicts become less common by the factor `1 - ρ`. When `ρ` is the same for good and bad ideas, the better rule stays the same but matters less. When it differs, the better rule can change. For LLM judges that share a blind spot, measure disagreement on known good and known bad cases before relying on either rule. [experiment]

## Limitations (our opinion)

- **The noisy-signal result did not survive our check.** The paper says that if the initial mix is slightly unfavorable and the signal is bad enough, the polyarchy does better. It argues this by continuity from a useless signal, where nothing is accepted. We computed the best cutoffs for two project types with equal gains and losses, for good-to-bad ratios from 0.2 to 0.98 and several noise levels. With uniform noise the claim held. With normal, logistic and Laplace noise the hierarchy did better, or both were best off accepting essentially nothing. The point where nothing is accepted lies on the border between the two regions, so continuity alone does not seem to decide the matter. This is a numerical check, not a proof, and we have not seen the working paper's proofs.
- **Independence carries the main result.** The formulas assume that the judges' decisions are independent given quality. Reviewers with the same training, information or model may fail together. The error-correction note linked above explains why that is common for LLM checks.
- **Only yes or no is passed on.** The authors say that this assumption is critical. Judges who share reasons or scores could do better than either rule, and a split verdict could prompt discussion or a cheap test instead of a final decision.
- **Judging is free in the comparison, and capacity is unlimited.** Every project judged worthwhile can be undertaken, and one project's profit does not depend on another's. Research groups have limited effort, so an accepted idea displaces others. The paper mentions evaluation costs but does not include them in the comparison of yields.
- **It covers two judges with equal ability.** Larger groups and majority voting are left to other papers, so this one does not answer the question for "several" judges in general.
- **Nothing is learned from outcomes.** Error rates, project values and the mix are given, not estimated from results. Rejected projects are not later tried, so the model cannot say how to find the inputs it needs.
- **No organization was observed.** The link to markets and bureaucracies is an interpretation. The model does not show that real ones behave like independent screens in parallel or in series.
- **The captured text has unreliable symbols.** We read the formulas used here from the page scan, not from the OCR text.

## Recommended Next Action

Write a note in `kb/theory/` arguing that the rule for combining two judges should be chosen by what split verdicts are worth. It should give the `k / V` test for research ideas, state the independence condition and the need to reset strictness, and cite this ingest for the fixed-error comparison while leaving the noisy-signal claim out.
