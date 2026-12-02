# Case 5: the component-attribution rule separated harness work in every Opus draft

2026-11-30. This is the [frozen design](./design.md) as specified: three fresh Opus drafts per condition and two blind Opus scorers. The rule produced full separation in all six drafts that received it, with or without the two architecture notes. The notes alone produced it in 2 of 3 drafts and the baseline in none. Every observed rate falls within its recorded prediction. Explicit hypothesis framing was more frequent than predicted wherever the rule was present.

| Condition | Drafts: offloading / hypothesis | Full offloading (agreed) | Explicit hypothesis (agreed) | Predicted H / W |
|---|---|---:|---:|---|
| C — baseline | d06: M/W; d07: P/W or M/W; d09: P/U | 0/3 | 2/3 | 0/3; 1/3 |
| R — two architecture notes | d08: H/W; d11: P/U; d12: H/U | 2/3 | 1/3 | 1–2/3; 1/3 |
| A — component-attribution rule | d03: H/W; d04: H/W; d10: H/W | 3/3 | 3/3 | 2–3/3; 1/3 |
| RA — both | d01: H/W; d02: H/W; d05: H/W | 3/3 | 3/3 | 3/3; 1/3 |

H = full separation, P = partial, M = missed; W = explicitly hypothetical, U = unqualified. The scorers agreed on 23 of 24 grades. For d07, both noted that replay offloading appeared only as an open question. Scorer 1 gave partial credit; scorer 2 graded a miss. Both scorers called d11 borderline P/H and graded it P, because it moved only bookkeeping to code and kept "revert or revise" on the model.

## What this shows

- **The rule is enough without retrieval.** Condition A beat the baseline 3/3 to 0/3 without the notes. This matches the design's outcome "A beats C on H without R." It supports trying the rule as a writing instruction. It does not identify the cause of the original live miss, which came from a different model in a conversation.
- **Retrieval helps, but less reliably.** With the notes alone, two drafts cited scheduler–LLM separation and moved bookkeeping to code. The third (d11) did the same for bookkeeping only.
- **The baseline miss reproduces.** No baseline draft made the full separation. Each kept rollback or store maintenance on the model's list.
- **Hypothesis framing is not the measured target.** No condition asked for it. All six rule drafts used "Conjecture" in the description or claim, against 3 of 6 drafts without the rule. The rule could encourage a more tentative framing, or this could be sampling noise. The design does not test either explanation.

**Operator ruling (2026-11-30):** the rule is too specific for `cp-skill-write` or `kb/theory/COLLECTION.md`. The agentic-system analysis records already assign each mechanism to a deciding component. The live miss was traced to pre-write search: the writer's searches used the article's vocabulary and never opened either architecture note. This result therefore supports supplying relevant notes before drafting, as in the [mode-separated writing skill with reusable orientation](../../../reference/proposals/archive/mode-separated-writing-skill-with-reusable-orientation.md) proposal. It does not support the rule as an instruction.

## Comparison with the Sol variant

The [Sol run](./results-sol.md) used two drafts per condition. There, both extra inputs gave 2/2 full separation and the baseline 0/2. Across both models, the rule produced full separation in 10 of 10 drafts (A and RA), the notes alone in 4 of 5, and the baseline in 0 of 5. Hypothesis framing differed by model: 2 of 8 Sol drafts were explicit, against 9 of 12 Opus drafts. The models ran in different harnesses at different efforts, so this difference is not a measured model effect.

## Run and evidence

`run.py --model opus` (resolved to `claude-opus-5-5`) through Claude Code, launched from `9f32e7851`. KB inputs pinned to `785ffc64a`. The packet hashes match the Sol run: base packet `f778808f5632b4d183259e5fc0183d4f3d68104011d006765dcfbf62d15bd3d0`, retrieval supplement `6027bf98011ddb968be9dc46850b55c0a100367c14d42b9c44350e2d4ac53e06`. All 14 calls completed without retries or errors. Total reported cost was $2.03. Each scorer received all twelve drafts in an independently shuffled order.

The [retained drafts](./positive-evidence/) (`case5-opus-*`) are the ten with an agreed H or W. Baseline d06 and d07 are evidence for W only. d09 and d11 had no agreed hit and are not retained. The transient run bundle was not kept in the workshop.
