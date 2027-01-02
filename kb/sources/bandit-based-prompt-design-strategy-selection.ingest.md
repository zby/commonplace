---
description: "Compares adaptive, uniform, and model-selected prompt rewrites within EvoPrompt; separates strategy feedback from prompt retention and held-out accuracy."
source: https://aclanthology.org/2025.findings-acl.1070.pdf
captured: "2026-12-15"
capture: pdftotext
capture_scope: full-source
genre: scientific-paper
snapshot_sha256: 1de0b3f18eacd16707266a9e8e2c1a21838f04ee65b7aecaad1acd1ed8bd10cd
ingested: "2026-12-15"
type: types/ingest-report.md
domains: [discrete-prompt-optimization, Thompson-sampling, EvoPrompt, BIG-Bench-Hard]
tags: [improvement-loop, self-improving-systems, learning-theory, evaluation]
learning_claims: true
---

# Ingest: Bandit-Based Prompt Design Strategy Selection Improves Prompt Optimizers

## Classification

This [ACL 2025 Findings paper](https://aclanthology.org/2025.findings-acl.1070.pdf) describes an optimization algorithm, benchmark comparisons, and a call-budget analysis.
Author: Rin Ashizawa, Yoichi Hirose, Nozomu Yoshinari, Kento Uchida, and Shinichi Shirakawa, Yokohama National University.

## Summary

The paper adds a strategy selector after EvoPrompt generates a candidate rewrite. A strategy is a prose guideline for rewriting the task description, not a workflow rule learned by the optimizer. With GPT-4o mini doing the rewriting and the three demonstration examples fixed, the differential-evolution variant averaged 55.67% held-out accuracy over 27 BIG-Bench Hard tasks with Llama-3-8B-Instruct as solver. Uniform selection from the same menu scored 53.87%, an APET-based variant that lets the model choose from the full menu scored 52.87%, and EvoPrompt without the extra stage scored 48.43% (Table 2). The genetic-algorithm variant showed a smaller average gain over its unmodified baseline. With GPT-4o mini as solver, the differential-evolution comparison covered only three tasks; most of the gain came from one.

## Contribution assessment (our opinion)

Choosing when to apply prompting advice matters because useful rewrites vary by task and model. The paper's likely contribution is making that choice a testable component of prompt search rather than inventing a new bandit method. The uniform baseline challenges the idea that the gains over unmodified EvoPrompt all come from adaptation: much of the gain is already present with random strategy choice. The adaptive selector's smaller lead under the same menu and rewrite interface is promising, but its robustness under matched costs or other rewrite interfaces remains open.

## Quotes

No source quotes have been retained yet.

## Connections Found

This is a bounded empirical case for [judging a search controller by what it brings to stronger evaluation](../theory/a-search-controller-is-tested-by-what-it-brings-to-stronger-evaluation.md). Within EvoPrompt's task-description search, development scores route further search and select a final prompt. Held-out examples from the same task then test that prompt. Appendix E matches the number of prompt-designer API calls for Thompson sampling versus unmodified EvoPrompt. It tests the whole added stage under that cap, not adaptation versus uniform selection at equal cost.

## Learning Claims (our opinion)

Thompson sampling draws a success probability for each option from a beta distribution and takes the option with the highest draw. The options are eleven prescribed rewrites and an inaction arm, which skips the extra rewrite but keeps the evolutionary offspring. The chosen option is rewarded if the resulting prompt beats the best parent on development accuracy. Its binary reward history updates future draws directly. A separate, reject-capable evaluation retains prompts for later generations: this part of the optimizer works by [generate-and-test learning](../theory/definitions/generate-and-test-learning.md), unlike the updates to the arm distributions.

Against the [theory builder](../theory/definitions/theory-builder.md) definition, the task instructions are clearly localized as prose, generally evaluated as whole units. Consumption is explicit: the solver takes the instructions as input, and retained instructions feed later proposals. Content-directed criticism is not shown: the score can reject an instruction but does not state what was wrong with it. Iteration is clear for score-based selection, not for stated criticism: surviving prompts and arm statistics shape later rounds. Both persist within a run; the returned prompt is tested on unseen examples, but neither deployment nor reuse of the learned arm preferences in another run is demonstrated.

The held-out results support improved capacity on new examples of the same benchmark task, not acquisition of general prompt-design knowledge. The selector pools rewards within each run rather than conditioning its choice on the current draft. The rewriter can nevertheless compose strategies over successive edits. Neither process can change the supplied menu, examples, or scoring rule; the results do not favor those fixed choices over alternatives.

## Extractable Value

1. **Test routing by downstream yield.** Keep the prompt designer, rewrite interface, and menu fixed when comparing adaptive and uniform routing. Use held-out performance of selected prompts as the outcome, not the controller's internal reward rate. For a KB trial, also match the resource budget. [experiment]
2. **Distinguish skipping a rewrite from rejecting a candidate.** The inaction arm leaves the evolutionary offspring intact; it does not preserve the incumbent by fiat. A controller can decline an extra intervention without weakening the evaluation that decides what to keep. [quick-win]

## Limitations (our opinion)

The reward credits the selected option for the performance of a complete prompt, including the preceding evolutionary edit and the rewriter's interpretation. It does not isolate a guideline's effect. There is no matched comparison to an extra rewrite call without strategy guidance, so the gains over unmodified EvoPrompt do not isolate the value of the menu. The APET-based variant can combine guidelines and skips the extra rewrite half the time, so its lower mean does not isolate a model's strategy-selection ability. The study also does not isolate whether the inaction arm prevents regressions. Held-out exact-match accuracy tests the frozen task and scoring setup; it does not establish that the selector would help with open-ended KB revisions.

## Recommended Next Action

Add the paper's bounded EvoPrompt comparison to [A search controller is tested by what it brings to stronger evaluation](../theory/a-search-controller-is-tested-by-what-it-brings-to-stronger-evaluation.md), distinguishing the same-menu selector test from the equal-call comparison against unmodified EvoPrompt.
