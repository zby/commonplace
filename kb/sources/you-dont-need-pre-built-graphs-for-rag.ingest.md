---
description: "LogicRAG schedules searches by dependencies among subquestions. Its multi-hop results supply a baseline for testing what investigators gain by sharing editable conclusions rather than reconstructing them."
source: https://arxiv.org/abs/2508.06105
captured: "2026-12-25"
capture: pdftotext
capture_scope: full-source
genre: scientific-paper
snapshot_sha256: 346f45de980d17a817f0b5cb5bf3e4562e86031e805d696cdf86d06082f46234
ingested: "2026-12-25"
occasion: "What does a shared editable wiki add to search, linked records and other ways of organizing open-ended knowledge work across investigators?"
type: types/ingest-report.md
domains: [LogicRAG, GraphRAG, multi-hop QA, query dependency graphs]
tags: [architecture, context-engineering]
learning_claims: true
---

# Ingest: You Don't Need Pre-built Graphs for RAG

## Classification

Shengyuan Chen and colleagues at the Hong Kong Polytechnic University present [LogicRAG](https://arxiv.org/abs/2508.06105v2) in an arXiv research paper. The method's designers supply pseudocode, benchmark comparisons and component experiments.

## Summary

LogicRAG builds a graph of what must be answered before what, rather than indexing relationships among documents in advance. A language model splits a question into subquestions, orders them by dependency and merges those at the same level into one search. A rolling summary carries selected evidence forward, and the model can add a search when it notices a gap. On 1,000 validation questions each from HotpotQA, 2WikiMQA and MuSiQue, the full pipeline led the reported baselines on model-judged accuracy. On string containment it led on two datasets but trailed HippoRAG2 on HotpotQA (54.8% versus 56.7%, Table 1), contrary to the paper's blanket claim.

## Contribution assessment (our opinion)

The strongest result is that a competitive multi-hop system can dispense with building a corpus graph. That matters when the terms for a useful search emerge only after an earlier question is answered. The full pipeline's 64.7% string accuracy against HippoRAG2's 50.0% on 2WikiMQA makes the alternative worth taking seriously. Without a matched iterative retriever that omits explicit dependencies, the paper leaves open how much the graph adds beyond repeated, informed searches.

## Quotes

No source quotes have been retained yet.

## Connections Found

LogicRAG supplies a search baseline for [evaluating knowledge access end to end](../theory/knowledge-access-architecture-must-be-evaluated-end-to-end.md). Search can already assemble a chain of evidence for one investigator. The paper measures the resulting answer, but stops before a second investigator could reuse, challenge or correct that chain. That is where a shared editable account could earn its upkeep.

## Learning Claims (our opinion)

Algorithm 1 lets the model append an unresolved subquestion to the schedule. The dependency edges state identifiable claims about precedence, and the scheduler consumes them to group and order searches. The completeness check can expose a missing step, but the paper does not show the model arguing against a particular dependency or intermediate answer. An added step changes later retrieval within the question, so the design supports learning at that timescale. Iteration on a stated criticism remains less clear than iteration on a detected gap. The paper shows neither retention across questions nor an isolated improvement from revising the plan. The model can extend the plan but does not revise the rule that merges same-level searches.

## Extractable Value

1. **Separate reconstruction from reuse.** Give investigators working from linked records the same ability to plan dependent searches as wiki users. Then test whether a later investigator can detect and repair an outdated conclusion more reliably with a shared account than by reconstructing it from the records. The benchmark supplies the search method, not the handoff result. [experiment]
2. **Check what fewer searches leave out.** Merging same-level subquestions reduced retrieval rounds in LogicRAG (Figure 7). The authors also observed premature answers on long questions. Count unresolved evidence needs alongside rounds to distinguish efficient batching from early stopping. [quick-win]

## Limitations (our opinion)

The authors pooled supporting and distractor passages for the sampled questions. Finding a known answer in that pool differs from deciding which questions remain open. Even the worked example gives the expected month while identifying the same historical phrase with the Polish–Lithuanian Commonwealth in the explanation and the USSR in the answer notes. Answer accuracy can miss an error a later investigator would inherit.

The RAG comparisons share embedding and generation models but vary retrieval and synthesis together. Table 4 excludes graph construction: on 2WikiMQA LogicRAG used fewer tokens per question than HippoRAG2 (1,778 versus 2,809) but took longer (9.83 versus 5.89 seconds). Neither this comparison nor the separate build measurements establish total cost over repeated use and updates.

## Recommended Next Action

Draft a handoff test for [Knowledge-access architecture must be evaluated end to end](../theory/knowledge-access-architecture-must-be-evaluated-end-to-end.md) comparing planned search over linked records with the same search plus an editable synthesis, scoring whether a second investigator corrects a conclusion after a source changes and counting both investigators' work.
