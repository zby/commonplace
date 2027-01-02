---
description: "Petrovska, Erjiage, and Kugele's systematic review quantifies the definition gap in self-adaptive-systems research and identifies uncertainty and goal semantics as missing formal dimensions."
source: https://arxiv.org/pdf/2505.17798
captured: "2026-07-21"
capture: pdf-read
genre: scientific-paper
snapshot_sha256: f84ebc1176e9cfeb0f354e1772950965daf1379916c53afd5a5cd2ae3592245a
ingested: "2026-07-21"
type: types/ingest-report.md
tags: [learning-theory, self-improving-systems]
domains: [self-adaptation, definitions, systematic-review, uncertainty]
---

# Ingest: Defining Self-adaptive Systems: A Systematic Literature Review

## Classification

A systematic literature review with explicit search, selection, voting, threats-to-validity, and reproducibility procedures.
Author: Ana Petrovska, Guan Erjiage, and Stefan Kugele provide a recent multi-author review; its claims are bounded by the selected corpus and review protocol.

## Summary

The review searches 1,493 papers, selects 314 relevant papers, and finds only nine primary studies whose objective is to define self-adaptive systems formally. Only one formally defines adaptation itself; two specify adaptive behaviour implicitly; two specify MAPE behaviour while assuming adaptation follows. Context and system state are common formal dimensions, but none of the nine studies includes uncertainty, even though uncertainty motivates the field. Four studies include adaptation goals and only one distinguishes domain goals from adaptation goals. The authors conclude that MAPE-K is an engineering reference model lacking sufficient semantics for membership, and propose that future definitions distinguish adaptation from ordinary function, model uncertainty, and remain independent of collaboration/decentralisation.

## Quotes

> Although MAPE-K gives some intuition behind the engineering of self-adaptive (and self-*) systems by the separation of concerns between the managing and the managed system, a more specific semantics of these two components is still missing. For instance, one can assume that every system that does some monitoring, planning, anal- ysis, and execution and has some loose interpretation of the knowledge (e. g. every cyber-physical system), is self-adaptive by default.
> --- `kb/sources/.snapshots/defining-self-adaptive-systems-systematic-literature-review.md` @ `sha256:f84ebc1176e9cfeb0f354e1772950965daf1379916c53afd5a5cd2ae3592245a` — Section IV-A, Discussion on the results and future works

> Our results showed that 1) the majority of the papers we analysed do not even provide an informal definition or description of what they consider a self-adaptive system to be, and 2) only nine papers aimed to define or specify self-adaptive systems in their contributions formally. The results of our study clearly revealed that the problem of defining self-adaptive systems remains under- researched, which, to some extent, explains why the research field lacks more unified definitions—or generally a better understanding of the terminology.
> --- `kb/sources/.snapshots/defining-self-adaptive-systems-systematic-literature-review.md` @ `sha256:f84ebc1176e9cfeb0f354e1772950965daf1379916c53afd5a5cd2ae3592245a` — Section VI, Conclusion

## Connections Found

This source is direct evidence for [generate-and-test learning requires search, evaluation, and operative retention](../theory/generate-and-test-learning-requires-search-evaluation-and-retention.md), which already uses this review to caution that loop architecture does not settle category membership. It also reinforces [the curated self-improving-systems head](../tags/self-improving-systems-README.md): the review's missing dimensions (uncertainty, domain versus adaptation goals, context, system state) are precisely reasons to report a multidimensional pathway profile. The review is a limitation/negative-result anchor rather than a replacement definition.

## Extractable Value

1. **Quantified definition gap (9/1,493 primary definition studies)** -- turns the intuition that the field lacks a settled definition into a citable systematic-review result. [quick-win]
2. **MAPE-K is not a semantic membership test** -- supports keeping generate-and-test learning architecture separate from self-improving-system category membership. [quick-win]
3. **Uncertainty is absent from all nine formal studies** -- a sharp warning for any Commonplace profile that claims adaptation without stating its uncertainty model or boundary. [quick-win]
4. **Domain goals versus adaptation goals** -- provides vocabulary for distinguishing what the managed artifact is for from what the updater is trying to optimise. [declined as a second objective level -- see Recommended Next Action]
5. **Context and system state are indispensable dimensions** -- suggests that future self-ontology work must represent both the environment and the object being adapted. [deep-dive]
6. **Reproducible review protocol and threats** -- offers a method for auditing future definitional claims: complete-pool analysis, iterative query refinement, multi-reviewer voting, and explicit validity limits. [just-a-reference]

## Limitations (our opinion)

The review's conclusions depend on metadata queries, inclusion criteria, and the authors' interpretation of informal definitions; relevant work omitted the “self-adapt*” term may be missed. Nine primary studies are too few to establish that no useful definition exists outside the search boundary. The paper elicits requirements but does not validate a unified definition, so its result is a gap map and design constraint rather than a settled ontology. The corpus is software/systems engineering and may not transfer directly to organizational or biological notions of adaptation.

The source snapshot was refreshed from the user's full converted Markdown capture; the classification, connections, and recommended action remain supported. No inbound KB links to this ingest report required updating.

## Recommended Next Action

Update [the curated self-improving-systems head](../tags/self-improving-systems-README.md) with the review's explicit **uncertainty** dimension, keeping it as a profile field and not as a new single membership criterion. Still open.

**The domain-goal half was taken up and declined.** Adopting domain goals versus adaptation goals as a second objective level was considered while drafting the cluster's objective vocabulary and rejected: adaptation goals are instrumental to the improvement objective rather than a second objective alongside it, so a parallel level would misdescribe the relation. The distinction the split was reaching for is kept in a different shape — a property pursued because it is held to serve the objective is a proximate target, and [what makes it a target rather than a goal is that it is checked for achievement and not for warrant](../theory/a-proximate-target-is-checked-for-achievement-not-for-warrant.md). Read Petrovska's adaptation goals as that level, one rung below the declared objective rather than beside it.
