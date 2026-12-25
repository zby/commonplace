---
description: "MRAgent uses dialogue evidence to discover the next search cue. Its ablations help separate the value of stored associations from adaptive search but leave their combined advantage over adaptive text search open."
source: https://arxiv.org/abs/2606.06036
captured: "2026-12-25"
capture: pdftotext
capture_scope: full-source
genre: scientific-paper
snapshot_sha256: 6466dc92f7a0b7dbdf7c9d32faf8c761fccf4161352355e672c2b5b19bac9536
ingested: "2026-12-25"
occasion: "How can investigators find and use a relevant earlier case when the present problem gives them no obvious search terms, and what do maintained connections add to reasoning at retrieval time?"
type: types/ingest-report.md
domains: [MRAgent, Cue–Tag–Content, LoCoMo, LongMemEval-S]
tags: [agent-memory, learning-theory, context-engineering, architecture]
learning_claims: true
---

# Ingest: Memory is Reconstructed, Not Retrieved: Graph Memory for LLM Agents

## Classification

Shuo Ji, Yibo Li and Bryan Hooi of the National University of Singapore present [a graph retrieval method](https://arxiv.org/abs/2606.06036), a formal comparison of retrieval policies and benchmark experiments. The paper identifies itself as an ICML 2026 proceedings contribution. The results here are the authors’ reports.

## Summary

MRAgent turns dialogue across sessions into dated episodes, facts and topics. A cue such as a person’s name leads to short descriptions of associations that the model can inspect before loading full episodes. The authors call these descriptions tags; unlike Commonplace topic tags, they label the relation between a cue and a particular memory. The model uses each result to choose another lookup, discard a branch or answer. With Gemini 2.5 Flash, the full system scored 84.21% versus 68.31% for the best baseline on non-adversarial LoCoMo questions and 72.95% versus 54.92% on the reported LongMemEval-S categories, by GPT-4o-mini judgment. These comparisons change both storage and search. The graph accumulates material without revising earlier entries.

## Contribution assessment (our opinion)

When the address of the next fact depends on the last fact read, committing to all lookups upfront can waste a limited budget. The paper makes this problem unusually easy to test by varying search depth and breadth and measuring supporting evidence separately from answers. Given prior work on iterative search, the more distinctive contribution appears to be the combination of selective graph access and evidence-guided search over personal histories. Its advantage over equally adaptive search without the graph remains uncertain.

## Quotes

No source quotes have been retained yet.

## Connections Found

MRAgent illustrates [the difference between available operations and the policy that chooses them](../theory/context-operation-interface-bounds-context-policy.md). Stored associations let the investigator inspect possible directions from a known cue and recover further cues from an episode. Reasoning supplies the connection specific to the question: in Figure 2, the month of Nate’s tournament becomes a constraint on which of Caroline’s activities to look for. No direct link between the two events is needed. The example explains how to discover a missing search term **after an initial match**, not how to start when nothing matches.

## Learning Claims (our opinion)

MRAgent retains selected evidence and uses it to redirect later calls during one question. Under the [theory builder criteria](../theory/definitions/theory-builder.md), episodes and facts clearly localize content. The screenplay example supports consumption: the agent uses dates to pair submissions with rejections. Checking chronology could expose a mistaken pairing, but the account shows neither a stated criticism of a particular claim nor a subsequent round shaped by that criticism. Pruning for relevance alone establishes neither condition.

The reported changes in search direction support learning within a query in the limited sense that retained evidence alters later behavior. Deeper search improved answers on the tested multi-hop questions. The dialogue record persists across sessions, but the paper does not show that a successful search changes the next investigation’s policy or improves future performance. This illustrates the [limit of adaptation within fixed choices](../theory/learning-inside-a-fixed-decomposition-inherits-its-mistakes.md): the agent can combine the supplied lookups differently, but cannot revise how the index was built.

## Extractable Value

1. **Look for a constraint before looking for the case.** Start with a known participant or event. Read enough to discover a discriminating detail such as a date, then search from the other participant’s side and check the candidate against the chronology. This gives investigators a way to use an indirect match without treating the association itself as evidence that the cases belong together. [quick-win]
2. **Test what stored links add while keeping reasoning available.** On Claude LoCoMo multi-hop questions (§5.4), adding tags to direct episode lookup helped without reasoning. Adding reasoning helped both tagged variants. The paper does not report direct episode lookup with reasoning as the corresponding control. That missing comparison matters before investing in link upkeep. [experiment]
3. **Reserve a turn for evidence that changes the search.** In the same graph setup, raising the turn limit improved judged multi-hop accuracy more consistently than allowing more parallel calls per turn (Appendix D.6). The limits vary total possible calls too, so this suggests a budget experiment rather than a fixed allocation rule. [experiment]

## Limitations (our opinion)

The paper tests conversational recall, not recognition of a common mechanism in differently worded investigations. It excludes adversarial LoCoMo questions and reports four LongMemEval-S categories. As the [LongMemEval analysis](./longmemeval-benchmarking-chat-assistants-long-term-memory.ingest.md) makes clear, updating an answer and abstaining when support is missing are separate demands. A static graph and these results cannot establish whether maintaining links prevents stale or misleading matches. Nor do fewer tokens imply faster answers: Table 3 gives 586.11 seconds per sample for MRAgent versus 533.29 for Mem0, including construction and retrieval.

Appendix C’s tree example gives each successful reader an explicit next direction. It does not test recognition of ambiguous clues. Its passive error lower bound also becomes zero at two reads, so the displayed argument does not establish strict separation for every budget claimed.

## Recommended Next Action

Draft a paired retrieval test for [A context-operation interface bounds the projections its policy can realize](../theory/context-operation-interface-bounds-context-policy.md): give the same model the same case texts, indirect starting clues, adaptive search and read budget, with maintained relation labels visible in only one condition. Score finding the earlier case separately from correctly explaining whether it applies.
