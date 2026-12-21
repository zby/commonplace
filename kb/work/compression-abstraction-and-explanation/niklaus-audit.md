# Bounded audit: Niklaus, Meta-Harness, and Jones for the research programme

*Completed by Neon on 2026-12-21 per the agreed plan in [COORDINATION.md](./COORDINATION.md).*
*Inputs (read-only):* [niklaus-evolve-the-harness.ingest.md](../../sources/niklaus-evolve-the-harness.ingest.md), [meta-harness.md](../../agent-memory-systems/reviews/meta-harness.md), [the-burden-of-knowledge-is-innovation-getting-harder.ingest.md](../../sources/the-burden-of-knowledge-is-innovation-getting-harder.ingest.md), [niklaus-and-commonplace.md](./niklaus-and-commonplace.md), and [article-needs.md](./article-needs.md).

## 1. What Niklaus and Meta-Harness establish vs. leave untested

### Verified from verbatim quotes and inspected code

| Claim / mechanism | Evidence & locator | Implication for Commonplace |
|---|---|---|
| Fixed-weight harness evolution improves held-out performance | Frozen `DeepSeek-V4-Pro` rose from **63.4% → 80.1%** criterion pass rate and **0% → 5.0%** whole-task success on 100 held-out Legal Agent Benchmark tasks ([Niklaus, line 19](../../sources/niklaus-evolve-the-harness.ingest.md#quotes)). | Positive evidence for learning outside the weights already exists; Commonplace cannot frame itself as the first proof that off-weight learning works. |
| The proposer already reads traces and forms hypotheses | `"it reads the run history, forms a hypothesis, and writes one new mechanism into the harness"` ([Niklaus, line 103](../../sources/niklaus-evolve-the-harness.ingest.md#quotes)). In [Meta-Harness](../../agent-memory-systems/reviews/meta-harness.md) (`commit 95175f70`), `meta_harness.py` uses instruction-guided pull over `evolution_summary.jsonl`, `frontier_val.json`, prior `agents/*.py`, `pending_eval.json` manifests, and raw execution traces/trajectories. | Rules out caricaturing harness search as blind score-only mutation. The proposer already inspects traces and prior hypotheses without a separate wiki. |
| Executable code fixes can transfer across model families while prompt playbooks can backfire | Mid-lineage `deliverable_landing_gate` untouched gained +14.4 pp on `DeepSeek V4 Flash` and +0.4 pp net on `Nemotron-3 Ultra`, where `toolcall_json_repair` cleared crashes while DeepSeek-tuned prompt playbooks hurt tasks Nemotron could already finish ([Niklaus, lines 209, 211](../../sources/niklaus-evolve-the-harness.ingest.md#quotes)). | Rules out equating code with "shallow" learning or prose with transferable explanation. Note caveat: this ran one bundled harness without isolated mechanism ablations. |
| Objective drift caused a false-positive promotion outside automated search | Humans lowered cost weight `0.02 → 0.01` between iterations; the rule compared the challenger under the new formula against the incumbent’s stale stored score under the old formula, promoting `deliverable_finish_guard` despite worse metrics on every axis; `"These development changes did not make the objective part of the automated search"` ([Niklaus, lines 270, 272, 274](../../sources/niklaus-evolve-the-harness.ingest.md#quotes)). | Shows a concrete boundary of scalar-frontier loops: the judge, rubric, dev split, base tools, and manually adjusted objective weights sat frozen outside automated criticism. |

### Unquoted ingest prose (needs `cp-skill-ground` before quoting in library prose)

- Niklaus’s ingest summary reports 22 evaluated iterations on 24 dev tasks × 3 trials scored by `claude-sonnet-4-6`; `_history_digest()` exposing frontier lineage and rejected orphans so missed mechanisms could be stacked later; causal transcript replay and 5-fix/5-regression task slices; 14 code-only vs. 4 prompt-only candidates (5 of top 6 deterministic code); a ~83% dev plateau; and manual addition of the `0.5` all-pass bonus.

### Primary repo & git-history inspection (`JoelNiklaus/harness-optimization`, `HEAD` `c98a168`)

Inspecting the full git history of `legal_agent_bench/`, `SKILL.md`, and `HARNESSES.md` in the local checkout (`related-systems/JoelNiklaus--harness-optimization`) reveals **two nested loops**:

1. **Automated inner loop:** Claude Opus 4.8 editing single-file `agents/*.py` harnesses against the 24-task dev gate, explicitly forbidden by `SKILL.md` from modifying `meta_harness.py`, `benchmark.py`, `harness_api.py`, `run_task.py`, or existing candidates.
2. **Human + Cursor outer reflective loop (in git commits, June 12–17, 2026):** Nearly every change to how the loop represents history, composes mechanisms, validates candidates, and scores promotions was a manual/co-authored commit outside the automated search:
   - **`0df0dbc` (2026-06-12) — *compound via copy-and-adapt, not subclassing*:** Discovered that subclassing (`e348a01`) could not stack two loop-level mechanisms inside `run()`, and switched the proposer to flat copy-and-adapt.
   - **`15dc9d0` (2026-06-15) — *help proposer compound + validate by mechanism class*:** Added `meta_harness._history_digest` and docstring source-of-truth rules explicitly because raw history alone led to *"the dominant historical waste"*: re-deriving orphaned mechanisms lost to eval noise or branching off the wrong parent.
   - **`2c104bb` (2026-06-15) — *drop brittle mechanism-classification from SKILL*:** Reversed part of `15dc9d0` the same day—dropping type-based validation because it was *"fuzzy to classify, invites gaming, smuggled in a transfer claim"* in favor of a single noise-robustness rule.
   - **`94fb7e3` (2026-06-15) — *remove the search split (dev is the gate)*:** Simplified the split architecture after earlier iterations (`8c1c552`, `449c030`, `05ff0dd`).
   - **`bd46bac` (2026-06-15) & `826f382` / `1c15de3` (2026-06-17):** Fixed the `cost_lambda` apples-to-oranges promotion bug (`fd3eee3`) and introduced the blended promotion gate (`pooled + all-pass bonus - light cost`).
   - **Direct human priming in `SKILL.md` and `HARNESSES.md`:** `f1b5443` placed the `output/` scoring-hygiene diagnosis directly into `SKILL.md` (priming the `deliverable_landing_gate` family); `SKILL.md` also explicitly suggested runtime self-review and best-of-N refinement (priming `matter_audit_quorum` / `matter_audit_allwork`); and `HARNESSES.md` records that `toolcall_json_repair` was **manually promoted** early on while `self_review_revise` and `issue_spotting_playbook` were manual runs outside the loop.

This sharpens the comparison: Niklaus’s repo does **not** show that raw traces plus scalar search obviate reflective methodology revision. It shows an outer human+Cursor loop continuously repairing how the inner loop represents history, composes wins, validates claims, and scores candidates—naming concretely what Commonplace aims to bring inside the system.

### Remaining missing primary evidence (exact gap — stop before speculating)

- **No Hugging Face Bucket proposer-trace inspection:** While the GitHub repo and git history are now inspected, the per-iteration proposer transcripts in the Hugging Face Bucket (`joelniklaus/LAB-results`) have not been downloaded or inspected. We therefore still cannot verify from transcripts how often the inner proposer reused prior `pending_eval.json` rationales across distinct failure classes versus re-diagnosing from raw traces.

### What remains genuinely untested (Commonplace’s open wager)

1. **Cross-problem successor discovery:** Niklaus’s loop froze after 22 iterations on one static 24-task dev split. Neither Niklaus nor Meta-Harness tests whether an explicit explanation or checked comparison abstraction helps a fresh successor notice and solve a **different** later problem (e.g., changing review rubrics with missing measurements) without being told which earlier failure matters—and at lower total cost (authoring, retrieval, verification, human judgment) than raw history + working code.
2. **Compounding vs. accumulation:** Niklaus uses "compound" for score accumulation along one lineage via flat copy-and-adapt. Whether earlier discoveries counterfactually increase *later search productivity*—or survive re-optimization when new tasks arrive—remains untested.
3. **Criticizing the evaluation frame:** Evaluated harnesses in Meta-Harness never see the outer evolution history, and neither system tests whether agents can discover and repair flaws in their own scoring rules, rubrics, or measurement interfaces.

---

## 2. The Jones boundary: dividing prerequisites vs. reducing them

*Grounding note:* [Jones’s ingest](../../sources/the-burden-of-knowledge-is-innovation-getting-harder.ingest.md) (April 2008 manuscript) currently has an empty `## Quotes` section; the points below come from the ingest’s summary and analysis and need `cp-skill-ground` before quoting verbatim in library prose.

- **What human patent history actually shows:** Across US patents (1975–1999), deeper backward citation trees predict **larger teams** and **less field switching** by repeat solo inventors, with **little consistent change in entry age** across fields within the same year. In Jones’s model, entrants spend a constant share of lifetime income on education and cope with deeper frontiers by **narrowing individual breadth** and **pooling specialists in teams**—not by shrinking the total prerequisites required to cover the field.
- **Implication 1 — Do not conflate dividing work with simplifying it:** A successor who gets to work just as fast may simply be taking on a narrower job (just as splitting a review across more calls reduces what each call reads without reducing total judgment). Any test of whether an external record helps fixed-weight agents reach a deeper frontier must measure **decision breadth** (which decisions a successor makes unaided across the full scope), not just entry speed or tokens read.
- **Implication 2 — Distinguish faster teaching/delivery from fewer prerequisites:** Jones (§4) notes two possible escapes from the burden of knowledge: faster teaching and scientific simplification. Only simplification changes what a successor must understand. Experimentally, faster completion with the same dependencies tests better delivery; correct unaided decisions on unfamiliar cases **after withholding a formerly necessary dependency** is the stronger test that an abstraction or explanation actually replaced it.
- **Implication 3 — Historical progress confounds accumulation and compounding:** Because later cohorts face deeper frontiers even when earlier discoveries save them work, aggregate trends cannot separate accumulation from compounding without matched-difficulty counterfactuals.

---

## 3. Real Commonplace cases of cross-problem explanatory-reach

If Commonplace’s wager against raw-history harness search is about **explanatory-reach across different problems**, we need concrete episodes where a retained theory note guided an actual system change on a *later, different* problem—not post-hoc citations written in the same commit. A git-chronology scan across `kb/reference/adr/` against `kb/theory/` surfaces three verified multi-month spans:

1. **Primary anchor — Host-language scheduling → Workjig (`ADR 119`) and retiring the 50 MB SQLite review store (`ADR 127`):**
   - *Theory note:* [The practical scheduler is the host language](../../theory/the-practical-scheduler-is-the-host-language.md) (created **2026-05-29**) analyzed LLM orchestration frameworks in general (`select(K)` vs. frozen tool loops) and predicted that ordinary host-language code should own control flow and state `K`, reifying external state *only* when a lifetime mismatch (outliving a process) or capacity mismatch forces it.
   - *Later, different problems it guided:*
     - [ADR 119](../../reference/adr/119-analysis-workers-launch-through-workjig.md) (**2026-10-21**, +145 days) explicitly invokes the May note so `commonplace-analysis` stays ordinary Python calling Workjig, journaling results rather than control position.
     - [ADR 127](../../reference/adr/127-review-runs-as-workflows-over-result-files.md) (**2026-11-10**, +164 days) retires the entire 50 MB SQLite review store (9,217 baselines, 6,947 jobs, 9 superseded ADRs) as `rests-on` the same note: once Python + Workjig owned scheduling, the queue/job/finalizer machinery collapsed, leaving only the exact cross-run lifetime mismatch predicted in May (one hashed result file per note/criterion pair).
2. **Secondary candidate — Retained-results risk trade-off → two unrelated subsystems:** [Checking retained results trades cost against reliance risk](../../theory/checking-retained-results-trades-cost-against-reliance-risk.md) (**2026-06-11**) later framed both [ADR 046](../../reference/adr/046-verbatim-quotes-are-validated-against-their-cited-source.md) (**2026-07-12**, +31 days, deterministic verbatim-quote checking) and [ADR 143](../../reference/adr/143-split-authoring-into-write-edit-and-revise-with-connect-marks.md) (**2026-12-02**, +173 days, `connected:` mark/digest verification in authoring skills).
3. **Secondary candidate — Flat-memory contamination → link-sink proposal archive:** [Flat memory predicts specific cross-contamination failures](../../theory/flat-memory-predicts-specific-cross-contamination-failures-that-are.md) (**2026-02-28**) later guided [ADR 056](../../reference/adr/056-adopted-and-retired-proposals-archive-out-of-the-frontier.md) (**2026-07-25**, +146 days), rejecting in-place status markers for decided proposals because of search-surface contamination and cue dilution.

**Honest evidence boundary:** All three are **human-inclusive** episodes. Git verifies the chronological separation and shows the later ADR applying the earlier theory note’s exact boundary conditions, making `the-practical-scheduler-is-the-host-language.md` → `ADR 119 / ADR 127` a strong real-world illustration of cross-problem reach—not yet an ablated proof that fixed-weight agents alone would retrieve and apply the May note without the operator. That defines the clean counterfactual test: compare fresh agents designing the review-store replacement with and without access to the May orchestration theory note.

---

## 4. Concrete recommendation for `article-needs.md`

### What survives for `kb/articles/can-fixed-weight-ai-agents-sustain-open-ended-progress.md`

1. **Lead the comparison with Niklaus’s positive result, not a straw man.** Grant cleanly that automated harness evolution around a frozen model already raises held-out scores (63.4% → 80.1%), reads traces, forms hypotheses, and transfers executable code fixes across model families—while noting that its outer reflective loop (composition, history digests, validation rules, objective fixes) still ran through human+Cursor git commits. State Commonplace’s narrower wager explicitly: *does keeping explicit explanations and checked abstractions help successors handle different future problems—and question their own evaluation rules—better and more cheaply than raw history plus working code?* Name the rival directly: raw history and working code might already do the job. If the article needs one non-hypothetical cross-problem reach case from Commonplace, `the-practical-scheduler-is-the-host-language.md` → `ADR 119 / ADR 127` is the strongest candidate (stated clearly as human-inclusive, not autonomous).
2. **Sharpen "Replacing a lifetime with a day" with Jones’s distinction.** Human science largely coped with an expanding frontier through *specialization and larger teams* (dividing prerequisites across people). That sharpens the fixed-weight question: how much can we *reduce* what each morning’s session must understand (through unifying explanations and checked abstractions with clear warrant) versus merely *dividing* work across more calls?
3. **Keep the two costs visible** (what the next session must understand vs. what entitles it to rely on skipped work) and **revise the over-narrow line** *"An ordinary domain fix only pays off when similar domain tasks recur"*—a local patch may do little else, whereas a domain explanation, notation, or checked interface can transform later inquiry too; judge by what later work changes, not by whether the original task was labelled "methods."

### What stays in linked theory (not in the article)

- Process-intrinsic directional asymmetry and crypticity ($\Xi, \chi$ in Ellison et al.) vs. observer-relative extraction limits (Epiplexity).
- Formal coding, MDL, and weakness comparisons (Grünwald, Bennett, Schmidhuber).
- Competing philosophies of mathematical explanation (Kitcher, Steiner, Lange) and causal calculus details (Pearl, Woodward).

### What gets cut from the article

- Any implication that harness optimization is score-only search or "shallow code fixes," or that prose automatically equals explanation.
- The second-pass repetition between *Two conjectures* and *Three questions* (merging them frees enough space to add the Niklaus comparison and Jones distinction while keeping the article near ~2,000 words).

---

*Stopping condition met:* All three sections are sourced from existing ingests, primary trace gaps in Niklaus and quote-grounding gaps in Jones are recorded explicitly, and no library files, sources, or articles were edited.
