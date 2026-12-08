---
description: "Curated head for the curation tag — keeping indexes, tag heads, and the note set usable as the KB grows: index recall, quality scores, staleness signals, retirement, and hygiene operations"
type: types/tag-readme.md
---

# curation

How the KB's indexes, tag heads, and body of notes stay usable as it grows: what a complete index can and cannot do, how to rank and prune notes, how to spot stale ones, and how periodic hygiene gets triggered. On the index side, the establishing notes are [how tag heads compare to Maps of Content](../notes/how-tag-heads-compare-to-maps-of-content.md) and [indexes lower recall when they suppress retrieval that would find more](../theory/indexes-lower-recall-when-they-suppress-retrieval-that-would-find-more.md). The audit procedure is [maintain curated indexes](../instructions/maintain-curated-indexes.md). Whether an individual note's content is correct belongs to [review-system](./review-system-README.md) and [claims-and-grounding](./claims-and-grounding-README.md); curation is about the collection and its navigation. A child of [kb-maintenance](./kb-maintenance-README.md).

## Indexes and tag heads

- [A retrieval miss is a local reflective-path failure](../theory/a-retrieval-miss-is-a-local-reflective-path-failure.md) — unchecked completeness claims can suppress a needed search; historical enforced membership and repaired retrieval recipes restored the missing path (Commonplace now keeps heads selective and separates canonical enumeration under ADR 140/141)
- [How tag heads compare to Maps of Content](../notes/how-tag-heads-compare-to-maps-of-content.md) — compares tag-first curated heads with MOC-first augmented maps and the two-layer split they converge on
- [Indexes lower recall when they suppress retrieval that would find more](../theory/indexes-lower-recall-when-they-suppress-retrieval-that-would-find-more.md) — why a completeness claim must be enforced or omitted
- [Index completeness does not determine editorial orientation](../theory/a-complete-member-list-does-not-tell-a-reader-what-to-open-first.md) — a complete listing gives membership, not grouping, role phrases, or reading order
- [Keyword tags without heads](../reference/proposals/keyword-tags-without-heads.md) — proposal for a weaker search-only tag with no head; set aside by ADR 089 until a need shows
- [Tag maintenance and derived browsing](../reference/proposals/tag-maintenance-and-derived-browsing.md) — proposal to test temporary topic groupings and reviewed tag suggestions before changing the canonical tag structure

## Ranking and staleness signals

- [Link strength follows position and prose](../theory/link-strength-is-encoded-in-position-and-prose.md) — weighted links support note ranking and graph-health signals
- [Quality signals for KB evaluation](../theory/quality-signals-for-kb-evaluation.md) — graph-topology, content-proxy, and LLM-hybrid signals combined into a weak composite oracle
- [Ranking link candidates under a fixed inspection budget](../reference/proposals/ranking-link-candidates-under-a-fixed-inspection-budget.md) — proposes comparing relevance with prior citations when choosing which candidates to read.
- [A note's outbound links are a cheap over-approximation of its dependencies](../theory/outbound-links-over-approximate-note-dependencies.md) — existing links plus timestamps flag possibly stale notes without new annotation

## Growth and retirement

- [How do we value notes?](../theory/questions/how-do-we-value-notes.md) — standing query on selecting which notes earn retention and maintenance cost as autonomous production grows and models upgrade
- [How do we fight bloat in agent-produced systems?](../theory/questions/how-do-we-fight-bloat-in-agent-produced-systems.md) — standing query on controlling code, prose, and structural bloat where software anti-bloat advice falls short
- [Maintenance capacity must match harmful-artifact inflow](../theory/maintenance-capacity-must-match-harmful-artifact-inflow.md) — quality holds only while prevention, detection, and repair keep pace with risk-weighted inflow
- [Cheap adoption and weak retirement accumulate cost](../theory/cheap-adoption-and-weak-retirement-accumulate-cost.md) — cheap structural additions become debt when retiring them lacks an equally operative path

## Hygiene operations

- [Periodic KB hygiene should be externally triggered, not embedded in routing](../theory/periodic-kb-hygiene-should-be-externally-triggered-not-embedded-in.md) — audits run on an external trigger, not from always-loaded routing docs
- [Traversal improvements should be deferred via logging to avoid mid-task context switching](../theory/traversal-improvements-should-be-deferred-via-logging-to-avoid-mid.md) — log an improvement noticed while reading and fix it in a separate pass
- [Periodic connect-report mining](../reference/proposals/periodic-connect-report-mining.md) — proposal to mine connect reports on a schedule, automating the triage step from noticed connection to candidate

## Related Tags

- [kb-maintenance](./kb-maintenance-README.md) — the parent: curation is the collection-level half of keeping the KB healthy
- [review-system](./review-system-README.md) — sibling: LLM review of individual notes
- [claims-and-grounding](./claims-and-grounding-README.md) — sibling: whether a note's claims hold and are supported
- [document-system](./document-system-README.md) — the tag-README type and validation of tag heads
- [observability](./observability-README.md) — shares the staleness and quality-signal notes
- [links](./links-README.md) — the link graph that staleness detection and quality signals read
