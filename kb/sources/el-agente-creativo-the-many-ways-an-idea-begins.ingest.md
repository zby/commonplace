---
description: "Adaptive commissions beat a fixed plan on model preference for individual research ideas. The controls separate candidate production from selection and show why the unit of judgment matters for search controllers."
source: https://arxiv.org/abs/2612.21016
captured: "2026-12-24"
capture: pdftotext
capture_scope: full-source
genre: scientific-paper
snapshot_sha256: 56fb4a912602ef4f54a548a47b44f1e60ddd95de5cc862d87117ceb3599cde80
ingested: "2026-12-24"
type: types/ingest-report.md
learning_claims: true
domains: [scientific ideation, population feedback, independent writing, portfolio selection]
tags: [architecture, context-engineering, evaluation, discovery, learning-theory, improvement-loop, self-improving-systems]
---

# Ingest: El Agente Creativo: The Many Ways an Idea Begins

## Classification

Zijian Zhang and colleagues at the University of Toronto, NVIDIA and partner institutions report controlled comparisons of their own ideation system in an [arXiv preprint](https://arxiv.org/abs/2612.21016). They provide prompts, campaign traces and sensitivity checks alongside the main results.

## Summary

Should a coding agent write every research idea or decide what to investigate next? Across three model families and 18 research contexts, model judges preferred individual finalists from 30 separate writing calls over those from one continuing coding-agent session. The advantage survived matching the selector and paper order, but the calls used more tokens by the authors’ cost measure and the study did not isolate context reset as the cause. In a separate comparison, both systems commissioned 30 fresh Writers and used the same external selector. Allowing the controller to revise directions and literature searches as ideas arrived yielded a mean preference rate 16 percentage points above 50% against planning everything up front. The judges assessed proposals, not completed research.

## Contribution assessment (our opinion)

The strongest contribution is a way to locate where a research workflow loses promising ideas. Earlier systems already used feedback across proposals. Here, reselecting from frozen pools weakens the explanation that the coding agent simply picks badly, while precommitting the search plan tests whether seeing early proposals helps direct later work. That distinction looks useful for designing ideation experiments. Its importance for science depends on whether the preferred ideas survive scrutiny beyond the shared rubric.

## Quotes

> In El Agente Creativo, a coding agent runs ideation as a campaign: it commissions each idea from a separate Writer call that starts with fresh context, and it adapts directions and literature searches to population-level feedback. The controller cannot author or edit ideas, rank the final portfolio, or invoke selection; an external selector chooses the finalists. To assess idea quality, we ask language-model judges to choose between two finalists, one from each method.
> --- `kb/sources/.snapshots/el-agente-creativo-the-many-ways-an-idea-begins.md:56-59` @ `sha256:56fb4a912602ef4f54a548a47b44f1e60ddd95de5cc862d87117ceb3599cde80`

## Connections Found

This is a bounded test of [judging a search controller by what it brings to stronger evaluation](../theory/a-search-controller-is-tested-by-what-it-brings-to-stronger-evaluation.md). Both plans paid for three scheduled reviews of recent ideas. Only the adaptive controller could act on them or on the candidates themselves. With the same six-search cap, output count and selector, its finalists won more often under blinded pairwise judging across nine contexts per family. The downstream check was independent of commissioning but used the same criteria. It tells us which ideas reached the shortlist, not whether pursuing them changed a scientific decision.

## Learning Claims (our opinion)

The campaign server keeps the pool outside the controller’s editable workspace. The controller sees earlier ideas and Mentor reports but cannot write, edit or select finalists. Each Writer receives a direction, abstracts, the goal and criteria, and optionally earlier ideas chosen as references. It inherits no conversation. Thus the controller can carry criticism forward without requiring every Writer to absorb the whole history.

Appendix E traces one campaign through the [theory builder](../theory/definitions/theory-builder.md) conditions. **Localized content** is explicit: each record states a claim and a distinguishing prediction. **Consumption** is visible when the Mentor groups different proposals by their shared concern that a proof can verify the wrong specification. **Content-directed criticism** goes beyond spotting repetition: the Mentor asks what would distinguish meanings that formal success leaves indistinguishable. This challenges the adequacy of the proposed evidence without refuting the underlying conjectures. **Iteration** is visible in the next commission: the controller asks how a verifier could expose its own blind spots. Writer 9 proposes measuring which meaning-changing edits still let a proof work. That proposal becomes a finalist; nobody tests its prediction.

This supports within-campaign learning: the diagnosis shaped a later search decision. The audit log does not show reuse across campaigns. Separately, with literature search enabled, full campaigns beat those without Mentor reports by 8.5 percentage points above even preference on average (descriptive 95% interval 0.7–15.7). That supports improved finalist preference within the [fixed division of work](../theory/learning-inside-a-fixed-decomposition-inherits-its-mistakes.md), not the necessity of that division or a lasting improvement in the agent’s ability to conduct research.

## Extractable Value

1. **Separate feedback delivery from permission to act.** A fixed plan can receive the same scheduled reviews as an adaptive plan. Comparing their shortlists tests the value of redirecting later work; removing the reviewer instead tests its added contribution when redirection is already possible. [experiment]
2. **Cross the pools and selectors before blaming selection.** With paper order and selector matched, independent writing retained a 36-point advantage above even preference. Choosing from the same independent pool, the coding agent itself led the external selector by 5.2 points. This paired diagnostic can distinguish weak drafts from poor choices among them. [quick-win]
3. **Judge the deliverable as a whole when the set matters.** In six exploratory contexts without selection, three ideas written together lost to three fresh Writer calls individually but won as complete sets. A KB comparison of alternative investigation plans could miss that reversal by judging each proposed test separately. [experiment]

## Limitations (our opinion)

The authorship comparison still changes the outer task, execution environment and information sharing. In the matched-order control, independent writing cost 1.04–3.05 times as much in weighted tokens. A separate six-context test varying only conversation history split by domain and showed little aggregate difference. Crediting isolation alone would exceed [the contrast actually tested](../theory/an-experiment-identifies-only-the-contrast-it-actually-runs.md).

The judges saw neither the literature packets nor execution results. Novelty and potential importance together carried 60% of the weight, basic plausibility just 5%. Switching judge families preserved the aggregate authorship result, but agreement does not establish expert validity. On 15 separate topics, IDEAgent’s evaluator rated even expanded Creativo proposals higher for significance but lower for soundness and mechanism clarity than IDEAgent proposals. The paper therefore gives little reason to use finalist preference as a gate for accepting KB claims.

## Recommended Next Action

Add the adaptive versus precommitted campaign to [A search controller is tested by what it brings to stronger evaluation](../theory/a-search-controller-is-tested-by-what-it-brings-to-stronger-evaluation.md) as a worked example of comparing shortlists before downstream research outcomes are known.
