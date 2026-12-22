---
description: "Freehand’s paired benchmark runs show when model tier changes the preferred harness and distinguish the cost of managing active context from its effect on task scores."
source: https://arxiv.org/abs/2612.02442
captured: "2026-12-02"
capture: pdftotext
capture_scope: full-source
doi: "10.48550/arXiv.2612.02442"
genre: scientific-paper
snapshot_sha256: b8fe36ec6bc0e4deaa133763a04f48eaacebf8148d89cefdf87d38b3a2fec906
ingested: "2026-12-05"
type: types/ingest-report.md
tags: [context-engineering, evaluation, architecture]
domains: [agent harnesses, model capability, context compaction, terminal benchmarks]
learning_claims: true
---

# Ingest: Freehand — The Bitter Lesson Comes to Agent Harnesses

## Classification

Scientific paper. Zezi Zeng and colleagues introduce Freehand and evaluate their own design against first-party and third-party harnesses. The preprint reports paired benchmark results, controlled changes to Freehand, and selected execution traces.

## Summary

Freehand gives the acting model a shell with a per-command timeout, an editable conversation transcript, and a per-turn account of resource use. It leaves the model to choose how to do the task and which history to keep. Across 11 frontier model–benchmark settings, the authors report a mean advantage of 5.1 percentage points over the corresponding first-party harness at 49% lower mean cost. On the same 63 Terminal-Bench 4 tasks, the first-party harnesses scored higher with lower-tier Claude and GPT models. These comparisons change the whole harness. A narrower test on Agents’ Last Exam attributes part of the cost difference to how the harness manages the current conversation.

## Contribution assessment (our opinion)

The most informative test asks whether the choice of harness changes when only the model tier changes within a family on the same tasks. The pooled shift toward Freehand was 11.0 percentage points (95% interval 3.7 to 18.6). The shift was clear for Claude and uncertain for GPT alone. This makes model tier a consequential variable in evaluating a harness. It gives little basis for predicting which individual rule will become expendable next.

## Quotes

> Table 13 Direct crutch-to-cage capability × harness interaction tests (difference-in-differences) on Terminal- Bench 4 (63 paired tasks, 5 rounds per arm).
> --- `kb/sources/.snapshots/freehand-the-bitter-lesson-comes-to-agent-harnesses.md` @ `sha256:b8fe36ec6bc0e4deaa133763a04f48eaacebf8148d89cefdf87d38b3a2fec906` — Appendix G, Table 13

>  Model family (first-party harness)                   Lower ∆ Frontier ∆ Reversal (DiD)     95% CI      pperm    pHolm,2     pt   pWilc Claude family (Sonnet 5.5 → Opus 5.5; Claude Code)    −6.7      +7.0        +13.7        [+4.1, +23.5] <0.001 0.001 <0.001 0.001 GPT-6 family (GPT-6 Sol → GPT-6-astra; Codex)         −5.7      +2.5        +8.3         [−1.6, +18.1] 0.052 0.052 0.044 0.055 Pooled across both families (63 tasks × 5 rounds)     −6.2      +4.8        +11.0        [+3.7, +18.6] <0.001     —       <0.001 0.002
> --- `kb/sources/.snapshots/freehand-the-bitter-lesson-comes-to-agent-harnesses.md` @ `sha256:b8fe36ec6bc0e4deaa133763a04f48eaacebf8148d89cefdf87d38b3a2fec906` — Appendix G, Table 13

> We introduce Freehand, a general-purpose harness built on one rule: give the model a shell, its own memory, and a meter—and let it decide everything else.
> --- `kb/sources/.snapshots/freehand-the-bitter-lesson-comes-to-agent-harnesses.md` @ `sha256:b8fe36ec6bc0e4deaa133763a04f48eaacebf8148d89cefdf87d38b3a2fec906` — Abstract

> Rather than specifying workflows, coding conventions, or tool-use preferences, it leaves task organization to the model and injects no runtime reminders. Single bash primitive (A2). Freehand exposes a single function tool—bash(command, timeout_s?)—with no task-specific wrappers or auxiliary tools
> --- `kb/sources/.snapshots/freehand-the-bitter-lesson-comes-to-agent-harnesses.md` @ `sha256:b8fe36ec6bc0e4deaa133763a04f48eaacebf8148d89cefdf87d38b3a2fec906` — Section 3, Freehand prompt and tool interface

> Fewer tools alone do not explain the gain: a harness that also offers only bash but still fixes the workflow, the timeouts, and the history (mini-swe-agent [9]) trails Freehand at higher cost.
> --- `kb/sources/.snapshots/freehand-the-bitter-lesson-comes-to-agent-harnesses.md` @ `sha256:b8fe36ec6bc0e4deaa133763a04f48eaacebf8148d89cefdf87d38b3a2fec906` — Section 1

> we compare Freehand against each model’s first-party harness (Codex; Claude Code; Gemini CLI)
> --- `kb/sources/.snapshots/freehand-the-bitter-lesson-comes-to-agent-harnesses.md` @ `sha256:b8fe36ec6bc0e4deaa133763a04f48eaacebf8148d89cefdf87d38b3a2fec906` — Section 4.1

> All harnesses are pinned to their latest default versions at evaluation time
> --- `kb/sources/.snapshots/freehand-the-bitter-lesson-comes-to-agent-harnesses.md` @ `sha256:b8fe36ec6bc0e4deaa133763a04f48eaacebf8148d89cefdf87d38b3a2fec906` — Section 4.1

> Codex leads Freehand by 5.7 pp on GPT-6 Sol (34.9% vs. 29.2%), Claude Code leads by 6.7 pp on Claude Sonnet 5.5 (41.6% vs. 34.9%), and DeepSeek Harness leads by 5.1 pp on DeepSeek V4.1 Flash (28.9% vs. 23.8%). On frontier models, the outcome flips completely: within the same GPT-6 and Claude families, Freehand leads by 2.5 pp on GPT-6-astra (57.1% vs. 54.6%) and 7.0 pp on Claude Opus 5.5 (61.9% vs. 54.9%)
> --- `kb/sources/.snapshots/freehand-the-bitter-lesson-comes-to-agent-harnesses.md` @ `sha256:b8fe36ec6bc0e4deaa133763a04f48eaacebf8148d89cefdf87d38b3a2fec906` — Section 4, Terminal-Bench 4 comparison across model tiers

## Connections Found

Freehand supplies the fixed-workload evidence in [Scaling absorbs scaffolding at fixed task difficulty](../theory/scaling-absorbs-scaffolding-at-fixed-difficulty-not-at-the-frontier.md). The study holds the 63 tasks constant as model tier changes. The note’s separate claim about the value of external structure when operators assign harder work still needs a deployment comparison. The [Claude Workstream Kit report](./claude-workstream-kit-fable-agent-scaffolding.ingest.md) illustrates the distinction in practice. Its author retired compliance checks after a model upgrade and retained project state for later sessions. Freehand’s context comparison concerns history available during one task.

## Learning Claims (our opinion)

Freehand adapts within a run. A model can keep a checkpoint, delete bulky outputs, and consult the revised history on its next turn. In the reported microarchitecture task, it saved progress to disk across six reductions in active context. In [theory-builder](../theory/definitions/theory-builder.md) terms, the checkpoints localize content, and the next model call consumes the edited transcript. The trace shows repeated use of the resulting state. Reducing context size gives little evidence that the agent criticized a particular claim or that a retained correction guided the next attempt. The study measures resource use and task performance within episodes. It leaves open whether an edit improves the agent’s capacity on a subsequent problem.

## Extractable Value

1. **Repeat the same harness comparison after a model upgrade.** The paired terminal tasks separate a change in relative harness performance from a change in workload. A whole-harness reversal identifies where to test individual rules. [experiment]
2. **Measure compaction cost separately from task quality.** With GPT-6-astra on Agents’ Last Exam, replacing editable history and its status meter with automatic summarization at 90% of the context window increased mean cost by 19%. Scores were equivalent within the authors’ three-point margin. On Terminal-Bench 4, the smaller cost difference and wider score interval leave both conclusions uncertain. [experiment]
3. **Inspect repeated work after a timeout.** In one terminal task, a fixed command cutoff led the agent to poll for completion repeatedly. That trace gives [Operational signals that a component is a relaxing candidate](../theory/operational-signals-that-a-component-is-a-relaxing-candidate.md) a concrete symptom to check before trying a different timeout policy. [quick-win]

## Limitations (our opinion)

Changing the prompt and specialized tools together leaves their individual effects unresolved. The context ablation also removes resource feedback and introduces an image helper, so the cost result applies to that package. Only Terminal-Bench 4 supplies the paired lower-tier comparison. The controlled speed rerun covers 44 tasks that completed normally across harnesses and excludes long-tail tasks. The experiments leave cross-session continuity, authorization requirements, and performance at increasing task difficulty open.

## Recommended Next Action

Add the repeated-polling trace to [Operational signals that a component is a relaxing candidate](../theory/operational-signals-that-a-component-is-a-relaxing-candidate.md) as an example of how to identify the cost of a correctly enforced command cutoff.
