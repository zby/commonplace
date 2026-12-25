---
description: "InMind separates direct recall from use when a question gives no obvious cue. Its controls can test whether a maintained link brings an earlier case into view and whether the case changes a decision."
source: https://arxiv.org/abs/2607.24368
captured: "2026-12-25"
capture: pdftotext
capture_scope: full-source
genre: scientific-paper
snapshot_sha256: df3dc93f61d2753cc770f5e9ae87df5f7d3122d88f07830641859c38cf2b8b0d
ingested: "2026-12-25"
occasion: "How can investigators find and use a relevant earlier case when the present problem gives them no obvious search terms, and what do maintained connections add to reasoning at retrieval time?"
type: types/ingest-report.md
domains: [InMind, implicit association, target recall, always-in-state memory]
tags: [agent-memory, learning-theory, context-engineering, failure-modes, evaluation, architecture]
learning_claims: true
---

# Ingest: Keep It InMind: Benchmarking the Implicit-Association Blind Spot in Agent Memory

## Classification

This [arXiv preprint](https://arxiv.org/abs/2607.24368) introduces a benchmark, compares six memory systems and reports an expert audit of automated judgments. Ruizhe Li, Mingxuan Du, Benfeng Xu and Zhendong Mao, affiliated with the University of Science and Technology of China and Metastone Technology, document the task construction, prompts and system settings.

## Summary

InMind asks whether an assistant applies an explicit personal fact when only background knowledge connects it to a request. A macaron recipe matters to someone with a tree-nut allergy because it usually calls for almond flour. Across 125 expert-verified tasks selected to avoid obvious retrieval cues, 113 with public sources for the connection, GPT-5-mini scored 84% when given the relevant exchange and the indirect question alone. With the same answer model, direct recall reached 100% in one configuration, yet the six systems delivered the fact to the indirect answer context on at most 12% of tasks and scored at most 14.4% on judged application. A simple search over raw turns scored up to 16% on application. A separate probe scored 68.8% by rewriting a bounded profile after each session and supplying it whole. That comparison changes how facts are selected and represented as well as when they become visible.

## Contribution assessment (our opinion)

The strongest contribution is a way to challenge a reassuring but weak test of personal assistants: asking them to repeat what they know. Relative to the benchmarks compared in the paper, pairing each indirect decision with direct recall, a supplied-fact control and inspection of the actual context makes the failure unusually easy to locate. The large delivery gap survives doubts about answer grading. It gives future systems a useful test, but does not establish that reasoning before retrieval must fail.

## Quotes

No source quotes have been retained yet.

## Connections Found

InMind gives a concrete test of [what signal a selector has before it loads a case](../theory/rule-based-context-selection-needs-a-pre-existing-signal.md). Starting from a question about lilies, an investigator could infer a hazard to cats and search for cat ownership. A maintained connection from lilies to that hazard could supply the missing search term, provided the investigator reaches the link. The paper discusses the inference and tests a different alternative: keeping selected facts visible so the model can recognize the relation with both facts in view. It does not measure the added value of a maintained link.

The strongest evidence concerns [storage versus contextual activation](../theory/knowledge-storage-does-not-imply-contextual-activation.md). Checking the context without seeing the answer reveals a delivery failure that an apparently appropriate warning can hide. A model can mention allergens from recipe knowledge alone.

## Learning Claims (our opinion)

The profile updater reads the previous file and current session. It keeps facts likely to change advice or cause harm or distress if forgotten, within 200 lines and 25,000 bytes. The personal fact is explicit; what is implicit is its relevance. The updater need not learn the background relation.

Under the [theory builder criteria](../theory/definitions/theory-builder.md), the profile states identifiable claims, one per line. Direct recall after 38 intervening sessions supports consumption of retained personal information and thus learning about that user. Evidence that a particular fact changed an indirect decision is weaker: the paper does not repeat the same request with that fact removed. Selection for future usefulness does not show content-directed criticism of the claims. Successive rewrites carry state forward, but the benchmark reports no iteration in which criticism of a missed decision changes the next update. The profile improves judged application over the tested alternatives on these tasks; its [fixed update rules](../theory/learning-inside-a-fixed-decomposition-inherits-its-mistakes.md) show no corresponding improvement in the ability to decide what to retain across problems.

## Extractable Value

1. **Search for a condition that would change the decision.** Starting from the proposed action, name a consequence, then ask what earlier circumstance would make it matter. Search in the vocabulary of that circumstance. A link can preserve this reasoning for the next investigator, but only for connections someone anticipated. Section 5.1 proposes this search strategy without testing its reliability. [experiment]
2. **Locate the miss before changing the index.** Ask for the old case directly, try the new problem without naming it, and try again with the case supplied. Inspect what reached the investigator independently of the answer. If supplying the case still does not help, a better route to it may not fix the decision. [quick-win]
3. **Check for coincidental success.** Pair the problem with a variant where the old case no longer applies. Credit a decision that tracks the changed condition, not a generic caution repeated in both versions. This extends the paper’s judge audit with a control the authors lacked. [experiment]

## Limitations (our opinion)

The authors filtered out 700 of 1,000 generated candidates for similarity and used one background history. This tests a selected difficulty, not its frequency in investigations. Appendix G also limits the interpretation of direct recall: A-Mem received a raw note appended to a prebuilt bank and used cosine search. Its perfect direct score does not test survival through successive rewrites or the benefit of maintaining links. Neither that setup nor the tested graph traversal compares the same searcher with and without a verified connection.

GPT-5-mini both answered and judged. In the 100-record audit, experts agreed with 97 context-presence judgments but only 85 application judgments. All 15 application errors were false positives. The combined judge sometimes credited warnings even when the personal fact was absent, so application can exceed measured delivery. The profile comparison also leaves rewrite cost, privacy exposure and crowding under longer histories unresolved.

## Recommended Next Action

Draft a paired test for [Knowledge storage does not imply contextual activation](../theory/knowledge-storage-does-not-imply-contextual-activation.md) that gives the same investigator the same low-cue problem and search budget with and without a maintained link from a reachable topic to an earlier case, scoring case delivery and the resulting decision separately.
