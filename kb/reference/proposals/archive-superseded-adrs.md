---
description: "Proposal: move superseded and deprecated ADRs into kb/reference/adr/superseded/ while keeping lineage links intact, separating dead-decision noise from active ADR discovery"
type: reference/types/design-proposal.md
tags: [document-system]
---

# Archive superseded ADRs

When an agent searches `kb/reference/adr/` to learn how Commonplace works today, superseded decisions sit beside accepted ones with identical path shapes. Superseded ADRs still carry historical value—they record what was tried, rejected, and replaced—but mixing them into the active directory forces agents to open or filter dead records before deciding what to read.

This proposal examines moving superseded and deprecated ADRs into an archive subdirectory while preserving `supersedes` and historical lineage links. It leaves active-ADR navigation (such as `rg` search vs. a subsystem/area field or `tags:` on active ADRs) as a separate question.

## Current state (as of 2026-12-08)

- `kb/reference/adr/` contains **143 ADRs**: **113 `accepted`** and **30 `superseded`** (21%), with no `kb/reference/adr/README.md`.
- **95 live library files** outside `kb/work/` and `kb/reports/` link to those 30 superseded ADRs. Many of those links are load-bearing lineage edges: [the ADR type spec](../types/adr.md#authoring-instructions) requires superseding pairs to link with `supersedes` / `superseded-by`, other ADRs cite retired decisions in `Context`, and `kb/theory/` notes cite them via `abstracted-from` or `evidenced-by`.
- [ADR 056](../adr/056-adopted-and-retired-proposals-archive-out-of-the-frontier.md) archives adopted and retired proposals into `kb/reference/proposals/archive/` under a strict zero-inbound-links boundary (enforced by `commonplace-validate`), because proposals have their durable reasoning extracted into ADRs before archiving.
- Most ADRs declare `tags: []` and are currently discovered primarily through `rg` searches and links from subsystem reference docs. Commonplace previously retired the general `areas:` frontmatter field in favor of `tags:` ([ADR 004](../adr/004-replace-areas-with-tags.md)).

## Options

### 1. Move superseded ADRs to `kb/reference/adr/superseded/` with a link-role boundary (candidate)

Move every `status: superseded` or `status: deprecated` ADR into `kb/reference/adr/superseded/` using `commonplace-relocate-note`, updating inbound links and adding `properdocs.yml` redirects. Unlike `proposals/archive/`, allow historical and lineage inbound links (`supersedes`, `abstracted-from`, `evidenced-by`, `see-also`, and `Context` citations) into `adr/superseded/`. Optionally add a validator warning when an active artifact cites a file in `adr/superseded/` with a live-authority label (`decided-by` or `implements`), or when a `superseded` ADR remains in the `kb/reference/adr/` root.

- **Operativity path:** `ls kb/reference/adr/` and single-level scans immediately see only the 113 accepted ADRs. Recursive `rg` hits across `kb/reference/adr/` expose `adr/superseded/` in the path before an agent opens the file, signaling superseded status at zero extra reads. If the optional validator checks are added, `commonplace-validate` enforces placement and flags live-authority links to dead decisions; `kb/reference/COLLECTION.md` and [adr.md](../types/adr.md) state the placement rule for authors.
- **Feasibility and reversal cost:** Immediately feasible with existing `commonplace-relocate-note` and `properdocs.yml` redirect machinery. One-time migration touches ~95 files (kept pure of content edits so `git log --follow` survives). Reversing is mechanical via relocation and redirect updates, though it incurs a second multi-file link rewrite.

### 2. Keep flat `kb/reference/adr/` and filter via navigation or search conventions

Leave superseded ADRs in place and rely on `rg` filters (`status: accepted`) or a curated/generated `kb/reference/adr/README.md` listing only accepted ADRs.

- **Operativity path:** Zero file moves, redirects, or link rewrites. Works only when agents consult the index or remember to filter by `status:`; ordinary `ls` and `rg` searches over `kb/reference/adr/` continue to mix dead and live decisions with no path-level signal.
- **Feasibility and reversal cost:** Trivial to build and reverse, but does not solve path-level noise during ad-hoc `rg` discovery.

### 3. Mirror `proposals/archive/` strictly (zero live inbound links)

Move superseded ADRs to `kb/reference/adr/superseded/` and apply ADR 056's zero-inbound-links ban.

- **Operativity path:** Requires breaking or demoting `supersedes` / `superseded-by` links across 95 files into unclickable prose, conflicting with [adr.md](../types/adr.md#authoring-instructions) and losing navigable decision chains when auditing why a past approach was replaced. Included for comparison rather than as an adoptable candidate.

## Separate question: navigating the remaining 113 active ADRs

Archiving the 30 superseded ADRs removes dead-decision noise, but leaves 113 active ADRs found mostly by `rg`. Keeping `rg` as the primary lookup while adding an ADR-local grouping field is a separate decision:

- `tags:` is a single KB-wide namespace ([ADR 089](../adr/089-tags-are-one-namespace-per-kb-with-heads-in-kb-tags.md)) shared across theory, notes, and reference. The architectural division of ADRs (for example, review workflows, validation, packaging, or analysis) does not need to match the conceptual tag division of the rest of the KB.
- An ADR-only `subsystem:` frontmatter field (scoped strictly to `reference/types/adr.md`, avoiding any collision with the retired KB-wide `areas` field in [ADR 004](../adr/004-replace-areas-with-tags.md)) would let ADRs group concretely by system area without forcing ADR partitions into `kb/tags/`. Whether to add `subsystem:`, keep `rg` alone, or add an index remains a separate choice outside this proposal.

## Open choices and adoption criteria

- **Directory name:** `kb/reference/adr/superseded/` (candidate—self-describing in `rg` paths) versus `kb/reference/adr/archive/` (paralleling `proposals/archive/`).
- **Validator enforcement:** Whether `commonplace-validate` should warn on (a) `status: superseded` or `deprecated` ADRs left in `kb/reference/adr/` root, and (b) live-authority footer labels (`decided-by`, `implements`) pointing into `adr/superseded/`.
- **Subdirectory README:** Whether `kb/reference/adr/superseded/README.md` is needed as a navigation door (as in `proposals/archive/`), or whether `supersedes` links and `rg` suffice.
- **Migration commit shape:** Move all 30 existing superseded ADRs in one pure relocation commit (no content edits) so `git log --follow` survives across the move, with `properdocs.yml` redirects validated by `commonplace-validate redirects` and `test_redirect_map_integrity.py`.

---

Relevant Notes:

- [ADR 056 — Adopted and retired proposals archive out of the frontier](../adr/056-adopted-and-retired-proposals-archive-out-of-the-frontier.md) — compares-with: establishes the `proposals/archive/` zero-inbound-links boundary that ADR archiving deliberately relaxes for lineage edges
- [ADR 004 — Replace areas with tags](../adr/004-replace-areas-with-tags.md) — compares-with: records why Commonplace retired `areas:` in favor of `tags:`, constraining any follow-on active-ADR grouping field
- [Why directories despite their costs](../../theory/why-directories-despite-their-costs.md) — rests-on: separating active and superseded decisions by directory uses subdirectory placement cheaply for metabolic/lifecycle separation without adding a top-level collection
- [ADR type spec](../types/adr.md) — part-of: states the `status: superseded` lifecycle and `supersedes` / `superseded-by` pairing that an ADR archive must preserve
