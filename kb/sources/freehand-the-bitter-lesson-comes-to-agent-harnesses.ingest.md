---
description: "Paired benchmarks show when model-controlled harness decisions improve scores and isolate a cost benefit from editable working context."
source: https://arxiv.org/abs/2612.02442
captured: "2026-12-02"
capture: pdftotext
capture_scope: full-source
doi: "10.48550/arXiv.2612.02442"
genre: scientific-paper
snapshot_sha256: b8fe36ec6bc0e4deaa133763a04f48eaacebf8148d89cefdf87d38b3a2fec906
ingested: "2026-12-02"
type: types/ingest-report.md
learning_claims: true
domains: [agent harnesses, model capability, context compaction, agent benchmarks]
---

# Ingest: Freehand: The Bitter Lesson Comes to Agent Harnesses

## Classification

Zezi Zeng and colleagues at Microsoft Research and three universities built Freehand and evaluated it against pinned harness versions on repeated trials with official benchmark graders. Their [December 2026 preprint](https://arxiv.org/abs/2612.02442) reports the design, controlled comparisons and task-level uncertainty.

## Summary

Freehand gives the model a shell with a deadline it can set per command, an editable copy of the active conversation and a per-turn measure of resource use. It leaves the order of work and choice of tools to the model. Across 11 frontier-model settings it scored 5.1 percentage points above first-party harnesses on average at 49% lower mean cost. Two models ran on all five benchmarks and a third on Terminal-Bench 4 alone. These comparisons vary the whole harness. On the same 63 Terminal-Bench 4 tasks, lower-tier models in two families scored better with their first-party harnesses. A separate timing check on 44 tasks completed by all five harnesses found competitors took 17–62% longer on average.

## Contribution assessment (our opinion)

The most informative result is the change in which harness wins when the task set stays fixed and the model tier changes. It offers an explanation for why engineers evaluating similar scaffolding with different models could reach opposite conclusions. The within-harness experiments also narrow the explanation for the frontier results. The combined effect of prompts and tools is clearer than the benefit of removing any particular rule.

## Quotes

> Table 13 Direct crutch-to-cage capability × harness interaction tests (difference-in-differences) on Terminal- Bench 4 (63 paired tasks, 5 rounds per arm).
> --- `kb/sources/.snapshots/freehand-the-bitter-lesson-comes-to-agent-harnesses.md` @ `sha256:b8fe36ec6bc0e4deaa133763a04f48eaacebf8148d89cefdf87d38b3a2fec906` — Appendix G, Table 13

>  Model family (first-party harness)                   Lower ∆ Frontier ∆ Reversal (DiD)     95% CI      pperm    pHolm,2     pt   pWilc Claude family (Sonnet 5.5 → Opus 5.5; Claude Code)    −6.7      +7.0        +13.7        [+4.1, +23.5] <0.001 0.001 <0.001 0.001 GPT-6 family (GPT-6 Sol → GPT-6-astra; Codex)         −5.7      +2.5        +8.3         [−1.6, +18.1] 0.052 0.052 0.044 0.055 Pooled across both families (63 tasks × 5 rounds)     −6.2      +4.8        +11.0        [+3.7, +18.6] <0.001     —       <0.001 0.002
> --- `kb/sources/.snapshots/freehand-the-bitter-lesson-comes-to-agent-harnesses.md` @ `sha256:b8fe36ec6bc0e4deaa133763a04f48eaacebf8148d89cefdf87d38b3a2fec906` — Appendix G, Table 13

## Connections Found

Freehand supplies a controlled comparison for the fixed-task claim in [Scaling absorbs scaffolding at fixed task difficulty](../theory/scaling-absorbs-scaffolding-at-fixed-difficulty-not-at-the-frontier.md). Across the two model families on Terminal-Bench 4, switching from the lower to the frontier tier shifted the mean score difference between Freehand and the first-party harness by 11 points in Freehand's favor. This adds a matched task set to the [Fable project account](./claude-workstream-kit-fable-agent-scaffolding.ingest.md), where the operator chose which checklists to retire as the project changed.

## Learning Claims (our opinion)

The model adapts its actions within a run. In one reported research task, a failed document request prompted it to reconstruct the required series from other public records. Freehand's editable transcript supplies identifiable messages, and the next inference consumes the revised history. These meet the content and consumption prerequisites for a [theory builder](../theory/definitions/theory-builder.md) when a message states a conjecture that guides action. The trace shows feedback changing a later decision. It supplies weaker evidence for criticism of a stated conjecture or for carrying such criticism into another round. The experiments measure what existing models can do with different interfaces. They leave open whether the experience improves the model's capacity on later tasks.

## Extractable Value

1. **Test a harness change at two model tiers on the same tasks.** The pooled 11-point shift had a 95% interval of 3.7 to 18.6 points. The Claude family showed a clear reversal. The GPT family estimate pointed the same way, with an interval spanning zero. This supplies a bounded test of a claim previously illustrated by project accounts. [quick-win]
2. **Measure the cost of deciding when to compact.** On Agents’ Last Exam with GPT-6-astra, replacing direct context editing with automatic compaction at 90% of the window raised cost per task from $1.92 to $2.28. Scores met the authors’ equivalence criterion of ±3 points. This gives the [proposal for model-guided unloading and recall](../theory/attention-can-be-reused-as-a-kind-of-soft-reference-count.md) a measured baseline for unloading. The benefit of specifying when information should return remains open. [experiment]

## Limitations (our opinion)

The model-tier comparison covers one benchmark. It holds task difficulty fixed and leaves the [deployment-frontier prediction](../theory/scaling-absorbs-scaffolding-at-fixed-difficulty-not-at-the-frontier.md) untested. In the Freehand loop, restoring the Codex prompt and tool suite together reduced GPT-6-astra's score by 3.8 points and raised cost by 68% on Agents’ Last Exam. Either change or their interaction could contribute. All arms retained a task environment and an external grader. The results say little about the value of persistent project records, human oversight or coordination across sessions.

## Recommended Next Action

Add the Terminal-Bench 4 model-tier comparison and its family-specific uncertainty to the evidence section of [Scaling absorbs scaffolding at fixed task difficulty](../theory/scaling-absorbs-scaffolding-at-fixed-difficulty-not-at-the-frontier.md).
