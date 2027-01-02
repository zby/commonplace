# Proposal: supply write brief and collection contract to reviewers (revised after Experiments 1–3)

> **Pointer added 2027-01-02:** on hold: experiment 4 found no gain from intent; see gap 6 in [gaps.md](../gaps.md).

**Status:** **Untested by Experiments 1–3; hold code change until a cheap one-note trial and Experiment 4 (`intent` arm) report.**  
Inspected `src/commonplace/lib/review_workflows/` (`gates.py`, `criteria.py`, `results.py`, `edits.py`, `observations.py`). Nothing edited.

## Relevance after Experiment 2

Experiments 1–3 did not test supplying briefs or collection contracts to reviewers. Experiment 2's miss rate (0–1/5 core hits on fresh readers without intent) makes testing pre-existing intent inputs more relevant—specifically, Experiment 4's `intent` arm tests whether supplying the write brief and prior direction helps fresh readers catch defects they missed from the page alone. **Gate the code change below on (1) Experiment 4's `intent` arm showing a real gain, and (2) a single manual trial re-running `friction` on `kb/articles/research-program.md` with `research-program.brief.md` supplied.**

## Current state in `src/commonplace/lib/review_workflows/`

- `edits.capture_brief(root, note, text)` (`edits.py:80`) resolves and validates a declared sibling `<stem>.brief.md`, but only `revise.py` and `rewrite.py` call it. `gates.sweep()` and `gates.ask()` never load the brief.
- `criteria.note_collection_contract(root, note_abs)` (`criteria.py:273`) resolves a note's `COLLECTION.md`, but only when the `collection` lens is selected as the criterion itself. Report criteria (`critique`, `friction`, `premises`) and catalog gates never receive `COLLECTION.md`.
- `gates.ask()` (`gates.py:570-600`) already supports extra per-call inputs (`supplied` → `supplied-<name>`, listed in the prompt tail and recorded in `observations.begin()`).
- Freshness in `gates.sweep()` (`gates.py:780-787`) checks `results.note_sha256()`, `results.criterion_sha256()`, and `contract_sha256`.

## Concrete change needed (if trials justify it)

1. **Capture context in `gates.sweep()` (`gates.py`):** Call `edits.capture_brief(root, note, text)` per note and (for report criteria only, skipping `pair.kind == criteria.COLLECTION`) `criteria.note_collection_contract(root, root / note)`. Store captured bytes in `review-request.json` for deterministic resume/replay.
2. **Pass as named inputs in `gates.ask()` (`gates.py`):** Add `brief` (when present) and `collection-contract` (for report criteria, or opt-in via a gate frontmatter field like `context: [brief, collection]`) with mechanical framing: brief = binding retained intent/genre; collection contract = audience context only (do not re-run collection conformance).
3. **Freshness hashing (`results.py`, `gates.py`):** Hash `brief` into the per-note freshness check (stales only the owning note). Do **not** attach or hash `COLLECTION.md` on all catalog gates, to avoid invalidating hundreds of unrelated gate results whenever `COLLECTION.md` is edited.
4. **Tests:** Add unit coverage in `tests/commonplace/review/` for snapshotting, resume rejection on brief/contract drift, non-duplication on `collection` pairs, and freshness invalidation.

## Strongest reason not to adopt

Supplying `brief` and `COLLECTION.md` increases prompt tokens on every review, risks scope bleed (narrow gates policing collection rules or defending the brief's intent instead of testing the page), and—if `COLLECTION.md` enters catalog-gate hashes—causes collection-wide staleness on routine contract edits. There is still only one observed genre mistake in the traces (2026-12-31 08:49), made by an editing agent that *already* had access to the brief.
