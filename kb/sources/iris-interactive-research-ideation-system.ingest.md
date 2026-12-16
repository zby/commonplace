---
description: "ACL demo of researcher-steered idea search with segment-level critique and literature synthesis; compares two model-judge signals against human rankings."
source: https://aclanthology.org/2025.acl-demo.57.pdf
captured: "2026-12-15"
capture: pdftotext
capture_scope: full-source
genre: scientific-paper
snapshot_sha256: 2ef7bc728c71cd7a3e754e9bc423dcd3527a16bb4082d83f1f27cfcab44dab0d
ingested: "2026-12-15"
type: types/ingest-report.md
domains: [scientific ideation, Monte Carlo tree search, segment-level critique, pairwise Elo]
tags: [architecture, evaluation, improvement-loop, self-improving-systems, learning-theory]
learning_claims: true
---

# Ingest: IRIS: Interactive Research Ideation System for Accelerating Scientific Discovery

## Classification

This [ACL 2025 system demonstration paper](https://aclanthology.org/2025.acl-demo.57.pdf) describes the design and evaluates it with model judgments and a small researcher study (§4).

Author: Aniketh Garikaparthi, Manasi Patwardhan, and Lovekesh Vig (TCS Research), and Arman Cohan (Yale University). The authors report on a system they built.

## Summary

IRIS turns a research goal into a brief with a title, proposed method, and experiment plan. The ideation agent revises drafts using cited literature syntheses from a retrieval agent, critiques from a review agent, or direct researcher feedback. The review agent scores whole briefs to guide Monte Carlo tree search, which chooses which branches to explore further. Researchers can inspect the tree and choose which critiques of specific passages to use. In ten sessions with eight researchers, six of the eight reported at least marginally better hypotheses after interaction. Within that same workflow, the authors report a gain of 0.5 points on the model judge’s ten-point scale and 12 Elo points by tree depth three. These are changes under the bundled workflow, not evidence that tree search or any other component caused the gains or that the hypotheses would hold up in research.

## Contribution assessment (our opinion)

Steering a plausible idea toward a testable study before committing research time is a worthwhile problem. The paper’s strongest contribution is a concrete interface that lets researchers intervene while alternatives are still open: they can inspect branches, challenge objections, and bring missing literature into the search. The small study gives initial evidence that participants found this useful for understanding and steering a brief. That is meaningful for a system demonstration. The comparisons do not yet show that the integrated design improves on simpler interactive revision or yields more original, feasible, or informative studies.

## Quotes

No source quotes have been retained yet.

## Connections Found

No IRIS casebook note was identified. IRIS illustrates the distinction in [A search controller is tested by what it brings to stronger evaluation](../theory/a-search-controller-is-tested-by-what-it-brings-to-stronger-evaluation.md): model scores route further work, while researchers can assess the briefs and their supporting reasons. The bundled interaction study does not compare what different controllers bring to the same downstream check. For [Can pairwise comparison harden soft oracles?](../theory/questions/can-pairwise-comparison-harden-soft-oracles.md), IRIS provides a bounded ranking comparison: on the same baseline briefs, pairwise model preferences aggregated as Elo agreed more closely with human rankings than absolute model scores did (reported Pearson r = 0.60 versus 0.45). This compares two judging schemes, including their aggregation, not their stability, cost, or usefulness as rewards inside otherwise matched search loops.

## Learning Claims (our opinion)

Within a run, the tree updates branch rewards and visit counts, and the agents keep track of earlier briefs, queries, and feedback. The ideation agent can generate a brief or revise one with literature, model critique, or researcher feedback. Those actions can change the proposed method and experiment plan, but the paper does not describe the search revising the brief format, action menu, or review taxonomy. Filtering feedback changes which criteria enter a local reward calculation, not the taxonomy itself. The reported gains leave those fixed choices untested, as distinguished in [Learning inside a fixed decomposition inherits its mistakes](../theory/learning-inside-a-fixed-decomposition-inherits-its-mistakes.md).

With the steering researcher inside the boundary, IRIS approximates a [theory builder](../theory/definitions/theory-builder.md) for a single ideation run. **Localized content:** the brief states conjectures and methods in inspectable prose. Segment-level comments can point to particular commitments, but the paper does not show that repairs preserve unaffected commitments, a prospective benefit of an [addressable theory](../theory/definitions/addressable-theory.md). **Consumption:** the described workflow uses what the current brief says to generate objections and revisions; the study does not trace which content changed a research decision. **Criticism:** a researcher can reject a model’s stated objection, and objections can target a method or proposed test rather than merely lower a score. This supports attempted criticism of content, not successful refutation of scientific claims. **Iteration:** the design feeds selected critiques into new drafts and keeps prior feedback available within the trajectory; it does not establish reuse across runs or problems. The reported changes in brief quality and comprehension do not by themselves establish improved capacity for future work by the researcher or the system.

## Extractable Value

1. **A ranking comparison for the pairwise test plan.** On the same baseline briefs, model preferences aggregated as Elo tracked human rankings more closely than absolute model scores. Record this as a reason to test ranking agreement separately from stability and later revision quality, not as evidence that replacing the search reward would improve the loop. [quick-win]
2. **A handoff from model screening to content-directed review.** IRIS lets a person reject a specific objection before the ideation agent uses it in revision. For Commonplace draft review, this suggests comparing passage-linked, operator-filtered critiques with whole-draft critique under the same revision budget and independent final review. The paper’s bundled study does not establish the gain from that handoff. [experiment]

## Limitations (our opinion)

The main outcome comparison follows briefs through successive depths of the same Gemini-powered workflow, with the brief format, action menu, review taxonomy, literature interface, and researcher controls in place. There is no matched linear revision baseline with the same model, literature, interaction time, and compute. More chances to revise could explain the score gains without any benefit from branching. Nor is there a controlled comparison of segment-level with whole-brief feedback, so the authors’ claim that researcher filtering mitigates reward hacking remains untested. The baseline ranking comparison measures agreement on generated briefs, not whether model judges can detect superficial changes that raise their scores.

The study is small, includes two repeat participants, and measures immediate judgments rather than whether the proposed experiments produce informative results. Participants reported uneven literature coverage in chemistry and physics. The paper attributes this to corpus coverage, but the study does not distinguish missing papers from failures of query generation or retrieval. That matters when a plausible brief depends on finding prior work that challenges it.

## Recommended Next Action

Add IRIS to [Can pairwise comparison harden soft oracles?](../theory/questions/can-pairwise-comparison-harden-soft-oracles.md#test-2-ranking-quality-over-candidate-sets) as a bounded comparison of ranking agreement, not a test of loop improvement.
