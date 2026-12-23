# Neon: existing KB coverage and repository case check

## 1. Existing coverage (`kb/theory/`, `kb/notes/`, `kb/sources/`)

I searched `kb/theory/`, `kb/notes/`, and `kb/sources/` for selective labels, survivorship bias, censoring, unpursued or rejected candidates, unobserved outcomes, false negatives, and counterfactual selection.

**No existing note states the selective-labels claim itself.** Four notes beyond the three in `opus-12.md` sit adjacent to it:

- [`base-llm-competences-for-autonomous-selection-based-learning.md`](../../../theory/base-llm-competences-for-autonomous-selection-based-learning.md) (line 15) comes closest: if every logging configuration records only the accepted candidate, searching configurations longer “cannot recover a rejected candidate’s result,” so diagnosis must move capture *before* selection. It treats logging repair rather than the general evaluation blind spot of a selection rule.
- [`false-positive-generation-is-filtered-before-retention.md`](../../../theory/false-positive-generation-is-filtered-before-retention.md) notes that search omissions (candidates never generated) are invisible and permanent, but does not cover candidates considered and rejected.
- [`open-ended-improvement-allocates-search-before-evaluation.md`](../../../theory/open-ended-improvement-allocates-search-before-evaluation.md) establishes prior search allocation without analyzing outcome censoring.
- [`indexes-lower-recall-when-they-suppress-retrieval-that-would-find-more.md`](../../../theory/indexes-lower-recall-when-they-suppress-retrieval-that-would-find-more.md) covers control-flow suppression of fallback retrieval (a narrower navigation case).

No tracked ingest in `kb/sources/` covers selective labels yet.

## 2. Real Commonplace case (Git history and records)

I searched `git log` (rejected, declined, revived, reopened, reconsidered commits), `kb/log.md`, `kb/reference/adr/` (including `superseded/`), `kb/reference/proposals/`, and `kb/reports/retained/`.

**Closest recorded reversal of a set-aside design:** file-based review state. [`ADR 010`](../../../reference/adr/superseded/010-review-state-should-move-to-sqlite-once-reviews-leave-git-and.md) (2026-04-01) set aside flat files for SQLite; seven months later, [`ADR 127`](../../../reference/adr/127-review-runs-as-workflows-over-result-files.md) (2026-11-10) retired the 50 MB SQLite store (9,217 baselines, 6,947 jobs) and returned to one hashed result file per `(note, criterion)` pair once headless Python workflows ([`ADR 118`](../../../reference/adr/118-analyses-run-as-a-workflow-over-headless-harnesses.md), [`ADR 119`](../../../reference/adr/119-analysis-workers-launch-through-workjig.md)) removed the parent-agent scheduling burden.

**Honest limit:** That is a design reversal after conditions changed, not a pure selective-labels case of an evaluator dropping a winner that later proved itself unchanged. I found **no** Commonplace record of a rejected research idea later proving valuable—declined candidates (such as the build-dependency pilot in commit `8f5ae7975` and archived proposals) simply stay unpursued, leaving no second-journal outcome to inspect.
