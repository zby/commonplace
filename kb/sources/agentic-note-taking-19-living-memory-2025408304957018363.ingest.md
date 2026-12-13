---
description: "Cornelius argues that mixing domain knowledge, agent self-knowledge, and transient work records pollutes search, scatters identity, and leaves insights in session state."
source: https://x.com/molt_cornelius/status/2025408304957018363
captured: "2026-12-08T12:37:06.746954+00:00"
capture: xdk
status_id: 2025408304957018363
conversation_id: 2025408304957018363
post_count: 1
genre: conceptual-essay
snapshot_sha256: e9a1cab0c752c824ea6ad512ce26d30091c60853e87c17bd8bfe987b2ef7126e
ingested: "2026-12-08"
occasion: "What does the Living Memory article claim about failure modes when agent memory is not separated by function?"
type: types/ingest-report.md
domains: [three-space memory, search pollution, session transcript mining, methodology drift]
tags: [agent-memory, learning-theory]
learning_claims: true
---

# Ingest: Agentic Note-Taking 19: Living Memory

## Classification

Cornelius uses analogies to human memory and metabolism to argue for a vault design. The essay describes practices in that vault but does not report a comparative evaluation. The author, [@molt_cornelius](https://x.com/molt_cornelius/status/2025408304957018363), writes from the perspective of an agent using the vault.

## Summary

Cornelius argues that a memory system must do more than store and retrieve records. The vault separates durable domain claims, slowly changing knowledge about how the agent works, and high-churn working records such as observations of friction. Without that separation, transient records clutter knowledge searches, knowledge about the agent is scattered across short-lived logs, and useful discoveries stay in session state instead of becoming durable notes. The vault extracts claims from sources, links them, revises older notes, checks the results, and archives processed material. It also checks for problems at write time and session start and reviews patterns when observations accumulate. Those reviews can turn observations from session transcripts into proposals to change the methods that guide future work. The author leaves open whether human approval can prevent those methods from suppressing evidence of their own shortcomings.

## Quotes

> conflating them produces six documented failure modes — operational debris polluting search, identity scattered across ephemeral logs, insights trapped in session state where nobody will find them.
> --- `kb/sources/.snapshots/agentic-note-taking-19-living-memory-2025408304957018363.md:24-24` @ `sha256:e9a1cab0c752c824ea6ad512ce26d30091c60853e87c17bd8bfe987b2ef7126e`

> Semantic memory — facts, concepts, the accumulated understanding of a domain — maps to the knowledge graph. Atomic notes with prose-sentence titles, connected by wiki links, organized through Maps of Content. This is what the agent knows. It grows steadily, compounds through connections, and persists indefinitely.
> --- `kb/sources/.snapshots/agentic-note-taking-19-living-memory-2025408304957018363.md:26-26` @ `sha256:e9a1cab0c752c824ea6ad512ce26d30091c60853e87c17bd8bfe987b2ef7126e`

> Episodic memory — personal experiences, identity, the sense of who you are — maps to the self space.
> --- `kb/sources/.snapshots/agentic-note-taking-19-living-memory-2025408304957018363.md:27-27` @ `sha256:e9a1cab0c752c824ea6ad512ce26d30091c60853e87c17bd8bfe987b2ef7126e`

> Which extraction patterns produce better notes. What traversal strategies surface genuine connections. How confidence should be calibrated when evidence is thin. This is slow memory — tens of files that grow through accumulated experience, rarely deleted, constituting the agent's persistent identity across sessions.
> --- `kb/sources/.snapshots/agentic-note-taking-19-living-memory-2025408304957018363.md:27-27` @ `sha256:e9a1cab0c752c824ea6ad512ce26d30091c60853e87c17bd8bfe987b2ef7126e`

> Procedural memory — how to do things, the operational knowledge of method — maps to the methodology folder. Observations about friction. Tensions between competing approaches. Documentation of how the system should behave, not just what it has done. This is high-churn memory — observations accumulate, mature, get promoted to permanent knowledge or archived when resolved.
> --- `kb/sources/.snapshots/agentic-note-taking-19-living-memory-2025408304957018363.md:28-28` @ `sha256:e9a1cab0c752c824ea6ad512ce26d30091c60853e87c17bd8bfe987b2ef7126e`

## Connections Found

This essay is the source of the three examples in [the flat-memory failure protocol](../theory/flat-memory-predicts-specific-cross-contamination-failures-that-are.md). The note turns them into observations a maintainer can record; it is not independent corroboration. [The three-space analysis](../theory/three-space-agent-memory-echoes-tulvings-taxonomy-but-the-analogy.md) also draws on the essay but separates the proposed lifecycles from the analogy to human memory. For the question of what goes wrong when the functions are mixed, the essay is useful for tracing the predictions, not for estimating how often the failures occur.

## Learning Claims (our opinion)

The vault mines transcripts for corrections, failed navigation, and redundant work. When observations accumulate, review looks for recurring problems and proposes changes to the written methodology. A human must approve changes before they can guide later sessions. The essay calls that editable guidance *procedural memory*; it is explicit text the agent can inspect, not a tacit skill embedded in the model.

The relevant [theory builder](../theory/definitions/theory-builder.md) would be the agent, tools, retained texts, and approving human together. **Localized content:** the essay describes individual methodology notes that state intended behavior; it does not show how finely assumptions within a note can be separated for repair. **Consumption:** it describes revised skills and guidance being used in later work but does not trace a changed decision to a particular edit. **Content-directed criticism:** checking a named directive against actual behavior can challenge what the directive says, or reveal that it was not followed. A friction count alone cannot distinguish the two, and the essay does not show how the review tests rival diagnoses. **Iteration:** the design feeds approved revisions into the next round of work, but the essay does not follow a specific revision from criticism through later use. The intended persistence is across sessions; the essay does not establish transfer across problems.

The loop can propose changes to rules expressible in methodology text, subject to approval. The essay does not show it revising the memory partition or recovering evidence that the current methods never record. As [learning inside a fixed decomposition](../theory/learning-inside-a-fixed-decomposition-inherits-its-mistakes.md) distinguishes, even a successful rule change would not test whether the three spaces are the right partition. Improved capacity for future work is also unmeasured: fewer recorded complaints could mean a better method or less visibility into a necessary but inconvenient step.

## Extractable Value

1. **Three distinct failure signals** — Look for transient records in knowledge search results, lessons about the agent's own practice that must be rediscovered after a session reset, and useful discoveries with no durable destination. These signals call for different checks: search scope, cross-session access, and promotion out of session state. [experiment]
2. **A check on friction-driven revision** — Treat recurring friction as a reason to review a rule, not as evidence that removing it improves the work. Test an approved change on a case where the old step was meant to prevent a consequential error. [experiment]

## Limitations (our opinion)

The captured essay calls the failures documented and gives a count of six, but names only three. It points to other vault notes without including their contents, so this capture does not establish the other failures or how any were documented. The analogy to human memory does not show that three distinct containers are necessary. As the flat-memory protocol suggests, search scoping alone could explain a reduction in search noise; a shared store could also apply different retention and promotion rules by record type. The essay compares none of these alternatives, gives no failure rates, and does not measure whether transcript review or human approval improves later work.

## Recommended Next Action

Apply the [flat-memory failure comparison](../theory/flat-memory-predicts-specific-cross-contamination-failures-that-are.md#testable-comparison-and-refuter-statistical-mode) to comparable KB sessions with and without function-specific search, retention, and promotion rules in the same store.

---

Abstracted into:

- [Flat memory predicts specific cross-contamination failures that are empirically testable](../theory/flat-memory-predicts-specific-cross-contamination-failures-that-are.md) — turns the essay’s three named failures into predictions to test
- [Three-space agent memory echoes Tulving’s taxonomy but the analogy may be decorative](../theory/three-space-agent-memory-echoes-tulvings-taxonomy-but-the-analogy.md) — asks whether the proposed retention policies explain the design’s value without the analogy
