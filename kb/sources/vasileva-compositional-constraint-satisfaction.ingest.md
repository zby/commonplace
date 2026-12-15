---
description: "Vasileva finds that single-response success falls faster than per-rule compliance as instructions accumulate. The benchmark separates retry recovery from specification and scoring defects in LLM debugging."
source: https://arxiv.org/abs/2608.12426
captured: "2026-12-13"
capture: pdftotext
capture_scope: full-source
genre: scientific-paper
snapshot_sha256: f29c1c56787c8fa7ceb78bc5a2209a0747c8148ef58b136b6fa3d0c3fd50ae55
ingested: "2026-12-13"
type: types/ingest-report.md
domains: [constraint-saturation-evaluation, compositional-instruction-following, joint-compliance, best-of-five]
---

# Ingest: How many instructions can a language model satisfy in one response?

## Classification

Mariya I. Vasileva reports a benchmark, statistical analyses and inference-time interventions in an [arXiv preprint](https://arxiv.org/abs/2608.12426). The sole author identifies Meta Superintelligence Labs as the workplace where she conducted the research.

## Summary

Constraint Saturation Evaluation asks 15 models to meet 1–12 requirements in one answer. It samples combinations from 36 types, screens for incompatibilities, shuffles instruction order and scores each requirement with a deterministic check. At eight requirements, Figure 1 reports that 40.7% of checks passed but only 5.7% of answers passed all eight. Structural requirements lost more of their baseline performance than lexical ones. Vasileva attributes the steep decline in complete answers mainly to accumulating failures rather than particular rules interfering with one another. In three-model tests per intervention, asking for a plan first had no consistent advantage over a control with the same token budget. Self-correction and counting any success in five attempts each delayed the first drop below 50% complete answers by one or two requirements. All these tests still required one final answer to meet every rule.

## Contribution assessment (our opinion)

For applications that must reject an answer after one missed requirement, knowing how often whole answers pass matters more than a ranking by average compliance. Relative to the fixed combinations in COLLIE and the shorter range in FollowBench as described here, the useful advance appears to be tracing both rates across a wider range with reproducible scoring rules. The evidence looks stronger for the divergence itself than for the proposed explanation: weak pairwise associations do not establish joint independence, and the paper's own independence baseline needs clarification.

## Quotes

No source quotes have been retained yet.

## Connections Found

The [soft degradation note](../theory/soft-degradation-often-binds-before-the-hard-cap-when-evidence-fits.md#complexity) distinguishes the difficulty of composing requirements from the volume of text. Vasileva’s benchmark illustrates why that distinction matters: an answer can satisfy many individual rules yet fail the combined task. The result does not isolate complexity from prompt length or establish a common cause with other forms of soft degradation.

The paper supplies contrasting cases for [LLM debugging separates specification gaps, instruction violations, and run-to-run variation](../theory/llm-debugging-starts-with-retry-versus-rewrite-triage.md). In Appendix S, copying sentences in reverse order meets a requirement for symmetric word counts because the prompt never demands distinct sentences. Another answer misses two required count matches. The first case calls for clarifying intent if repetition is unacceptable; the second already violates the rule. The separate five-attempt test measures how often another answer passes the checks, not which defect caused a rejected answer.

## Extractable Value

1. **Track recovery at the acceptance boundary.** In the five-attempt test, nearly every generated text was distinct, yet the peak gain in complete passes was only 22–24 percentage points across the three models. For a KB task with mandatory checks, record which checks failed on each attempt and whether any one artifact passed them all. Counting distinct drafts or pooling passes across drafts answers a different question. [experiment]
2. **Check the shared input to failing rules.** In Appendix M, an acrostic and an exact sentence count often fail together because both depend on sentence boundaries. Appendix Q also documents false boundaries introduced by parsing structured text as prose. Before treating several failed checks as separate omissions, inspect the text each check actually received. [quick-win]

## Limitations (our opinion)

The reported 0.2 percentage point held-out error concerns the aggregate **per-check** curve, not a prediction of whole-answer success from independent checks. Appendix O reports a 26.4 percentage point excess over its independence prediction even at one requirement. With a marginal rate measured on the same one-requirement cases, that difference must be zero. Without matching the baseline populations, the reported gap cannot identify interaction effects. Likewise, a mix of easy and hard prompts can make five attempts look worse than a forecast based on one pooled success rate even if draws are independent for each prompt.

The checks exclude factual accuracy and coherence. Even the formal scoring rules are hard to reconstruct: Table 7 specifies nonempty code blocks, while the audit reports empty blocks in 82.4% of passes for that rule. Appendix Q also reports unresolved list-parsing errors. These discrepancies limit precise comparisons between rule types. The study does not compare one-shot drafting with distributing requirements across KB workflow stages or enforcing them in code. Its thresholds cannot set a rule count for those workflows.

## Recommended Next Action

Add the paired sentence-count example from Appendix S to the [LLM debugging note](../theory/llm-debugging-starts-with-retry-versus-rewrite-triage.md) as a worked distinction between an unwanted but permitted answer and an explicit violation.
