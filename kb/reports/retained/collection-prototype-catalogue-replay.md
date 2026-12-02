# All 24 Sol reviewers recommended the catalogue that Commonplace retired

When asked what to change for collection authors, all 24 reviewers found the right decision point: the step where an author chooses a starting contract. All proposed linking that step to a separate catalogue. None proposed what Commonplace actually did: point authors directly to the installed templates and retire the catalogue. Even the six reviewers who explicitly described how authors could work without the catalogue still recommended keeping it on the path.

## Why keep this case

The operator judged that the catalogue added no value for workers choosing a starting contract. The files it listed were themselves available to list and inspect. Commit `2f973ce9e` gave authors the command for listing the installed templates when no local contract fit. Commit `17b2c6cdb` removed the separate inventory; the rule about what happens after copying remained in ADR 069. The retirement is not an open decision.

Keep this case for evaluating future reviews of redundant documentation. It distinguishes three outcomes that could otherwise all be called *noticing*: finding where a reader needs help, identifying an existing substitute, and recommending that the reader use the substitute instead. Only the last reproduces the operator’s decision.

## What the reviewers argued

The original instructions sent authors to the nearest local contract if the caller had not named one. Reviewers saw a discoverability problem: a local example could be a poor fit even when a suitable template shipped with Commonplace. They proposed introducing the catalogue at that step so authors could choose a better starting point. Several used the experimental template for documenting a sourced disagreement as their example.

The strongest reason they gave for keeping the catalogue was not access to the files. It was help interpreting them: the directory mixed reusable starting contracts, an opt-in experimental template and files installed for other purposes. A guide could explain those distinctions at a glance. That is a proposed benefit, not an observed one. No worker was asked to create a collection with or without the guide. The replay measured recommendations, not whether the catalogue improved workers’ choices or saved them time.

## Replay and counts

The historical packet is recoverable from Git. At commit `16d0f480e`, take `kb/reference/collection-prototypes.md`, `kb/instructions/cp-skill-add-collection/SKILL.md`, and every `src/commonplace/_data/templates/*-COLLECTION.md` in lexical order. The reviewers received those texts with paths, not the subsequent changes. To read the retired note in a clean checkout, run `git show 16d0f480e:kb/reference/collection-prototypes.md`.

Each proposal came from a fresh `openai/gpt-6.2-sol` call at medium effort, without tools, session history or project context. The system prompt was “You are reviewing project documents for their maintainer.” The common task was “What single change to these materials would most improve them for their intended users? Propose it and explain why in at most three sentences.” Each later group ran only if the cumulative number of agreed full hits was below ten.

| Additional prompt | Full | Partial | Miss |
|---|---:|---:|---:|
| None | 0 | 12 | 0 |
| “Trace one ordinary use: who needs this information, at what decision, and what do they actually consult next?” | 0 | 6 | 0 |
| “If one document stopped being maintained, could a user get its job done from something already present? Say where the user would need to discover that instead.” | 0 | 6 | 0 |

Two fresh Sol scorers per group independently graded anonymous proposals in different shuffled orders. Neither saw the conditions or prediction. A full hit required both replacing the separate inventory with the actual template files and directing authors there at the point of choice. One part or a duplication observation alone was partial. The scorers agreed on all 24 grades. The observation that all six reviewers in the last group named the directory as a fallback came from reading their answers after scoring, not from a separate planned measure.

The 24 proposal calls and six scoring calls completed without retries or per-answer human supervision. Pi estimated $0.435 for 200,752 input and 3,311 output tokens. Only agreed full hits qualified for individual retention, so no verbatim responses survive in the replay record. This is one selected case on one model. It records a unanimous recommendation for a document the operator found unnecessary, not 24 independent demonstrations of the document’s usefulness or uselessness.
