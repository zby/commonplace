---
description: "Proposal: move superseded and deprecated ADRs into kb/reference/adr/superseded/ while keeping lineage links intact, separating dead-decision noise from active ADR discovery"
type: reference/types/design-proposal.md
tags: [document-system]
---

# Archive superseded ADRs

> **Archived** (see [archive README](./README.md)). Adopted by [ADR 145](../../adr/145-superseded-adrs-move-to-adr-superseded.md): superseded and deprecated ADRs now move to `kb/reference/adr/superseded/` with lineage links intact, placement warning in validation, and `superseded/` classified as historical in review. The 2026-12-08 143-ADR / 8,098-byte listing measurements and option comparison remain here — design texture only.

When an agent searches `kb/reference/adr/` to learn how Commonplace works today, superseded decisions sit beside accepted ones with identical path shapes. Superseded ADRs still carry historical value—they record what was tried, rejected, and replaced—but mixing them into the active directory forces agents to open or filter dead records before deciding what to read.

This proposal examines moving superseded and deprecated ADRs into an archive subdirectory while preserving `supersedes` and historical lineage links. It does not propose a further navigation helper for active ADRs, such as a subsystem field or `tags:`.

## Current state (as of 2026-12-08)

- `kb/reference/adr/` contains **143 ADRs**: **113 `accepted`** and **30 `superseded`** (21%), with no `kb/reference/adr/README.md`.
- **95 live library files** outside `kb/work/` and `kb/reports/` link to those 30 superseded ADRs. Many of those links are load-bearing lineage edges: [the ADR type spec](../../types/adr.md#authoring-instructions) requires superseding pairs to link with `supersedes` / `superseded-by`, other ADRs cite retired decisions in `Context`, and `kb/theory/` notes cite them via `abstracted-from` or `evidenced-by`.
- [ADR 056](../../adr/056-adopted-and-retired-proposals-archive-out-of-the-frontier.md) archives adopted and retired proposals into `kb/reference/proposals/archive/` under a strict zero-inbound-links boundary (enforced by `commonplace-validate`), because proposals have their durable reasoning extracted into ADRs before archiving.
- ADR filenames are derived from the title: the numeric prefix followed by a short decision label, usually a sentence (`127-review-runs-as-workflows-over-result-files.md`). The [ADR type spec](../../types/adr.md) requires the label to state the decision and name its subsystem, treats one listing of `kb/reference/adr/` as the index of ADRs, and defers further navigation helpers until that listing no longer returns whole in one tool call.
- One `ls kb/reference/adr/` call returns all 143 filenames in 8,098 bytes; the 113 accepted filenames alone take 6,440 bytes. An agent can hold the whole listing in context, but the listing does not show `status`.
- [ADR 025](../../adr/025-complete-generated-indexes-are-build-time-only.md) retired the committed, generated per-collection `dir-index.md` files and per-tag member tails from the agent read path, because reading one whole cost tens of KB and that cost grew with the collection. It does not govern an `ls` of one subdirectory. [The reference README](../../README.md) tells agents to list the directory first and to check `status` before relying on an ADR; its description search, `rg "^description:"`, returns about 28 KB over the current ADR directory.
- Most ADRs declare `tags: []` and are currently discovered primarily through `rg` searches and links from subsystem reference docs. Commonplace previously retired the general `areas:` frontmatter field in favor of `tags:` ([ADR 004](../../adr/004-replace-areas-with-tags.md)).

## Options

### 1. Move superseded ADRs to `kb/reference/adr/superseded/` with a link-role boundary (candidate)

Move every `status: superseded` or `status: deprecated` ADR into `kb/reference/adr/superseded/` using `commonplace-relocate-note`, updating inbound links and adding `properdocs.yml` redirects. Unlike `proposals/archive/`, allow historical and lineage inbound links (`supersedes`, `abstracted-from`, `evidenced-by`, `see-also`, and `Context` citations) into `adr/superseded/`. Optionally add a validator warning when an active artifact cites a file in `adr/superseded/` with a live-authority label (`decided-by` or `implements`), or when a `superseded` ADR remains in the `kb/reference/adr/` root.

- **Operativity path:** `ls kb/reference/adr/` and single-level scans immediately see only the 113 accepted ADRs. Recursive `rg` hits across `kb/reference/adr/` expose `adr/superseded/` in the path before an agent opens the file, signaling superseded status at zero extra reads. If the optional validator checks are added, `commonplace-validate` enforces placement and flags live-authority links to dead decisions; `kb/reference/COLLECTION.md` and [adr.md](../../types/adr.md) state the placement rule for authors. The reference README's instruction to check `status` before relying on a listed ADR becomes unnecessary for the root listing once superseded ADRs move out, and is replaced by the placement rule.
- **Supersession sequence:** After adoption, superseding an ADR takes two commits, because `AGENTS.md` requires `commonplace-relocate-*` results to be committed without content edits so that `git log --follow` survives the rename. The content commit adds the superseding ADR, sets `status: superseded` on the old one and links the pair. The relocation commit then moves the old ADR into `adr/superseded/` with its link rewrites and redirect. This order keeps the content commit reviewable against unchanged paths; the reverse order would also satisfy the rule. Each ADR pays this cost once.
- **Feasibility and reversal cost:** Immediately feasible with existing `commonplace-relocate-note` and `properdocs.yml` redirect machinery. One-time migration touches ~126 linking files (95 library, 28 workshop, 3 report) plus the 30 moved ADRs (kept pure of content edits so `git log --follow` survives). Reversing is mechanical via relocation and redirect updates, though it incurs a second multi-file link rewrite.

### 2. Keep flat `kb/reference/adr/` and filter via navigation or search conventions

Leave superseded ADRs in place and rely on `rg` filters (`status: accepted`) or a curated/generated `kb/reference/adr/README.md` listing only accepted ADRs.

- **Operativity path:** Zero file moves, redirects, or link rewrites. Works only when agents consult the index or remember to filter by `status:`; ordinary `ls` and `rg` searches over `kb/reference/adr/` continue to mix dead and live decisions with no path-level signal.
- **Feasibility and reversal cost:** Trivial to build and reverse, but does not solve path-level noise during ad-hoc `rg` discovery.

### 3. Mirror `proposals/archive/` strictly (zero live inbound links)

Move superseded ADRs to `kb/reference/adr/superseded/` and apply ADR 056's zero-inbound-links ban.

- **Operativity path:** Requires breaking or demoting `supersedes` / `superseded-by` links across ~126 files into unclickable prose, conflicting with [adr.md](../../types/adr.md#authoring-instructions) and losing navigable decision chains when auditing why a past approach was replaced. Included for comparison rather than as an adoptable candidate.

## Relation to navigating active ADRs

The ADR type spec already makes the directory listing the index of ADRs (see Current state). That listing cannot show `status`, so today it mixes 30 superseded decisions with 113 accepted ones. Option 1 is what makes the root listing an index of accepted decisions only; options 2 and 3 are compared on the same surface.

Helpers beyond the listing are outside this proposal and are deferred by the type spec. Two have been considered. An ADR-only `subsystem:` frontmatter field would handle decisions that span subsystems and could be schema-checked without reviving the KB-wide `areas` field retired in [ADR 004](../../adr/004-replace-areas-with-tags.md), but it is invisible in `ls` and in `rg` path output. `tags:` is a single KB-wide namespace ([ADR 089](../../adr/089-tags-are-one-namespace-per-kb-with-heads-in-kb-tags.md)), and the architectural division of ADRs need not match the conceptual tag division of the rest of the KB.

## Open choices and adoption criteria

- **Directory name:** `kb/reference/adr/superseded/` (candidate—self-describing in `rg` paths, accepting the minor asymmetry if a `deprecated` ADR is ever moved there; 0 ADRs are `deprecated` today) versus `kb/reference/adr/archive/` (paralleling `proposals/archive/` and covering both statuses neutrally).
- **Validator enforcement:** Whether `commonplace-validate` should warn on (a) `status: superseded` or `deprecated` ADRs left in `kb/reference/adr/` root, and (b) live-authority footer labels (`decided-by`, `implements`) pointing into `adr/superseded/`. If (a) is adopted it must be a warning, not a failure: between the content commit and the relocation commit of the supersession sequence, a superseded ADR legitimately sits in the root. Without (a), nothing detects a forgotten relocation, and the root stops listing only accepted ADRs.
- **Subdirectory README:** Whether `kb/reference/adr/superseded/README.md` is needed as a navigation door (as in `proposals/archive/`), or whether `supersedes` links and `rg` suffice.
- **Migration commit shape:** Move all 30 existing superseded ADRs in one pure relocation commit (no content edits) so `git log --follow` survives across the move, with `properdocs.yml` redirects validated by `commonplace-validate redirects` and `test_redirect_map_integrity.py`.

---

Relevant Notes:

- [ADR 056 — Adopted and retired proposals archive out of the frontier](../../adr/056-adopted-and-retired-proposals-archive-out-of-the-frontier.md) — compares-with: establishes the `proposals/archive/` zero-inbound-links boundary that ADR archiving deliberately relaxes for lineage edges
- [ADR 004 — Replace areas with tags](../../adr/004-replace-areas-with-tags.md) — compares-with: records why Commonplace retired `areas:` in favor of `tags:`, constraining any follow-on active-ADR grouping field
- [Why directories despite their costs](../../../theory/why-directories-despite-their-costs.md) — rests-on: separating active and superseded decisions by directory uses subdirectory placement cheaply for metabolic/lifecycle separation without adding a top-level collection
- [ADR type spec](../../types/adr.md) — part-of: states the `status: superseded` lifecycle and `supersedes` / `superseded-by` pairing that an ADR archive must preserve
