---
description: Treating every outbound link as a dependency and comparing git timestamps gives make-like staleness flags without new annotation; navigation-only links cause cheap false positives, and staleness with no link to trace it is the false-negative risk.
type: types/note.md
traits: [title-as-claim]
tags: [kb-maintenance, observability, curation]
---

# A note's outbound links are a cheap over-approximation of its dependencies

A proposal can keep recommending a step after the procedure it cites has adopted it. Commonplace already checks whether review inputs have changed. For a [type-conformance review](../reference/adr/038-type-conformance-reviews-use-the-type-spec-as-the-gate.md), the type specification is the criterion, and the [review result](../reference/adr/127-review-runs-as-workflows-over-result-files.md) records the inputs used. An ordinary citation carries no equivalent record of which passage its author relied on. A change to the cited file gives the maintainer a reason to check whether the proposal still applies.

## The make analogy

`make` solves a structurally similar problem: source files change, and downstream targets need rebuilding. It tracks dependencies between files and compares timestamps. If a source is newer than its target, the target is rebuilt.

A KB note that links to another file is making a claim about that file's state. If the target changes, the claim may be stale. Not every link is such a claim, so treating every outbound link as a dependency over-approximates the note's real dependencies. The over-approximation is cheap: the links already exist, git provides the timestamps, and no new annotation is needed.

## Mechanism

1. Walk the link graph to extract each note's outbound links.
2. For each link target, compare the note's last-modified time (git log) against the target's last-modified time.
3. If any target is newer than the note, flag the note for review.

The "rebuild" is not automatic rewriting — it's a review prompt. A human or agent checks whether the change to the target invalidates what the note says about it. This is analogous to `make` invoking a recipe, except the recipe is "re-read and decide."

## False positives and filtering

Not every change to a target invalidates the linking note. A typo fix in the cited procedure can leave every recommendation about it intact. This is the same tradeoff `make` accepts — it rebuilds targets that may not need rebuilding because the cost of a redundant rebuild is lower than the cost of a missed one.

For a KB, the cost of a false positive is "agent re-reads a note unnecessarily." That's cheap. A false negative can leave an apparently complete navigation artifact suppressing fallback discovery — the problem [indexes lower recall when they suppress retrieval that would find more](./indexes-lower-recall-when-they-suppress-retrieval-that-would-find-more.md) identifies.

Possible filters to reduce noise:
- Only flag notes whose targets changed substantively (exclude commits that only touch whitespace or frontmatter).
- Prioritize links whose accompanying claims depend on the target's current design state over links used only for navigation.
- Weight by note centrality — high-centrality stale notes are higher priority.

## Scope

This works for intra-KB links where both files are in git. It does not cover external references (URLs, API docs) — those need a different mechanism (periodic link checking, `last-checked` fields as [related-systems reviews](../agent-memory-systems/README.md) already use).

## Relationship to existing staleness work

The KB already has staleness concepts:
- [Indexes lower recall when they suppress retrieval that would find more](./indexes-lower-recall-when-they-suppress-retrieval-that-would-find-more.md) identifies the fallback-suppression failure that makes some stale navigation dangerous.
- [Quality signals for KB evaluation](./quality-signals-for-kb-evaluation.md) proposes note-age-vs-connection-count as a staleness proxy.
- Related-system reviews use `last-checked` for external sources.

This note adds a dependency-aware mechanism that is more precise than age-based heuristics: a note modified yesterday can be stale if its target was modified today.

## What would defeat this claim?

If most staleness comes from notes whose claims drift due to accumulated context changes across many files (rather than specific target changes), then pairwise timestamp comparison would miss the important cases. The mechanism assumes staleness is traceable to specific linked targets. [High-explanatory-reach revisions](./explanatory-reach-signals-maintenance-risk-not-retrieval-value.md) are the specific mechanism that produces this failure mode — revising a foundational principle may touch few files directly while silently invalidating downstream reasoning across many notes.

---

Relevant Notes:

- [Indexes lower recall when they suppress retrieval that would find more](./indexes-lower-recall-when-they-suppress-retrieval-that-would-find-more.md) — grounds: the fallback-suppression risk that motivates detection
- [quality signals for KB evaluation](./quality-signals-for-kb-evaluation.md) — extends: adds dependency-aware detection alongside age-based heuristics
- [mechanistic constraints make Popperian KB recommendations actionable](./mechanistic-constraints-make-popperian-kb-recommendations-actionable.md) — grounds: its proposal-pruning pattern supplies a use case for this detection
- [traversal improves the graph](./traversal-improvements-should-be-deferred-via-logging-to-avoid-mid.md) — mechanism: traversal is when staleness gets noticed today; this note proposes detecting it before traversal
