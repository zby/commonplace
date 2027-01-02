---
description: "Feedback Descent separates the verdict that selects an edit from the explanation that guides the next one, with bounded evidence for diagnostic feedback in revision loops."
source: https://arxiv.org/abs/2511.07919v2
captured: "2026-12-15"
capture: pdftotext
capture_scope: full-source
doi: "10.48550/arXiv.2511.07919"
genre: scientific-paper
snapshot_sha256: 8168fbe0c9bd34e818eb56f90b6e7f9f63e46958c1c1ed3a7425da5798ea8f0d
ingested: "2026-12-15"
type: types/ingest-report.md
domains: [feedback-descent, pairwise-rationales, inference-time-text-optimization, prompt-optimization]
tags: [improvement-loop, self-improving-systems, learning-theory, evaluation, continual-learning]
learning_claims: true
---

# Ingest: Feedback Descent: Open-Ended Text Optimization via Pairwise Comparison

## Classification

This [arXiv preprint](https://arxiv.org/abs/2511.07919v2) specifies an algorithm, derives results for an idealized model, and reports benchmark comparisons and feedback ablations.
Author: Yoonho Lee, Joseph Boen, and Chelsea Finn, all affiliated with Stanford University on the paper.

## Summary

Feedback Descent uses a fixed-weight language model to propose edits to a retained text artifact. An evaluator supplies a preference to decide which artifact to keep and feedback to guide subsequent edits. In the SVG task, five rounds of revision matched or beat direct generation on the tested subject–rubric combinations as judged by a model comparing the rendered images. In prompt optimization, joint edits to prompts inside fixed multi-stage DSPy programs won on two benchmark tasks and lost on two against GEPA on held-out examples for both tested models. In a separate molecular string-search benchmark with a fixed computational scoring pipeline, informative feedback beat binary-only and shuffled feedback. The paper's convergence result assumes a smooth objective and feedback that estimates gradient directions; it does not guarantee convergence for text edits.

## Contribution assessment (our opinion)

When a system can spot a defect more reliably than it can avoid one on the first attempt, a verdict alone leaves useful evidence on the table. The paper makes a credible contribution by turning that conjecture into a reusable search procedure and testing it against specialized optimizers and deliberately degraded feedback. Its advance over earlier textual optimizers appears to be the combination of relative judgments and feedback carried between proposals, not the use of text as feedback itself. The controls support the value of relevant feedback in one setup; they are less decisive about which history policy to use or whether the approach is more economical at equal total cost. That narrows the claim without erasing the cross-domain demonstration.

## Quotes

No source quotes have been retained yet.

## Connections Found

The paper supplies bounded evidence for [Diagnostic richness constrains outer-loop learning quality](../theory/diagnostic-richness-constrains-outer-loop-learning-quality.md). Within the paper's molecular string-search setup and fixed scoring pipeline, the binary-only and shuffled-feedback controls distinguish the usefulness of the feedback supplied to the proposer from the evaluator's ability to pick a winner. They do not compare text and graph representations under the same optimizer. The SVG study complements [Can pairwise comparison harden soft oracles?](../theory/questions/can-pairwise-comparison-harden-soft-oracles.md) with a concrete order-bias safeguard: accept a verdict only if it agrees across display orders, with bounded retries before discarding the comparison. That procedure screens out unstable calls but does not show better agreement with people or better results than scalar judging at equal cost.

## Learning Claims (our opinion)

In the paper's terms, a rationale is a directional cue: it tells the proposer what to try changing, not how far to move along a mathematical gradient. The general algorithm feeds the retained artifact and prior feedback into the next proposal. The prose describes appending feedback regardless of the verdict, Algorithm 1 clears the buffer on acceptance, and the SVG appendix describes accumulating winning rationales. The paper therefore supports reuse of feedback within a run, not one uniform history policy.

The prompt experiment illustrates the structure of [generate-and-test learning](../theory/definitions/generate-and-test-learning.md) when the boundary includes the optimizer and the task program that uses its retained prompts. Candidate prompt changes can be rejected, and selected prompts govern later responses. The improving object is the task program's instructions, not the optimizer or the model weights. Champion retention while refining a single image has the same search structure, but a better image is not evidence that the generator can do better on its next assignment.

The prompt experiment is the closest case for the [theory builder](../theory/definitions/theory-builder.md) comparison:

- **Localized content:** Stage prompts state inspectable instructions. Stage keys identify editable units, but a stage boundary is not itself a claim, and the paper does not establish fine-grained [addressability](../theory/definitions/addressable-theory.md) for individual instructions.
- **Consumption:** The task program executes with the candidate prompts. Differences on the same examples show that prompt sets can affect behavior, but the joint edits do not isolate which instruction did so.
- **Content-directed criticism:** The evaluator supplies descriptions of where the two prompt sets succeed or fail. These are stated grounds for revision, stronger than scores alone. A pattern in the outcomes can motivate criticism of an instruction without identifying that instruction as the cause or testing whether the judge or a fixed program boundary is at fault.
- **Iteration:** Comparative findings inform the next proposed prompt set, and later rounds test the edited prompts. This supports iteration within a run even when the exact lifetime of particular rationales is unclear.

Held-out test results are evidence of improved capacity for later inputs on the same tasks relative to the default prompts. They do not show that the system carries lessons to new tasks or becomes a better optimizer. The model can rewrite prompts jointly, but the program stages, their interfaces, and the scoring rules sit outside the update space. As [Learning inside a fixed decomposition inherits its mistakes](../theory/learning-inside-a-fixed-decomposition-inherits-its-mistakes.md) distinguishes, improvement within those boundaries leaves their adequacy relative to alternatives untested.

## Extractable Value

1. **Test revision guidance separately from acceptance.** In the fixed molecular string-search and scoring setup, relevant feedback beat the binary-only and shuffled-feedback variants. For KB revision, hold the acceptance rule fixed while varying what the next proposer sees. Otherwise, a gain could come from choosing better drafts rather than generating better challengers. [experiment]
2. **Compare revisions on the cases where their outcomes diverge.** In the fixed DSPy programs, the prompt experiment separated examples where only one of the two prompt sets succeeded from cases where both agreed. It then screened model-generated descriptions against the observed outcome groups before passing them to the editor. A KB revision experiment could use paired outcomes to propose a diagnosis and then test that diagnosis on fresh cases; association alone does not locate the faulty instruction. [experiment]

## Limitations (our opinion)

- The feedback controls apply to the molecular benchmark, whose score is a computational surrogate, not experimental evidence of biological activity. The text-versus-graph baselines also change the search algorithm and its available information, so their rankings do not isolate the effect of representation. The appendix's statement that lower combined scores are better conflicts with the formula, prompt template, and tables, which indicate maximization.
- The comparison with TextGrad changes the optimization method as well as access to earlier feedback. It does not show that carrying a history is necessary. A latest-feedback-only arm in an otherwise identical loop would distinguish the value of relevant explanations from the additional value of keeping older ones.
- The prompt comparisons match rollout budgets as reported, not necessarily total model cost after generating and screening diagnoses. The SVG comparison tests a multi-round loop against direct prompting under the study's judge, so it leaves open whether the gain comes from the feedback, extra opportunities to generate candidates, or both.
- The theoretical contrast applies to gradient-aligned feedback under smoothness and other assumptions, against specified grid and random search strategies. It is not a lower bound for all methods that use only scores or preferences.

## Recommended Next Action

Run a matched-budget Commonplace note-revision pilot that holds the acceptance judge fixed and compares winner-only feedback with winner-plus-diagnostic feedback, using blind human ratings of the final drafts.
