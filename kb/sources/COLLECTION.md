---
type: types/collection-contract.md
discovery:
  approximate-files: 670
  approximate-title-kb: 39
  navigation: >-
    Titles often name external works. Ingest descriptions say what the source contributes here. Domains carry source-specific terms. Broad topic tags can match hundreds of ingests. Narrow the search by the mechanism, comparison or evidence sought.
---

# Writing conventions for kb/sources/

## Text contract and fidelity

This collection contains tracked analyses of external sources plus local
reading copies. The quality goal is **faithful
capture** plus **clear ingest analysis**.

Two roles, two shapes — don't blur capture and analysis in the same file:

- **Snapshots** under the ignored `kb/sources/.snapshots/` directory preserve
  source content as captured. Don't edit, summarise, or annotate them. Trim
  only what the capture tool grabbed by accident and note the trim in capture
  metadata. They are local materializations, not tracked authority.
- **Ingest reports** under `kb/sources/` own durable source identity, capture
  provenance, genre, the exact primary-snapshot checksum, and the analysis.
  They are named `<name>.ingest.md`. Their `snapshot_sha256` is immutable;
  changed source bytes are a new observation with a distinct basename.

## Title and description conventions

**Snapshots** — derive from the source: article slug, repo + issue number, paper
title slug. Capture tooling normally sets this; manual snapshots follow the
same pattern. The name is a convenience, not identity.

**Ingest reports and source reviews** — use the primary snapshot's basename for
ingest reports, with `.ingest.md` replacing `.md`. For source reviews, use a
slug for the source title or central claim.

**Description** (in ingest reports and source reviews) — name what the source says and where it lands, not just the source title.

## Topic search tags

Tracked ingests and source reviews may carry tags in frontmatter. Reuse existing KB tag names, read their heads, and apply their substantive inclusion conditions. Tag the source's contribution as analyzed in the report, not incidental mentions. A tag asserts topical relevance, not endorsement or incorporation into Commonplace theory. When backfilling older reports, start with a topic lookup that missed a useful source. Use `domains` to find candidates, not to generate tag assignments.

Tagged source analyses appear under `sources` in the generated member list. Validation checks for a head, not assignment fit. Curated heads do not replace source discovery. The collector never enters `kb/sources/.snapshots/`. Keep `domains` for source-specific search terms, and do not copy tags from or add them to immutable snapshots.

## How to add a source

```bash
# URL → local snapshot + tracked ingest in one go
cp-skill-ingest https://example.com/some-article

# Or snapshot first, ingest later
cp-skill-snapshot-web https://example.com/some-article
cp-skill-ingest kb/sources/.snapshots/some-article.md
```

The ingest skill picks the snapshot backend by URL: GitHub API for issues and
pull requests, the X SDK for posts, Poppler for PDFs, and Trafilatura for
ordinary web pages.

A raw capture awaiting classification may stay frontmatter-free; once classified, it follows the selected type contract.

## Local cache validation

`commonplace-validate kb/sources` keeps hidden captures outside ordinary
artifact and schema validation, but it audits retained Markdown snapshots
against the tracked ingests. It indexes exact `source` URL values independently
of checksums, so a legacy checksum-less ingest or a changed observation is
reported as related rather than unrelated. A derived ingest can account for
exact precursor bytes with `original_snapshot_sha256`, as when an English
translation is the primary observation and the retained source-language capture
is its input. The sweep warns when an ingest's checksum locates its exact bytes
only under a
different filename, when an alternate file redundantly duplicates an already
valid pair, and when no ingest matches either the URL or checksum. A tracked
ingest whose ignored snapshot is simply absent does not warn.

## Quotes in ingest reports

Every ingest report has exactly one `## Quotes` section immediately before
`## Connections Found`. It retains only exact source wording and a
human-resolvable locator. Paraphrases, scope judgments, confidence,
limitations, and target-specific transfer reasoning belong to the artifact
that uses the source or to the ingest's explicitly analytical sections; they
are not durable source support.

The empty section is exactly:

```markdown
## Quotes

No source quotes have been retained yet.
```

A populated quote item has this shape:

```markdown
> <exact supporting content>
> --- `kb/sources/.snapshots/<slug>.md` @ `sha256:<snapshot_sha256>` — <optional locator note>
```

The attribution must name the exact name-paired snapshot and the ingest
checksum. An optional `:start-end` range follows the path inside its code span.
The quote must occur exactly once in the snapshot, or exactly once within
that range. Supplied ranges must contain the complete quote. Locator notes
are context, never quoted evidence.

Repeat the attributed blockquote when support is non-contiguous. The section is an append-only quote pool: an
append may add quotes but must not rewrite or delete incumbent items.

## Declaring how a source use is checked

A durable source-dependent claim links the tracked ingest, never the local
snapshot. An ordinary ingest link declares that its Quotes section is enough
for semantic checking. When checking requires the full observation, include
the exact marker `(snapshot required)` in the ingest link text. The grounding
gate then derives and verifies the name-paired snapshot and fails if it is not
present. It never falls back from an unmarked link to ambient snapshot state.

## Outbound links

**Snapshots are immutable local inputs.** Don't add, edit, or annotate after
capture: changing any byte changes the checksum. The only exceptions are the
recorded type-line migrations of ADRs 087 and 088, which re-pin the ingest
checksums. Never author a durable link to
`.snapshots/`. A citation of what the source says points to the external
`source` URL; a citation of Commonplace's analysis points to the ingest.

**Ingest reports and source reviews** carry the active outbound surface — the analysis cites where the source lands in the rest of the KB. Inline for strongest commitment, with a connective word that fits (e.g. `as in [title](path)`); footer for labelled — `- [title](path) — label: context phrase`.

Scan `kb/theory/`, `kb/reference/`, `kb/agent-memory-systems/`, `kb/agentic-systems/`, `kb/tags/`, and other sources for link targets. Do not link into `kb/work/` (workshop layer — value is consumed, not imported) or `kb/instructions/` (executing readers don't follow source links).

Prioritize connections that show where the source contributes to the KB. Which claims does it support, challenge, qualify or extend? Which design decisions or proposed mechanisms does it bear on?

Ingests accumulate faster than the KB's own treatments. Search other sources selectively for a distinct comparison, a competing explanation, independent evidence or provenance. A shared topic alone does not justify a link.

**Labels (apply to ingest reports and source reviews; the snapshot itself is never the link author):**

| label | destinations | reader-need |
|---|---|---|
| `derived-from` | external | this ingest analysis or source review is worked out from the original external source already in hand |
| `is-evidence-for` | theory, agent-memory-systems | this source bears materially on the target claim or analysis, without asserting that the target has incorporated it |
| `abstracted-from` | theory | this claim was abstracted from this source |
| `rests-on` | theory | this source-side design or rule depends on this theoretical claim |
| `compares-with` | theory, sources, agent-memory-systems, agentic-systems | compare this source or analysis with a target on a named shared axis |
| `defined-in` | theory/definitions | reader may not know the term |
| `see-also` | theory, reference, sources, agent-memory-systems, agentic-systems, external | adjacent companion; use sparingly |

## What does NOT belong here

- Transferable claims about KB methodology → `kb/theory/`
- Descriptions of the commonplace system → `kb/reference/`
- Procedures and how-to guidance → `kb/instructions/`
- Authored reviews and comparisons of external systems, including memory systems → [Agentic Systems](../agentic-systems/README.md)
- Workflow analyses of external systems → [agentic-system analyses](../agentic-system-analyses/README.md). Cite the frozen memory survey when it is the evidence used; do not send new reviews there.
- Work-in-progress on a source → `kb/work/`
- Report outputs → choose `kb/workflow-state/data/current/` for run records or `kb/reports/retained/` for citable reports
