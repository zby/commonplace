---
description: "Aquanet users grouped items without naming relations. VIKI made inferred groups selectable. For Commonplace, these cases separate preserving a comparison from helping another investigator recover it."
source: https://www.ics.uci.edu/~corps/phaseii/ShipmanMarshall-FormalityConsideredHarmful-JCSCW.pdf
captured: "2026-12-25"
capture: pdftotext
capture_scope: full-source
genre: scientific-paper
snapshot_sha256: f755be8011d879c80d25a2adfae985f65a937b7d6dbf4719b48cba77a7a3adcd
ingested: "2026-12-25"
occasion: "Can investigators preserve a useful resemblance before they know how to generalize it, and how might a later investigator find and use it?"
type: types/ingest-report.md
domains: [spatial hypertext, incremental formalization, Aquanet, VIKI]
tags: [type-system, document-system, links]
learning_claims: true
---

# Ingest: Formality Considered Harmful (Shipman and Marshall, 1999)

## Classification

This [CSCW journal paper](https://www.ics.uci.edu/~corps/phaseii/ShipmanMarshall-FormalityConsideredHarmful-JCSCW.pdf) synthesizes design and field experience with earlier studies rather than reporting a new controlled trial. Frank M. Shipman III and Catherine C. Marshall helped develop several of the systems discussed, including VIKI.

## Summary

Shipman and Marshall ask what users must make explicit for a computer to help them. Their sense of formalization includes naming a card or typing a link, not just writing machine-interpretable rules. Across hypermedia, design rationale, knowledge-based systems and groupware, they distinguish the effort of encoding a decision from the difficulty of articulating tacit practice, committing before a task is understood or agreeing on a structure across tasks and people. A scheme that describes a discussion after the fact can still interrupt participants asked to produce it as they speak. The authors recommend identifying essential structure with users, reserving extra requirements for services that need them, supporting gradual restructuring and offering training or facilitation. Systems can also suggest relations for review or use inferred groups temporarily when mistakes are visible and cheap to undo.

## Contribution assessment (our opinion)

The paper makes a persuasive case against diagnosing every unused feature as a training problem. Aquanet users expressed relationships through layout even when the schema could represent them. That observation matters for collaborative tools because designers might otherwise respond by adding more categories. The strongest contribution appears to be the synthesis across systems and the distinction between suggesting a lasting change and acting temporarily on a guess. The cases establish that both designs are feasible, not which yields better work.

## Quotes

No source quotes have been retained yet.

## Connections Found

The paper gives human-use evidence for the [wikiwiki principle](../theory/wikiwiki-principle-lowest-friction-capture-then-progressive-refinement.md) and exposes a gap between capture and discovery. Aquanet users could place items together without declaring what related them (§2.1). VIKI could infer a group from layout and let a reader inspect the selection (§4.4). Neither case shows how a newcomer finds the right workspace. The Virtual Notebook System offers a separate clue: groups agreed on where to look in each other's notebooks while leaving page size and linking practices to individuals (§2.1). A shared route to the material need not prescribe the interpretation of each item.

## Learning Claims (our opinion)

Virtual Notebook users developed templates over time that changed how they entered subsequent material. This supports learning at the workgroup level, with a reported reduction in entry effort but no comparison of later analysis quality. VIKI's inferred selection, by contrast, expires; using it once need not change later behavior.

For users working with the Hyper-Object Substrate (§4.3), the system proposes attributes or relations from textual patterns. **Localized content:** a proposed relation identifies a commitment that mere proximity can leave unstated. **Consumption:** the proposal gives the user a specific choice to review; the paper does not trace a later decision based on an accepted relation. **Criticism:** users can edit or reject it, but the account gives no stated objection testing what a particular relation says. **Iteration:** it does not follow a criticized proposal into a subsequent round. The template history in another system cannot supply that missing evidence. The cases therefore show how a cue might become a claim open to criticism, not that the whole process occurred or improved later investigations.

## Extractable Value

1. **Keep the cases together before naming the resemblance.** Aquanet shows that people can record a grouping without a typed relation. A Commonplace analogue worth testing is a short comparison listing the cases together under the question that brought them to mind. The question gives another reader a search term without pretending to explain the grouping. [experiment]
2. **Let a reader try a grouping without making it authoritative.** VIKI highlights the inferred selection on repeated clicks. A mistaken selection is visible and leaves no lasting assertion. A retrieval tool could similarly show candidate companions to a known case for inspection without writing links. [experiment]
3. **Check the meaning of early labels, not just their presence.** NoteCards users reversed the direction of explanation links and found that examples could also explain. In argumentation systems, authors disagreed on whether a passage was an issue or an argument. Requiring a category at capture can conceal disagreement behind apparently complete records. [quick-win]

## Limitations (our opinion)

Choosing layout over links does not show that users lacked a generalization; positioning may simply have been easier. Aquanet and VIKI are different systems, not matched conditions testing later recovery. VIKI starts with objects already in view. Even successful recovery need not preserve relevance: the authors report that a survey of machine translation emphasized technical approach, whereas software selection required speed, accuracy, cost and platform despite overlapping sources (§3.4). Neither human authoring costs nor the usefulness of spatial cues can be assumed for agents reading Markdown.

## Recommended Next Action

Run a handoff test of the [wikiwiki principle's text stage](../theory/wikiwiki-principle-lowest-friction-capture-then-progressive-refinement.md): give fresh investigators the same follow-up problem with identical case notes, varying only whether a question-headed list points to the cases together. Check whether they find both cases and identify a consequential similarity or difference without being told the intended comparison.
