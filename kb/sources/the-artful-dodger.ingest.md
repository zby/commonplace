---
description: "Four mock-debate experiments separate answering a nearby question from answering the one asked, and show how question visibility affects recall."
source: https://doi.org/10.1037/a0023439
captured: "2026-12-09"
capture: pdftotext
capture_scope: full-source
doi: "10.1037/a0023439"
genre: scientific-paper
snapshot_sha256: 0cb0cb5a8a8dbbdf47520ea51eea0a94cf91330500f697729d7178708401f3c8
ingested: "2026-12-09"
occasion: "What vocabulary should the workshop use for how responses handle the asked question and an adjacent question?"
type: types/ingest-report.md
tags: [evaluation]
domains: [question dodging, question recall, conversational relevance, speaker fluency]
---

# Ingest: The Artful Dodger: Answering the Wrong Question the Right Way

## Classification

A 2011 *Journal of Experimental Psychology: Applied* article reporting four controlled experiments, with methods, results, and mock-debate scripts.
Author: Todd Rogers (ideas42 and Analyst Institute) and Michael I. Norton (Harvard Business School).

## Summary

Rogers and Norton ask when listeners miss that a speaker answered a different question. Across four mock-debate experiments, the second speaker's health-care answer was held fixed in substance while the question and other features of the exchange varied. With that script, listeners were less likely to recognize the question afterward in a four-option recall test when the speaker answered a similar but different question than when he answered the one asked. Recall in the similar-question condition improved when listeners were told to check whether the question was answered or when its text stayed onscreen during the reply. A dissimilar mismatch was more readily recalled and drew worse speaker ratings than the similar mismatch. In the fluency comparison, a fluent answer to the similar question earned better speaker ratings than the same answer delivered disfluently to the question it actually addressed.

## Contribution assessment (our opinion)

The paper makes a useful advance on when violations of conversational relevance go unnoticed. Holding the answer fixed helps distinguish question–answer fit from the quality of the answer itself. The instruction and display comparisons show that the recall gap is not inevitable in this setting. That is stronger evidence for the phenomenon than for the proposed explanation: the design does not isolate a default goal of judging the speaker from other explanations, such as interference with recall. The display result offers a practical intervention to test beyond the mock debate, not evidence that it already works there.

## Quotes

> In 4 studies, we show that listeners can fail to detect dodges when speakers answer similar— but objectively incorrect— questions (the “artful dodge”),
> --- `kb/sources/.snapshots/the-artful-dodger.md:38-39` @ `sha256:0cb0cb5a8a8dbbdf47520ea51eea0a94cf91330500f697729d7178708401f3c8`

## Connections Found

This paper supplies a human comparison for [LLM generation can hide a relaxed goal where human writing exposes a stall](../theory/llm-generation-relaxes-goals-where-human-writing-stalls.md). The distinction worth carrying over is between a response that misses the request and a reader who overlooks that miss. The note conjectures how a model can silently drop a requirement; the paper instead scripts a mismatch and measures how human observers remember the question and rate the speaker. A nearby question need not be a weaker version of the original.

## Extractable Value

1. **Name what the response does before judging why.** Use *direct answer* when it answers the asked question, *answer with extension* when it answers the asked question and also addresses a nearby one, *explicit reframe* when it says it is taking up a different question instead, and *unmarked substitution* when it answers a nearby question in place of the asked one without saying so. The paper's *artful dodge* is an unmarked substitution that goes unnoticed, in a study framed around deliberate evasion. Do not infer intent or whether a reader noticed from the response alone. The paper illustrates substitution; the other terms are proposed workshop distinctions, not tested categories. [quick-win]
2. **Check fit before rating presentation.** In Study 4, with the same mock-debate reply to the same similar-but-different question, forced-choice recall rose from 39% to 88% when the question text was visible during the answer. That suggests a test for KB review: keep the exact request and response fixed and compare separate judgments of request fulfillment and presentation, with and without an explicit request-fit check. The study does not establish that the check helps agent reviewers. [experiment]

## Limitations (our opinion)

Correctly recalling the question afterward is not the same as noticing the mismatch during the reply. A listener can recall the question without noticing the mismatch, and a four-option test permits guessing. The goal and display comparisons show that changing the task or the available cue changes recall; they do not prove that listeners normally prioritize judging the speaker. The studies reuse one scripted answer and a small set of political topics with observers who cannot ask follow-ups. They do not establish a general threshold for when two questions count as similar, or compare silent substitution with an explicit reframe or an answer that adds adjacent material. Speaker ratings measure impressions, not fulfillment of the request.

## Recommended Next Action

Add a four-term entry to the workshop's working glossary: direct answer, answer with extension, explicit reframe, and unmarked substitution. Define each by what it does with the asked question, without inferring intent or whether a reader noticed the switch.
