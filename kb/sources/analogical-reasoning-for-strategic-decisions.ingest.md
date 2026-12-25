---
description: "With two stories already supplied, hinted GPT-4 claimed nearly every match, right or wrong. The study offers a way to test whether a KB connection helps reject misleading analogies."
source: https://arxiv.org/abs/2505.00603
captured: "2026-12-25"
capture: pdftotext
capture_scope: full-source
genre: scientific-paper
snapshot_sha256: 3e467dbceba352d97fd0fd4c6a700c3bd6c93180ce2b8ce34b9fd1f4f034cbb1
ingested: "2026-12-25"
occasion: "How can investigators find and use a relevant earlier case when the present problem gives them no obvious search terms, and what do maintained connections add to reasoning at retrieval time?"
type: types/ingest-report.md
domains: [analogical matching, strategic decisions, causal schemas, claimed story use]
tags: [discovery, learning-theory, evaluation, llm-reliability, method-guided-action]
---

# Ingest: Can LLMs Help Improve Analogical Reasoning for Strategic Decisions?

## Classification

This [research preprint](https://arxiv.org/abs/2505.00603) reports a laboratory comparison with prespecified causal mappings and manually coded responses. Authors Phanish Puranam, Prothit Sen and Maciej Workiewicz teach strategy or management at INSEAD, the Indian School of Business and ESSEC, respectively.

## Summary

The authors compare 199 business students and 60 GPT-4 trials on two business problems. Both groups first read and summarized two stories. The intended matches were converging radiation beams for supplying a factory over capacity-limited routes, and survivor testimony for interpreting a training pilot that counted only completers. A hint suggested using a story without saying which. In the hinted condition, GPT-4 claimed the intended story in all 30 applicable cases but also claimed the wrong story in 29 of 30 cases (Table 5). Students claimed fewer correct matches but were more selective: precision was 0.67–0.75 versus GPT-4’s 0.50–0.52. The authors classify model errors mainly as surface matches and human errors mainly as mistaken causal mappings. They propose having people screen model suggestions but did not test teams.

## Contribution assessment (our opinion)

A decision maker can draw a plausible lesson from the wrong precedent. Compared with the single-source tasks the authors discuss, adding a rival story makes that error visible even when the answer also cites the right precedent. This is a useful diagnostic advance. Claiming both stories indiscriminately would nearly reproduce the hinted model scores, so the results tell us less about comparative reasoning ability than about the inadequacy of counting correct endorsements alone.

## Quotes

No source quotes have been retained yet.

## Connections Found

The study supplies a failure case for [Recognition, not linking](../theory/recognition-not-linking-is-the-hard-problem-in-knowledge-systems.md). Even with both cases in view, a reader can miss which relation matters. A maintained connection could supply a test for recognizing that relation, beyond bringing the cases together. The experiment measures neither the benefit of recording that test nor the cost of recognizing versus stating a connection.

## Extractable Value

1. **Turn the suspected relation into a search question.** For the pilot, ask whose outcomes could never enter the report. That question connects employees who quit to sailors who never returned, without requiring the investigator to know the term *survivorship bias*. A link explaining the parallel could also say when to reject it: if the pilot counted everyone who started, selective completion cannot explain the result through missing reports. This is a proposed use of the example, not a tested search method. [quick-win]
2. **Give the right case a plausible rival.** A model response used radiation damage to suggest that uniform training could harm some employees. That may be worth investigating, but it does not explain how restricting the pilot sample could distort the estimate. Score whether the investigator found the relevant case, rejected an unsupported inference and used the relation to guide the next check. A citation alone earns no credit for the latter two. [experiment]

## Limitations (our opinion)

The paper’s recall concerns claimed use of a supplied story, not finding an unanticipated precedent in a collection. The hint may have encouraged mentioning everything available. The authors did not vary the candidate set, compare bare links with explanations or independently test whether the reported story generated the solution. Comparing these tasks with earlier single-story studies also changes the problems, so it cannot isolate the cost of adding a rival.

Section 4.2 reports unhinted analogy use in 14 of 15 GPT-4 HR responses, yet Table 3 records no unhinted GPT-4 claims for either story. The paper does not reconcile solution coding with those claims. The prose also calls unhinted human radiation precision perfect despite three true and four false positives. These discrepancies weaken conclusions about spontaneous use. The hinted counts describe two particular puzzles, students and a September 2024 version of GPT-4, not a general division of abilities.

## Recommended Next Action

Pilot the mechanism-note heuristic in [Recognition, not linking](../theory/recognition-not-linking-is-the-hard-problem-in-knowledge-systems.md) on a case with no shared search terms, comparing unaided search, bare links and the same links with a causal fit test. Record case discovery separately from rejection of a plausible rival and correct use of the precedent.
