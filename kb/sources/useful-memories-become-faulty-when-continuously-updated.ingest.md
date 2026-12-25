---
description: "Repeated LLM rewrites can make correct demonstrations less useful to later solvers. ARC-AGI Stream separates the effects of updating lessons from those of showing solvers the surviving cases."
source: https://arxiv.org/abs/2605.12978
captured: "2026-12-25"
capture: pdftotext
capture_scope: full-source
genre: scientific-paper
snapshot_sha256: 347e804d5caebb41c7af67d32606e4d701abef585d8d3e55c6fb9b9c1690580f
ingested: "2026-12-25"
occasion: "When does maintaining reusable accounts of past experience help or harm later agents compared with reconstructing lessons on demand, and what difference does access to the original evidence make?"
type: types/ingest-report.md
learning_claims: true
domains: [ARC-AGI Stream, episodic buffers, memory consolidation, procedural interference]
tags: [agent-memory, learning-theory, continual-learning, context-engineering, evaluation, trace-learning]
---

# Ingest: Useful Memories Become Faulty When Continuously Updated by LLMs

## Classification

[This arXiv preprint](https://arxiv.org/abs/2605.12978) reports controlled experiments, repeated runs and inspections of the resulting memory entries. Dylan Zhang and colleagues at UIUC and Tsinghua introduce the task generator and document the solver and memory-manager prompts.

## Summary

Zhang and colleagues test whether fixed-weight agents benefit as they repeatedly turn past solutions into reusable text. Early gains can disappear: in one ALFWorld run a solver went from 35 wins in 48 tasks after 20 rewrites to 15 after 200, matching its no-memory baseline. On generated ARC-style grid problems, even correct solution code yielded worse strategies when processed one problem at a time than when consolidated in batches. The authors trace examples of merged task families, lost conditions and rules fitted to incidental details. When the manager could keep examples instead of replacing them with strategies, showing the solver those retained examples accounted for most of the gain in a readout experiment. The authors recommend delaying consolidation and preserving evidence rather than rewriting after every interaction.

## Contribution assessment (our opinion)

The strongest contribution is a way to test whether maintenance itself causes regressions. Replaying a fixed pool of correct solutions weakens two plausible explanations, bad demonstrations and changing tasks. Known task families then let the authors trace a wrong decision back to a plausible strategy for a different problem. That combination seems more useful for diagnosing future systems than the ranking of memory policies, which changes with batch size. The evidence makes automatic rewriting hard to defend as harmless without establishing a best replacement.

## Quotes

No source quotes have been retained yet.

## Connections Found

The paper supplies a partial test of the comparison in [Retaining episode evidence keeps a distilled rule open to re-examination](../theory/retaining-episode-evidence-keeps-a-distilled-rule-open-to.md). At four checkpoints in the ground-truth ARC stream, the authors varied what the solver saw from the same automatically managed stores. Episodes alone recovered most of the benefit, strategies alone never beat zero-shot, and both together added a few points over episodes alone (Appendix K.1). But extracting a strategy consumed its source episodes. The remaining examples could help directly without letting the solver check that strategy against its own evidence.

The study also qualifies the [lesson boundary criterion](../theory/abstract-an-experience-only-when-you-can-state-the-boundary.md). In Appendix D.5 a strategy explicitly applied to the most frequent shape. The solver followed it on a task requiring the largest object instead. Stating a condition makes the mismatch inspectable; it does not ensure the solver will reject the wrong rule.

## Learning Claims (our opinion)

In the self-solve stream, the agent records its own attempts. The manager can keep or remove examples, or turn selected examples into strategies that later solver calls receive. The ground-truth stream substitutes supplied solutions for the agent's attempts. Neither changes model weights.

Against the [theory builder](../theory/definitions/theory-builder.md) conditions, **localized content** is clear: numbered entries can state a trigger separately from a procedure. **Consumption** is visible in the largest-object example: the generated code changes the selection test from size to shape frequency while keeping the copying operation. **Content-directed criticism** is less clear inside the agent. Grading a solution identifies a failed attempt, not which strategy claim failed. The researchers themselves tested a suspect WebShop paging workflow by removing it. **Iteration** of edits is documented, but the paper does not trace an agent's criticism of a specific rule through a retained correction into the next round.

The stores persist across problems, and saved workflows can guide separate evaluation runs with different solvers. That is evidence of system-level learning where the retained text changes behavior, even when it makes behavior worse. The [fixed update space](../theory/learning-inside-a-fixed-decomposition-inherits-its-mistakes.md) matters: the ARC manager can choose which examples to combine, but cannot use the documented extraction operation to keep those same examples available as linked support. Better choices within that interface do not tell us how well such a fallback would work.

## Extractable Value

1. **Compare against cases, not just an empty prompt.** Across ten GPT-5.4 runs on ARC-AGI Stream, mean accuracy was 38.6% without memory, 76.6% with ground-truth code examples and 70.4% with natural-language examples. Forced updating after each example reached 43.2% at step 400 (Tables 17–18). A gain over no memory can hide a large loss relative to showing the solver the evidence directly. [experiment]
2. **Separate editing old lessons from consulting them.** With the same ordered ARC batches, forced updates one example at a time reached 64% when the manager could add and delete but not rewrite entries, versus 43.2% with rewriting. In an append-only comparison, hiding earlier entries from the writer helped at batch size one but hurt at early checkpoints with batches of eight; the latter hidden store eventually exceeded the context window (Tables 5 and 23). A policy that avoids copying earlier mistakes can also lose the ability to suppress duplicates. [experiment]
3. **Check a suspect rule against the behavior it predicts.** Removing only the paging workflow from an eight-workflow WebShop prompt reduced page turns from 421 to 181 and increased wins from 7 to 14 in 50 GPT-5.4-mini sessions (Tables 15–16). This single run implicates the entry, not any one clause within it. [quick-win]

## Limitations (our opinion)

Direct use of examples does not distinguish reconstructing a general lesson from adapting nearby code. Nor do the comparisons equalize the cost of writing, retrieving and reading each representation. The trajectory controls are not uniformly original records: AppWorld uses per-run prose summaries, and Table 21 labels the ALFWorld logs as summarized. These comparisons bear on the extra step of combining cases, not on whether verbatim transcripts are necessary.

The abstract says 54% of 19 previously solved problems failed; Figure 2 reports 52.6% **accuracy** and the introduction says 46% failed. The ten-run comparison on that selected set is clearer: 70.0% batched versus 55.8% streamed (Table 19). Selection for prior success makes this a regression probe, not a population failure rate. Nor does discretion always help: at batch size eight, step 400, automatic management averaged 39.8% against 47.8% for forced updates (Table 18).

## Recommended Next Action

Run the [episode-retention note's comparison](../theory/retaining-episode-evidence-keeps-a-distilled-rule-open-to.md#comparing-the-retention-choices) on matched KB review cases with a changed applicability condition: give fresh agents cases alone, a maintained rule alone, or the same rule with its source cases available on demand, and record corrections after consultation and total cost under a common budget.
