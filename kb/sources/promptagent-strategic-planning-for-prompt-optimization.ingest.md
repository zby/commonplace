---
description: "Error-guided search over task prompts, with a five-task ablation that varies the search strategy while keeping the prompt generator fixed."
source: https://arxiv.org/abs/2310.16427
captured: "2026-12-15"
capture: pdftotext
capture_scope: full-source
genre: scientific-paper
snapshot_sha256: 437bea44548f628f06a4f5c9b6ba5e174c06c20a388fe7280c9a4239b30af51e
ingested: "2026-12-15"
type: types/ingest-report.md
domains: [prompt-optimization, monte-carlo-tree-search, model-error-feedback]
tags: [improvement-loop, self-improving-systems, learning-theory, evaluation]
learning_claims: true
---

# Ingest: PromptAgent — Strategic planning for prompt optimization

## Classification

The arXiv v2 paper specifies a prompt optimizer and reports benchmark comparisons, a search-strategy ablation, and example revision paths.
Author: Xinyuan Wang, Chenxi Li, Zhen Wang, and coauthors from UC San Diego, Mohamed bin Zayed University of Artificial Intelligence, Microsoft Research, Carnegie Mellon University, and Georgia Tech.

## Summary

[PromptAgent](https://arxiv.org/abs/2310.16427) uses Monte Carlo tree search (MCTS) to revise a task instruction without changing model weights. GPT-4 diagnoses errors made by the task model (GPT-3.5 by default) on labeled examples and rewrites the instruction using that feedback and earlier prompts on the branch. Scores on a separate reward set steer the search and select a prompt for evaluation on a final test set. In the 12-task benchmark, the complete method beat the reported baselines on 11 tasks; few-shot chain-of-thought did better on Object Counting. On five tasks, MCTS beat one-step sampling, greedy search, and beam search with the same error-guided rewrite procedure and similar numbers of candidate prompts (Table 4).

## Contribution assessment (our opinion)

Improving instructions for API-only models is an important problem when labeled examples are easier to obtain than expert-written prompts. The paper's likely contribution is the combination of error-based rewriting with a controller that can revisit earlier prompt versions, plus a comparison that lets simpler controllers win. The five-task ablation makes the gain more persuasive than the headline baseline comparison alone. It leaves open whether the gain would survive a budget matched on actual model cost. The evidence supports a useful way to search for prompts, not parity with expert prompt engineers: the human baselines are ordinary task instructions, not a systematic expert comparison.

## Quotes

No source quotes have been retained yet.

## Connections Found

This is a bounded empirical case for [judging a search controller by what it brings to stronger evaluation](../theory/a-search-controller-is-tested-by-what-it-brings-to-stronger-evaluation.md). On five tasks, one-step sampling, greedy search, and beam search delivered lower final test scores than MCTS while the error-feedback and rewrite procedure stayed fixed and the candidate counts were similar. The test used fresh examples, not a different standard of quality. It is also a case of [selecting a reusable instruction by testing alternatives](../theory/testing-model-generated-instructions-can-yield-a-reusable-choice.md): the selected prompt is run on new inputs without rerunning the search, but the paper does not track deployment.

## Learning Claims (our opinion)

PromptAgent stores whole prompts as tree nodes. From a batch of wrong predictions and their labels, the optimizer writes an error explanation and uses it, the examples, and the branch's prompt history to propose revised prompts. A separate reward set ranks candidates and steers later search. The prompt can change; the models, the formats for diagnosis and rewriting, the rest of the task input, and the scoring rules stay outside the update space. The reported gains therefore do not compare whole-prompt rewriting with changing the surrounding workflow or testing individual prompt clauses separately.

At the boundary of the optimizer plus task model, the design meets the [theory-builder](../theory/definitions/theory-builder.md) conditions at coarse granularity:

- **Localized content:** Each node states a readable task procedure. Rewrites can target particular guidance, but there are no separately tracked commitments or clause-level scores.
- **Consumption:** The task model runs with the candidate instructions. The test comparisons show that switching the whole prompt changes performance in this setup, not which individual clause matters.
- **Content-directed criticism:** Figure 5 shows stated objections to specific omissions, such as not making clear which associated terms to exclude in a named-entity extraction task. This is more than ranking prompts by score, but a prediction error does not identify which part of the prompt caused it, and the diagnoses are not independently checked.
- **Iteration:** In the illustrated revision path (Figure 5), criticism changes the prompt that subsequent rounds execute and rewrite. The tree keeps alternative versions and their scores within the run.

The selected prompt persists through final testing. That is a bounded case of [generate-and-test learning](../theory/definitions/generate-and-test-learning.md) for the combined system's task instructions: alternatives can be rejected, and the retained prompt improves performance on new examples of the same benchmark task. This does not show that the optimizer gets better at optimizing, or that its diagnoses carry over to future runs or different tasks. The authors' *self-reflection* refers to model-written criticism of task prompts, not revision of the search machinery or its evaluation criterion.

## Extractable Value

1. **A controlled comparison of prompt-search strategies.** With the same error-based proposal and rewrite procedure and similar candidate counts, the five-task ablation favors MCTS on the final tests. This gives Commonplace a concrete precedent for comparing controllers by the candidates they deliver, without crediting the larger optimization system for the isolated result. [quick-win]
2. **Separate evidence for proposing, selecting, and testing revisions.** Labeled failures suggest changes, a repeatedly used reward split ranks them, and a separate test split checks the selected whole instruction. A KB revision experiment could use this separation where it has enough adjudicated cases, without treating a surviving revision as proof of the diagnosis that prompted it. [experiment]

## Limitations (our opinion)

The comparisons with Automatic Prompt Engineer and ordinary human prompts do not isolate error-based diagnosis: proposal generation and search change together. Table 4 holds the rewrite procedure fixed, but tests controller configurations rather than lookahead or backtracking individually. Similar candidate counts do not match token use, model calls, or time. The paper also does not test whether simpler direct rewrites from the same errors would work as well as an explicit diagnosis step.

The final tests use fresh examples of the same tasks and scoring rules, not new tasks or judgments of whether the added guidance is correct. Transfer to GPT-4 and PaLM 2 is tested on those same tasks against human and Automatic Prompt Engineer prompts; results vary by model and task. These tests do not establish that the approach can improve KB instructions where correctness, scope, and usability are harder to score than a benchmark answer.

## Recommended Next Action

Add the five-task search ablation to [A search controller is tested by what it brings to stronger evaluation](../theory/a-search-controller-is-tested-by-what-it-brings-to-stronger-evaluation.md) as a case with a fixed proposal procedure, separate final tests, and comparable candidate counts but unmatched total cost.
