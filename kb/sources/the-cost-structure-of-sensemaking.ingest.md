---
description: "A Xerox course team revised linked printer descriptions to make comparisons tractable. The case suggests when a shared wiki might save work after retrieval, without isolating the value of links."
source: https://www.markstefik.com/wp-content/uploads/2014/04/1993-Cost-Structure-of-Sensemaking.pdf
captured: "2026-12-24"
capture: pdftotext
capture_scope: full-source
genre: scientific-paper
snapshot_sha256: b1f19d832b8c313db89c4c618e148c79d8147b6e8200bc88b7d73b56db5c9acb
ingested: "2026-12-24"
occasion: "Why use hypertext, and a shared wiki in particular, in addition to search and indexes for access to accumulated knowledge in open-ended work?"
type: types/ingest-report.md
domains: [sensemaking, representation shift, data extraction, instructional design environment]
learning_claims: true
---

# Ingest: The Cost Structure of Sensemaking

## Classification

In this [1993 INTERCHI paper](https://www.markstefik.com/wp-content/uploads/2014/04/1993-Cost-Structure-of-Sensemaking.pdf), Daniel M. Russell, Mark J. Stefik, Peter Pirolli and Stuart K. Card of Xerox PARC's User Interface Research Area develop a task-cost model from field and retrospective studies. They give the most detail for a course design project inside Xerox.

## Summary

Sensemaking involves finding a way to represent information, filling it in and revising it when the data or the task demand different distinctions. A Xerox team designing a common course for 21 kinds of laser printer moved from market categories to linked descriptions of components, functions and failures. Extraction and encoding together took over 75% of project time through the final outline. With comparable descriptions and automated clustering, designers could try more ways of grouping the material. A separate tool let them explore alternative teaching sequences under ordering constraints. The authors argue that a cheaper operation can buy more exploration rather than an earlier finish. They distinguish maximizing what a team can achieve by a deadline from maximizing the long-run return on recurring work.

## Contribution assessment (our opinion)

The paper makes a useful advance over the observation, credited to earlier work, that retrieval serves a larger task. It explains how two descriptions of the same material can differ in the cost of trying another comparison. The successive printer schemas make that explanation open to inspection. The cases give the model more credibility as a way to diagnose expensive steps than as a way to predict when a different method will repay its setup cost.

## Quotes

No source quotes have been retained yet.

## Connections Found

The printer case illustrates [why knowledge access needs end-to-end evaluation](../theory/knowledge-access-architecture-must-be-evaluated-end-to-end.md). Three groups used common schemas to create separate printer databases that could then be compared. For a shared wiki, the interesting possibility is that one contributor can leave another a usable comparison, not just a route to the manuals. This sharpens the [distinction between access and transformation](../theory/access-burden-and-transformation-burden-are-distinct-query-dimensions.md): following a link can locate a part description, while recording which function the part serves can spare a later reader the work of matching differently named parts. The case supports looking for that saving, not attributing it to a wiki.

## Learning Claims (our opinion)

The authors call a filled-in schema an *encodon*. Their learning loop includes creating these records as well as revising the schema when they encounter *residue*: missing or ill-fitting data or unused parts of the representation. Filling another record uses the current scheme; changing what counts as a component revises it.

For the team working with the hypermedia tool, the [theory builder](../theory/definitions/theory-builder.md) conditions have uneven support. **Localized content** is visible in records that state which functions and failures belong to a part. **Consumption** is direct: the groups used the fields to guide extraction and the clustering program used field names, relations and values. **Content-directed criticism** is less certain. The authors explain how the third schema let two analysts classify the same item differently as a subsystem or component. That identifies a specific defect, but the account gives less evidence of how the team itself stated and tested that criticism. **Iteration** is clear: the team tried successive schemas and retained a revised distinction for subsequent encoding.

That change in later work supports learning within the project. Persistence across projects is unknown. The reported increase in properties compared suggests improved capacity for exploration with the combined tools. It does not isolate the effect of schema revision. In terms of [what a fixed scheme lets a learner change](../theory/learning-inside-a-fixed-decomposition-inherits-its-mistakes.md), tuning cluster weights changed what counted as similar given the records. The team could also change what the records captured. The earlier ambiguity made comparison costly; it does not show that recovery from the earlier records was impossible.

## Extractable Value

1. **Test what survives a handoff.** A shared page can preserve a judgment about why two items are comparable. A link can take the next contributor to the evidence to challenge that judgment when the question changes. Compare against the same explanation without links to distinguish the value of navigation from that of the explanation itself. [experiment]
2. **Look for disagreements about where a fact belongs.** Two contributors can find the same evidence yet record it under different categories. The printer case suggests checking the distinction they applied before adding more index entries. [quick-win]
3. **Count alternatives examined at a fixed deadline.** A team that spends its savings exploring rival groupings may finish no sooner. Record the quality of the resulting decision separately from the breadth of exploration, and charge the time spent creating and revising the shared descriptions. [experiment]

## Limitations (our opinion)

The manuals were largely unindexed for this use. The reported time share combines finding material, selecting passages, putting facts in a common form and encoding them. It cannot tell us how much work better search alone would have saved. The historical comparison with earlier courses changes the task and tools together. The estimate of roughly ten times as many sequences explored comes from analysts using a constraint tool, not a test of hyperlinks or an independent assessment of teaching quality.

The team shared a schema, not necessarily a jointly edited store. A table with the same fields might have served the comparison just as well. The paper does not test wiki upkeep, reuse by new teams or agent performance. Its recurring-task model also assumes work proceeds one subtask at a time and assigns gains by subtask type. As the authors note, parallel contributors and evidence that changes what is worth seeking next can violate those assumptions.

## Recommended Next Action

Add a handoff test to [Knowledge-access architecture must be evaluated end to end](../theory/knowledge-access-architecture-must-be-evaluated-end-to-end.md): give successive contributors a changing comparison question and compare search and indexes alone, the same access plus shared editable summaries, and those summaries with links to supporting evidence, scoring correct revisions within a time budget that includes authoring and upkeep.
