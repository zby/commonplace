---
description: "Move superseded and deprecated ADRs into kb/reference/adr/superseded/ with lineage links intact, warn on root/superseded mismatches, and classify superseded/ as historical in review"
type: reference/types/adr.md
tags: []
status: accepted
---

# 145 — Superseded ADRs move to adr/superseded/

**Status:** accepted  
**Date:** 2026-12-08

## Context

The [ADR type spec](../types/adr.md) treats one listing of `kb/reference/adr/` as the index of ADRs: each filename states its decision and subsystem, and `ls kb/reference/adr/` returns the whole directory in one call. That listing cannot show `status`, so mixing superseded ADRs into `kb/reference/adr/` leaves roughly one in five listed files describing deleted or replaced designs and forces agents to open or filter dead records before deciding what to read.

Unlike adopted or retired proposals in `kb/reference/proposals/archive/` ([ADR 056](./056-adopted-and-retired-proposals-archive-out-of-the-frontier.md)), superseded ADRs are cited as decision lineage across the repository: [the ADR type spec](../types/adr.md) requires superseding pairs to link with `supersedes` / `superseded-by`, later ADRs cite retired ones in `Context`, and theory notes cite them via `abstracted-from` or `evidenced-by`. Banning inbound links would break navigable decision history.

## Decision

Adopting the design in the proposal *Archive superseded ADRs*:

- **Superseded and deprecated ADRs live in `kb/reference/adr/superseded/`.** Accepted ADRs stay in `kb/reference/adr/`, so `ls kb/reference/adr/` indexes accepted decisions only and recursive `rg` paths expose `adr/superseded/` before opening a file.
- **Lineage inbound links stay intact.** Relocate superseded ADRs with `commonplace-relocate-note`, rewriting inbound links and adding `properdocs.yml` redirects rather than banning inbound links. No `adr/superseded/README.md` is maintained; `supersedes` / `superseded-by` links and `rg` serve as entry points.
- **Superseding an ADR takes two commits.** Commit 1 adds the superseding ADR, sets `status: superseded` on the old ADR, and links the pair. Commit 2 runs `commonplace-relocate-note` alone (no content edits) to move the old ADR into `kb/reference/adr/superseded/` so `git log --follow` survives the rename.
- **ADR numbering spans both directories.** Assign the next ADR number above the highest number across both `kb/reference/adr/` and `kb/reference/adr/superseded/`.
- **Validation warns on placement mismatch.** `commonplace-validate` emits a warning (not a failure, preserving the two-commit supersession window) when a `superseded` or `deprecated` ADR sits in `kb/reference/adr/` root or when an `accepted` ADR sits in `kb/reference/adr/superseded/`.
- **Review treats `superseded/` as historical.** Inbound-context collection in `src/commonplace/lib/review_workflows/inbound.py` classifies paths containing `superseded` alongside `archive` as frozen historical records rather than live dependents.

## Considered alternatives

**Name the subdirectory `kb/reference/adr/archive/` instead of `superseded/`.** Matches `proposals/archive/` and would trigger `inbound.py`'s existing `"archive"` check without code changes, while covering `deprecated` neutrally. Rejected because `adr/superseded/` states the decision status directly in `rg` paths and adding `"superseded"` to `inbound.py` is a one-line change (zero ADRs are `deprecated` today).

**Keep `kb/reference/adr/` flat and rely on `status:` filters or a README index.** Avoids moving 30 files and rewriting ~126 linking files. Rejected because `ls kb/reference/adr/` is the ADR index and cannot show `status`, so flat storage leaves dead decisions mixed into every listing and grep path.

**Enforce ADR 056's zero-inbound-links ban on `adr/superseded/`.** Rejected because it conflicts with `supersedes` / `superseded-by` pairing in [adr.md](../types/adr.md) and would turn navigable decision chains across ~126 files into unclickable prose.

**Warn on `decided-by` or `implements` links pointing into `adr/superseded/`.** Deferred as a free choice left open until a real wrong-authority link is observed in practice.

## Consequences

**Easier.** `ls kb/reference/adr/` lists only accepted ADRs, recursive `rg` hits reveal superseded status in the path without opening the file, review inbound collection no longer presents superseded ADRs as live dependents, and `commonplace-validate` catches forgotten relocations.

**Harder or riskier.** Superseding an ADR now requires a second pure relocation commit. Checking the next ADR number requires scanning both `adr/` and `adr/superseded/` when the highest-numbered ADR is ever superseded. Wrong live-authority links (`decided-by` / `implements`) into `adr/superseded/` remain unchecked until observed and added.

**Operativity path.** `src/commonplace/lib/validation.py` (`validate_adr_superseded_placement`, dispatched via `@type_rule("reference/types/adr.md")`) warns on root/superseded mismatches during `commonplace-validate`. `src/commonplace/lib/review_workflows/inbound.py` (`_kind`) classifies `superseded/` paths as `historical` during review context collection. [kb/reference/COLLECTION.md](../COLLECTION.md), [kb/reference/types/adr.md](../types/adr.md), and [kb/reference/README.md](../README.md) carry the placement, numbering, and listing guidance for authoring agents and readers.

**Limits.** This decision governs only where superseded and deprecated ADRs live under `kb/reference/adr/`, how validation warns on placement mismatch, and how review classifies their inbound links. It does not change `kb/reference/proposals/archive/`, add `subsystem:` or `tags:` navigation for active ADRs, or add link-label validation for live-authority links into `adr/superseded/`.

---

Relevant Notes:

- [ADR 056 — Adopted and retired proposals archive out of the frontier](./056-adopted-and-retired-proposals-archive-out-of-the-frontier.md) — compares-with: establishes the stricter zero-inbound-links archive boundary for design proposals
- [ADR 048 — Imperative type rules dispatch by canonical path](./048-imperative-type-rules-dispatch-by-canonical-path.md) — part-of: supplies the canonical-path `@type_rule` dispatch used for the ADR placement warning
- [Why directories despite their costs](../../theory/why-directories-despite-their-costs.md) — rests-on: separating active and superseded ADRs uses a cheap subdirectory boundary for lifecycle separation
- [ADR type spec](../types/adr.md) — implemented-by: states the listing-as-index, numbering, and two-commit supersession placement rules
