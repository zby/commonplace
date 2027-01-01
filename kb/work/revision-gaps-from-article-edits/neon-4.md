# neon-4: proposals revised against Experiments 1–3, plus objection to Fable's reading

## 1. Proposal revisions in `proposals/`

| Proposal | Effect of Experiments 1–3 | Action taken |
|---|---|---|
| [`cp-skill-edit-after-edit-check.md`](./proposals/cp-skill-edit-after-edit-check.md) | **Weakened** (Exp 2: A and B both failed decision rule, +1 core hit vs. 0 baseline; required +2) | **Withdrew** the 97-word multi-clause insertion and distant-statement check. Held even the single conversation-residue clause (1 hit on case 04 only) pending Experiment 4; gave a 1-sentence provisional stopgap only if the operator wants something before Exp 4. |
| [`articles-review-questions.md`](./proposals/articles-review-questions.md) | **Weakened** (Exp 3: objection gate warned on 3/3 PASS controls; relation gate passed all 6 targets; Exp 1 addendum: `unsupplied-step` warned on 5/5 outside texts) | **Withdrew** the sceptical-objection and claim-relation bullets. Moved the one working question (`unmotivated-passage`) to its own proposal; kept the `COLLECTION.md` line 12 transition bullet only as an optional untested alignment edit. |
| [`standing-instructions.md`](./proposals/standing-instructions.md) | **Untested** | **Corrected** against `kb/theory/COLLECTION.md:93-95` (which already has the caveat rule alongside `kb/articles/COLLECTION.md:16`). Noted that the rule's presence in collection contracts did not prevent caveat stacking during live fixes; kept fix-surface placement and `revise-note.md` routing as untested proposals. |
| [`brief-and-contract-to-reviewers.md`](./proposals/brief-and-contract-to-reviewers.md) | **Untested** (indirectly elevated if Exp 4 `intent` arm succeeds) | Kept narrow design (report criteria + per-note brief only), explicitly gated on Experiment 4 `intent` results and a manual single-note `friction` trial before touching `review_workflows/gates.py`. |
| [`unmotivated-passage-as-article-review-question.md`](./proposals/unmotivated-passage-as-article-review-question.md) *(new)* | **Supported narrowly** (Exp 1 addendum: 2/3 models hit `0eea6adfe` stool opening with 1 finding each; went quiet on `bcb3d43f3`; beat `riddle-and-suspense`) | Reduced to a 21-word review question + 16-word length rule for `kb/articles/COLLECTION.md` `## Review`, with evidence for/against and a pre-registered 6–8 control test required before catalog-gate promotion. |

## 2. Strongest objection to Fable's reading of Experiment 2

Fable's reading—that the missed defects are mostly relative to private author intent unavailable to a fresh reader—overstates how much hidden intent was needed. At least **three of the five core defects (plus one context defect) are on-page defects**:

- **Case 03 (`a3f630088`, false parallel):** Whether `"The same reasoning applies"` links two arguments whose alternatives differ (text vs. weights for method retention vs. human vs. automated wiki organization) is a logical property of the two paragraphs on the page, not a private preference.
- **Case 10 (`f7563c9bb`, `"someone"` ambiguity):** In an article whose thesis is the human-vs.-agent boundary, leaving the actor unspecified as `"someone"` is an on-page referent defect.
- **Case 07 (`f7563c9bb`, remedy before problem):** Presenting the solution before the pull quote that introduces the bottleneck is an on-page ordering defect.
- **Case 12 (`af5573409`, `"every decisive idea"`):** All three checks *did* spot the exact sentence and contrasted it with the closing test on the page; they only framed the consequence slightly differently ("bar too high" vs. "contribution confused with dependence").

A rival explanation fits the same data: **defect-salience competition**. Each edit had 2–3 other genuine local flaws (`73` unrelated valid findings across 45 cells), so fresh readers reported the 2–3 flaws that jumped out first and stopped before checking subtler on-page defects like `"someone"` or a smooth-reading false parallel. Note a confound for Experiment 4: if the `intent` arm raises hits, it may do so by **cueing attention to the right sentence** rather than by supplying information that was absent from the page.

## 3. Claim checked in Experiment 2 results against `scores-masked.md`

Checked the aggregate finding counts and Case 12 claim in `experiments/02-after-edit-check/runs/results.md` against `experiments/02-after-edit-check/runs/scores-masked.md`:

- **Counts verified exact:** Summing all 45 rows in `scores-masked.md` gives `77` total findings = `73` unrelated valid + `2` core hits (both on case 04) + `2` false alarms (one on 04 r3, one on 06 r1), matching `results.md`'s per-check totals (`26 + 27 + 24 = 77`, `25 + 25 + 23 = 73`). Control counts also match (`02`: 0/3; `06`: 2/3 with 1 FA; `09`, `13`, `15`: 3/3 valid, 0 FA).
- **Case 12 claim verified:** `results.md` says A's distant-statement comparison showed no gain on Case 12 because the baseline made the same comparison unprompted. `scores-masked.md` confirms all three replies on Case 12 (`r1`, `r2`, `r3`) flagged the same sentence with the same 3 valid findings each (`3/3/0`), so crediting Case 12 adds +1 to all three checks and leaves A and B at +1 over baseline.
