---
description: "Roberts defines relevance by the question under discussion, distinguishing partial answers from moves that advance an inquiry through another question."
source: https://doi.org/10.3765/sp.5.6
captured: "2026-12-09"
capture: pdftotext
capture_scope: full-source
doi: "10.3765/sp.5.6"
genre: scientific-paper
snapshot_sha256: e868004737bbdda4959fba7e210c419a1fc3c0cff304481cfcd12d076b3bcfd8
ingested: "2026-12-09"
occasion: "What vocabulary should the workshop use for how responses handle the asked question and an adjacent question?"
type: types/ingest-report.md
domains: [question under discussion, formal pragmatics, partial answerhood, prosodic focus]
---

# Ingest: Information structure in discourse

## Classification

This [theoretical linguistics paper](https://doi.org/10.3765/sp.5.6), published in *Semantics & Pragmatics* in 2012, gives formal definitions and compares their consequences for English examples with rival analyses. It is not a controlled study.
Author: Craige Roberts, professor of linguistics at The Ohio State University.

## Summary

Roberts models discourse as a shared inquiry organized around questions that participants have accepted but not yet resolved. A question presents alternatives. A partial answer settles the truth or falsity of at least one of them given the shared assumptions; a complete answer settles them all. An assertion is relevant if it contributes at least a partial answer to the immediate question under discussion. A new question is relevant if it advances a strategy for answering that question. The immediate question can be implicit. Roberts argues that English prosodic focus constrains which question an utterance can address without always identifying it on its own. She applies this account to cases where changing the emphasis seems to change what an operator such as *only* ranges over.

## Contribution assessment (our opinion)

Explaining how context affects interpretation without assigning every effect to word meaning is an important problem for pragmatics. The paper's likely contribution is the integration of existing accounts of questions, shared assumptions, and focus into a model that makes explicit predictions about which moves fit an inquiry. Its examples in which the contextual range of *only* diverges from the alternatives suggested by accent give a concrete reason to reject a rule that fixes that range by accent alone. They do not establish that Roberts's full account is preferable to other pragmatic accounts. That limits the case for the proposed explanation, not the force of the counterexamples to the narrower rule.

## Quotes

> A move m is Relevant to the question under discussion q, i.e., to last(QUD(m)), iff m either introduces a partial answer to q (m is an assertion) or is part of a strategy to answer q (m is a question).
> --- `kb/sources/.snapshots/roberts-information-structure.md:886-888` @ `sha256:e868004737bbdda4959fba7e210c419a1fc3c0cff304481cfcd12d076b3bcfd8`

## Connections Found

Roberts provides a conversational test for whether pursuing another question advances the original inquiry. The [local-intent note](../theory/intent-controls-choices-by-distinguishing-live-alternatives.md) gives a parallel test for a different job: an intent controls a choice if it changes the options, their priority, or when to stop. Narrowing possible answers does not by itself determine which inquiry to pursue first. [ADR 142](../reference/adr/142-questions-are-first-class-objects-in-kb-theory-questions.md) provides a durable home for a recurring problem and its competing or partial answers. That artifact is not Roberts's transient stack of accepted, unresolved questions in a conversation.

## Extractable Value

1. **Distinguish an answer, a supporting question, and a question shift.** For workshop review, call a move an *answer* if it settles something the asked question leaves open; label it *partial* or *complete* by what remains unsettled. Call the adjacent question a *supporting question* if resolving it advances the asked question under stated assumptions; otherwise, addressing it instead is a *question shift*, even if both questions concern the same topic. These are proposed workshop labels, not Roberts's taxonomy. A response can answer the asked question and then shift; judge the moves separately. [quick-win]
2. **State the premise that makes an adjacent question useful.** In §1.2, learning that John is allergic to clams rules out clams as something he will eat, given that he avoids foods he is allergic to. Learning that he is not allergic does not show that he will eat them. The case suggests a check for handoffs: say what each result would settle and what it would leave open rather than treating a promising question as a guaranteed route to an answer. [quick-win]

## Limitations (our opinion)

The formal model mostly treats shared assumptions as accumulating and idealizes discourse as a single active line of inquiry. It is less informative when participants dispute the current question or want to change it. An implicit bridging question can explain an apparent detour, as in the clam example, but without independent evidence that participants had reason to infer it, a reviewer could invent a bridge after the fact. The English focus analysis relies on worked examples and judgments, and some contour analyses are explicitly provisional. It does not show that headings or typographic emphasis signal a question in the same way, or that the proposed labels improve review of agent responses.

## Recommended Next Action

Pilot an answer / supporting question / question shift rubric in the workshop's response-review notes, requiring reviewers to identify what the answer settles or what premise links the supporting question to the asked question.
