---
description: "Comparison for knowledge-base design: starting from tags to build curated tag heads versus starting from Maps of Content to add tag-like membership, and the two-layer synthesis both converge on."
type: types/note.md
traits: [has-external-sources]
tags: [kb-maintenance, document-system, curation]
connected: "2026-12-08"
---

# How tag heads compare to Maps of Content

People designing markdown or agent-operated knowledge bases often treat **tags** and **Maps of Content (MOCs)** as rival organizing schemes. Bare tags provide a canonical, machine-queryable membership set without editorial structure. Free-form MOCs — defined by [Nick Milo](../sources/nick-milo-mocs-definition.ingest.md) as "An M—O—C is a cluster of information that maps “things” in context with other “things”." ([Nick Milo](../sources/nick-milo-mocs-definition.ingest.md), verbatim), illustrated by "A digital note with a bunch of links to other notes clustered into groups." ([Nick Milo](../sources/nick-milo-mocs-definition.ingest.md), verbatim) — provide curated orientation without a canonical membership set outside the map itself.

Because each scheme lacks what the other makes easy, both can be extended toward the other. Comparing the two directions — **tags + curated heads** versus **MOCs + membership machinery** — clarifies what they converge on, what stays different, and where a hybrid fits.

## Thesis: starting from tags and adding curated heads

Start with a flat, queryable tag namespace declared on artifacts, then attach one curated head page per tag (*a tag head*).

**What this recreates from MOCs.** A tag head is an ordinary prose-and-links document. It groups links into subthemes, sequences entry points, notes tensions, and explains why destinations matter in context — supplying the editorial orientation that [a complete member list cannot provide alone](../theory/a-complete-member-list-does-not-tell-a-reader-what-to-open-first.md). Like [Niklas Luhmann's keyword registers](../sources/luhmann-archive-schlagwortregister.ingest.md), which explicitly made no claim to list every occurrence of a term and instead named relevant entry points into the collection, a selective tag head guides navigation without pretending to enumerate every member.

**What canonical tag membership adds.** Because membership lives in a uniform slot on the artifacts themselves, tooling can:

- Generate complete, up-to-date membership listings on demand without hand-editing the map.
- Audit editorial picks against actual membership during periodic curation.
- Optionally attach machine-checked coverage contracts when consumers genuinely rely on stopping at the map.

**Worked example (Commonplace).** Commonplace pairs tags with curated heads (`kb/tags/<tag>-README.md`, [tag-readme contract](../types/tag-readme.md)). An earlier design ([ADR 090](../reference/adr/superseded/090-one-completeness-mark-reaches-members-in-one-hop.md)) let a head declare a validator-checked `complete: true` mark authorizing consumers to skip membership sweeps. [ADR 140](../reference/adr/140-tag-heads-are-selective.md) later retired that mark because readers still ran membership lookups anyway while keeping coverage current dragged on curation, leaving selective heads alongside separate generated membership listings by collection ([ADR 141](../reference/adr/141-list-tag-members-by-collection.md)) and periodic audits comparing exact membership against editorial picks ([maintain curated indexes](../instructions/maintain-curated-indexes.md)).

**Unimplemented extensions on the tag-head side.** Even without mandatory completeness marks, canonical membership enables workflows that free-form MOCs cannot build cheaply:

- **Unlinked-member triage queues:** automatically surface artifacts tagged since a head's last edit that are not yet linked on the head, so maintainers periodically decide whether to integrate them without being forced to list every minor note.
- **Role-typed orientation slots:** separate canonical starting points, standing questions, and superseded notes inside the head while keeping the underlying tag membership flat.
- **Intersection heads:** author a curated orientation page for a recurring two-tag intersection (for example, evaluation + reliability) without minting a third tag for every cross-cutting theme.

**Where tag-first still chafes.** Governance has real ceremony: adding a tag requires defining its inclusion boundary and guarding against synonym drift. Assigning a tag also requires writing to the target artifact — awkward for external links, read-only documents, or tentative explorations that have not earned a permanent topic name.

## Antithesis: starting from MOCs and adding tag functionality

Start with free-form Maps of Content — zero namespace ceremony, no edits to target notes, and effortless creation of cross-cutting or disposable sense-making pages — then bolt on tag-like membership and queryability.

**Ways to add tag functionality to MOCs:**

- **Backlinks and typed upward pointers:** treat incoming links from MOCs, or explicit upward fields on notes (such as `moc:` or `up::` properties in graph-note tools), as a derived membership set. Distinguishing *"belongs to topic X"* from *"incidentally mentions topic X"* still requires typing those edges rather than relying on raw backlinks.
- **Embedded live queries inside the MOC:** keep a hand-curated orientation section at the top and pair it with an automatically populated query block (filtering by directory, frontmatter predicate, or link neighborhood) to catch newly added notes before anyone hand-places them.
- **Graph orphan and clustering sweeps:** run periodic audits that flag notes unreachable from any MOC, or use co-citation and lexical similarity to suggest which existing MOC an unlinked note should join.
- **Graduated promotion:** mark exploratory MOCs as personal or provisional until link density justifies formal inclusion criteria.

**Where MOC-first still chafes.** Without a single governed namespace, overlapping synonym MOCs quietly split membership across separate pages. A new artifact can sit outside every MOC without violating any local check, and enforcing collection-wide membership or routing rules is harder when topic boundaries live inside prose links rather than in a uniform metadata slot.

## Synthesis: a shared two-layer architecture with different write boundaries

Both paths converge on the same underlying separation:

1. **An editorial orientation layer** — selective, grouped, and task-aware, answering where to start and how items relate ([a complete member list does not tell a reader what to open first](../theory/a-complete-member-list-does-not-tell-a-reader-what-to-open-first.md)).
2. **A queryable membership layer** — canonical or derived, answering what exists without silently suppressing fallback search when stale ([indexes lower recall when they suppress retrieval that would find more](../theory/indexes-lower-recall-when-they-suppress-retrieval-that-would-find-more.md); [checking retained results trades cost against reliance risk](../theory/checking-retained-results-trades-cost-against-reliance-risk.md)).

What still divides these designs after tooling is added is **where membership is written and who pays the ceremony** — including a third placement that sits between artifact-level tags and map-level links: **locally controlled annotation records keyed to target identity**. In [Gwern's website design](../sources/gwern-design-of-this-website.ingest.md), "Tags can have introductions/discussions of the topic, for cases where the meaning of the tag might not be obvious" ([Gwern](../sources/gwern-design-of-this-website.ingest.md), verbatim), while multi-tag assignments for files and external URLs are "tracked in the same metadata database as the annotations, and can be edited like any other part of the annotation" ([Gwern](../sources/gwern-design-of-this-website.ingest.md), verbatim) — allowing governed enumeration even over read-only URLs or anchor fragments, at the cost of maintaining external target identity when URLs or anchors drift.

| Dimension | Artifact-level tag heads | Annotation-backed tag heads | Augmented MOCs |
|---|---|---|---|
| **Where membership lives** | Uniform metadata slot on each member artifact | Local sidecar or annotation database keyed to target ID/URL | Links on the map (or typed upward pointers) |
| **Namespace hygiene** | Governed inclusion criteria; low synonym drift | Governed inclusion criteria; low synonym drift | Low ceremony; prone to overlapping synonym maps |
| **Target-file writes** | Required to add an artifact to a tag | None required; supports read-only, external, or fragment targets | None required; works over read-only or external targets |
| **Enumeration & auditing** | Cheap, exact, KB-wide | Exact over annotated targets; requires target-identity upkeep | Depends on typed edges, embedded queries, or orphan sweeps |
| **Best fit** | Durable internal topics with stable boundaries | Governed curation spanning external URLs or read-only sources | Exploratory, cross-cutting, or provisional sense-making |

A knowledge base does not need to force one pattern onto every stage of a topic's life. A practical synthesis uses **free-form MOCs (or temporary workshops)** when a cluster is still emerging, cross-cutting, or exploratory, **annotation-backed tags** if governed enumeration must span external or read-only targets, and **artifact-level governed tag heads** once an internal topic's membership boundary stabilizes and readers or agents need reliable enumeration.

## Scope and open questions

- This comparison evaluates structural navigation trade-offs, not cognitive-authoring claims: [Nick Milo's essay](../sources/nick-milo-mocs-definition.ingest.md) claims MOCs extend cognition and generate insights without empirical tests, [the Luhmann Archive note](../sources/luhmann-archive-schlagwortregister.ingest.md) documents only Luhmann's own keyword registers, and [Gwern's design account](../sources/gwern-design-of-this-website.ingest.md) reports one heavily customized personal site rather than a controlled agent-navigation comparison.
- Candidate claims to test or extract into `kb/theory/` later: whether unlinked-member triage queues outperform enforced coverage marks on curation upkeep, when external identity-key maintenance costs outweigh target-write avoidance in annotation-backed tags, and what threshold of recurrence justifies promoting an exploratory MOC into a governed tag.

---

Relevant Notes:

- [A complete member list does not tell a reader what to open first](../theory/a-complete-member-list-does-not-tell-a-reader-what-to-open-first.md) — see-also: why canonical tag membership cannot substitute for editorial grouping and reading order
- [Indexes lower recall when they suppress retrieval that would find more](../theory/indexes-lower-recall-when-they-suppress-retrieval-that-would-find-more.md) — see-also: why selective heads and MOCs stay safe when their partiality is explicit rather than treated as exhaustive
- [Checking retained results trades cost against reliance risk](../theory/checking-retained-results-trades-cost-against-reliance-risk.md) — see-also: when maintaining a checked completeness claim on a head pays off versus relying on canonical lookup
- [Link-following and search impose different metadata requirements](../theory/link-following-and-search-impose-different-metadata-requirements.md) — see-also: explains how section headings and link context help readers choose a next document after reaching either kind of curated map
- [Maintain curated indexes](../instructions/maintain-curated-indexes.md) — evidenced-by: shows how Commonplace maintainers compare exact tag membership against editorial picks and decide which gaps warrant an edit
- [ADR 140 — Tag heads are selective](../reference/adr/140-tag-heads-are-selective.md) — evidenced-by: Commonplace's decision retiring enforced coverage marks on tag heads in favor of selective heads plus separate enumeration
- [ADR 141 — List tag members by collection](../reference/adr/141-list-tag-members-by-collection.md) — evidenced-by: records how Commonplace enumerates eligible tagged artifacts across collections in a generated sibling, separate from the selective head
- [ADR 090 — One completeness mark reaches members in one hop](../reference/adr/superseded/090-one-completeness-mark-reaches-members-in-one-hop.md) — evidenced-by: the retired one-hop completeness mark used as the worked coverage-coupling example
- [Gwern's design of this website](../sources/gwern-design-of-this-website.ingest.md) — evidenced-by: describes a working hybrid where authored tag introductions accompany lists generated from directory and URL annotation metadata, expressing membership for external or sub-document targets without editing them
- [Nick Milo's definition of Maps of Content](../sources/nick-milo-mocs-definition.ingest.md) — evidenced-by: first-party definition of MOCs as contextual mapping through grouped links
- [Niklas Luhmann Archive keyword registers](../sources/luhmann-archive-schlagwortregister.ingest.md) — evidenced-by: historical example of deliberately non-exhaustive entry-point registers
