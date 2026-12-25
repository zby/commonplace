---
description: "Sensecape users revisited more material than users of integrated chat and a linked canvas. The study offers a non-wiki comparison for handoff tests, not evidence of shared revision."
source: https://arxiv.org/abs/2305.11483
captured: "2026-12-25"
capture: pdftotext
capture_scope: full-source
doi: "10.1145/3586183.3606756"
genre: scientific-paper
snapshot_sha256: 9565e9e0d19cd488a6f84146f96691e4ae0eb9337c65e4e3bd87ea6ce0217ab2
ingested: "2026-12-25"
occasion: "What does a shared editable wiki add to search, linked records and other ways of organizing open-ended knowledge work across investigators?"
type: types/ingest-report.md
domains: [Sensecape, exploratory search, semantic zoom, multilevel sensemaking]
learning_claims: true
---

# Ingest: Sensecape: Enabling Multilevel Exploration and Sensemaking with Large Language Models

## Classification

In this [UIST 2023 paper](https://arxiv.org/abs/2305.11483), Sangho Suh, Bryan Min, Srishti Palani and Haijun Xia of UC San Diego describe the interface they built and evaluate it through a counterbalanced within-subject study, usage logs and interviews.

## Summary

Sensecape lets a user turn part of an LLM answer into a node, explore it on a separate canvas and return to an overview of related canvases. Zooming out can replace full answers with summaries or keywords. Twelve participants each spent 20 minutes per topic preparing for two hypothetical talks. The comparison interface already combined chat with a canvas where users could extract, group and link text. With Sensecape’s combination of on-canvas prompting, generated questions and subtopics, zoom and hierarchy, participants recorded more distinct domain terms on average (68.3 versus 22.8), built more levels (4.3 versus 2.6) and revisited earlier material more often (12.8 versus 0.7). The authors found no statistically significant differences in prompt, node or connection counts. Nine participants preferred Sensecape for exploring a topic in depth, but preferences for getting a broad overview were split.

## Contribution assessment (our opinion)

The paper tackles a practical problem: following one promising lead can leave the alternatives buried in a long exchange. Its strongest advance over the integrated baseline is showing that users return to earlier material much more often even when both tools make it easy to save and connect excerpts. This makes the design worth studying beyond chat. The stronger claim that users understand more is less persuasive: the interface itself can supply both the vocabulary and the hierarchy used to judge progress.

## Quotes

No source quotes have been retained yet.

## Connections Found

Sensecape supplies a non-wiki comparison for the handoff test proposed in [The Cost Structure of Sensemaking](./the-cost-structure-of-sensemaking.ingest.md). The Xerox team used common descriptions to compare printers. Sensecape shows how one investigator can leave a map of topics and the details behind each branch without writing a shared account. A successor might use that map to resume exploration. Whether the successor can also correct a conclusion for the next investigator is a separate question. Participants imagined such collaborative uses, but the prototype did not support joint exploration (§§5.4, 6.2.3).

## Learning Claims (our opinion)

The authors suggest that linking new material to prior knowledge helps people integrate it into existing mental schemas. For the participant working with Sensecape, the [theory builder](../theory/definitions/theory-builder.md) conditions have uneven support. **Localized content** is visible in nodes containing explanations, though a topic label alone states no claim. **Consumption** is observable: participants extracted passages and used them to direct follow-up exploration (§5.3.2). **Content-directed criticism** is not established by returning to a node or moving it. **Iteration** remains unshown because the paper does not trace a criticism through to a correction used in a later inquiry.

The follow-ups support learning in a limited sense: material kept on the canvas shaped subsequent action within the session. The study does not show persistence across tasks or improved ability to answer a new question. Users could revise the topic grouping, but their use of the supplied hierarchy does not establish that it was preferable to other ways of showing relationships.

## Extractable Value

1. **Separate inheriting a map from maintaining a common answer.** Give successors the same searchable evidence, linked records and topic overview. Vary whether corrections go into separate linked records or into the common account that the next investigator receives. This tests a possible benefit of shared editing beyond navigation. [experiment]
2. **Distinguish returning from correcting.** The study excluded simple canvas switches from revisits, yet even a deliberate return could mean rereading rather than checking a claim. In a handoff, track whether a later investigator uses the corrected claim, not just whether they reopen the record. [quick-win]

## Limitations (our opinion)

The [experimental contrast](../theory/an-experiment-identifies-only-the-contrast-it-actually-runs.md) tests the whole interface, not hierarchy alone. Generated subtopics can add glossary terms without the user investigating them. Sensecape’s depth measure counts levels both within and between canvases, whereas the baseline has only the concept map. The authors deliberately omitted fact-checking aids (§6.2.7), and no independent test assessed the accuracy of the resulting accounts. Two short individual tasks cannot establish whether the extra navigation effort some users reported diminishes with practice or whether anyone else can reuse the structure.

## Recommended Next Action

Extend the handoff test proposed in [The Cost Structure of Sensemaking](./the-cost-structure-of-sensemaking.ingest.md) with a three-investigator trial: give the second investigator contrary evidence and compare whether the third reaches the corrected conclusion when the second can amend the shared account versus append a linked correction, holding search, the topic map and total work time fixed.
