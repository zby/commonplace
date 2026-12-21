# Findings from existing Commonplace sources (`compression-abstraction-and-explanation`)

*Prepared by Neon on 2026-12-21.* All findings below distinguish **what is quoted verbatim in the tracked ingest**, **what appears only in ingest summary prose**, and **what remains our inference**.

## Grounding gaps found in existing ingests

Before quoting these passages in published library prose, note four gaps that would need `cp-skill-ground`:
- **No verbatim quotes retained:** `kb/sources/pearl-a-probabilistic-calculus-of-actions-1994.ingest.md` and `kb/sources/explanation-based-generalization-unifying-view.ingest.md` both state `"No source quotes have been retained yet."` Findings below come from ingest summary prose only.
- **Requested sections not quoted verbatim:**
  - `driven-by-compression-progress.ingest.md` does not quote the Introduction on laws/prediction or §2.15 on scientists.
  - `grunwald-mdl-tutorial.ingest.md` does not quote §§2.6.4 or 2.9.3 (log-loss/prequential equivalence and Kolmogorov structure-function details appear in ingest prose only).
  - `optimal-choice-of-hypothesis-is-the-weakest-not-the-shortest.ingest.md` quotes only the Abstract; the counterexample and 8-bit arithmetic tables are in ingest prose only.

---

## 1. Compression, coding, and generalization (`compression-and-reach.md`)

- **Schmidhuber, [Driven by Compression Progress](../../sources/driven-by-compression-progress.ingest.md) (`§2.4`, `§2.6`, `§2.7`, `Appendix A.5`):**
  - *Status:* **Merely uses similar words** for explanation; **entails with an extra premise** a same-history comparison discipline.
  - *Establishes (quoted):* Curiosity/interestingness is the *first derivative* of subjective compressibility (compression progress), not compression performance itself or Shannon surprise (`§2.4`, `§2.6`, `Appendix A.5`). Measuring progress requires comparing old and new compressors on the **identical** history so far (`Appendix A.5`).
  - *Limit:* Observer-relative curiosity objective inside a fixed compressor class; does not define explanation, truth, causal reach, or external task transfer.

- **Schmidhuber, [Formal Theory of Creativity](../../sources/schmidhuber-formal-theory-creativity.ingest.md) (`§II-A`, `§II-B`, `§II-E`, `§III-B–D`, `§V 1A(d), 2A, 2B(a)`):**
  - *Status:* **Entails with an extra premise** extending compression-progress search to internal/mathematical patterns; **challenges** practical whole-history compression evaluation.
  - *Establishes (quoted):* Explicitly extends lossless compression `Cl(p, h(≤ t))` to **results of internal computations**—abstract transformations and purely mathematical laws (`§V 1A(d)`). Warns that whole-history comparison is "in theory the correct thing to do, but sometimes impractical" (`§V 2A`, `§III-B`), that local approximations can miss regression on earlier history (`§V 2A`), and that deterministic regularities remain incompressible if the learner cannot find them (`§V 2B(a)`).
  - *Limit:* Does not establish that compressing internal computations yields *explanatory* proofs or intergenerational transfer.

- **Grünwald, [MDL Tutorial](../../sources/grunwald-mdl-tutorial.ingest.md) (`§1.2.1–1.2.2`, `§1.3`, `§1.4`, `§2.10.2`):**
  - *Status:* **Challenges** treating description length as a language-independent or universal proxy for explanation.
  - *Establishes (quoted):* Idealized Kolmogorov MDL is uncomputable and syntax-dependent at small samples (`§1.2.1`); practical MDL fixes a restricted method `C`, meaning "there will always be some regular sequences which we will not be able to compress" (`§1.2.2`); crude two-part MDL pays `L(H) + L(D|H)` (`§1.3`) and ad hoc `L(H)` codes risk arbitrariness (`§1.4`); under **misspecification**, both MDL and Bayesian inference "may sometimes do a bad job in finding the 'best' approximation" (`§2.10.2`).
  - *Limit:* Conditional prediction strategy relative to a fixed code `C`, not an account of explanatory truth or vocabulary invention.

- **Bennett, [The Optimal Choice of Hypothesis Is the Weakest, Not the Shortest](../../sources/optimal-choice-of-hypothesis-is-the-weakest-not-the-shortest.ingest.md) (`Abstract`):**
  - *Status:* **Challenges** equating syntactic compression with optimal generalization.
  - *Establishes (quoted):* "We show that compression is neither necessary nor sufficient to maximise performance (measured in terms of the probability of a hypothesis generalising)." Under uniformly distributed tasks in a fixed finite language, weakness maximization (larger semantic extension) dominates syntactic brevity (`Abstract`).
  - *Limit:* Bennett’s own optimality is conditional on a uniform task prior over a fixed finite language—reinforcing that proxy optimality depends on both task distribution and representation.

---

## 2. Explanatory reach, depth, and independent testability (`compression-and-reach.md`, `machines-and-pigeonholes.md`)

- **Deutsch, [The Reach of Explanations](../../sources/deutsch-the-reach-of-explanations.ingest.md) (`Ch. 1 glossary` & `after axial tilt example`):**
  - *Status:* **Already states** Commonplace’s philosophical reach concept; **challenges** equating brevity or testability with reach.
  - *Establishes (quoted):* Reach is "The ability of some explanations to solve problems beyond those that they were created to solve," determined by the content itself because a **hard-to-vary** explanation cannot be patched to have a different reach while remaining an explanation.
  - *Limit:* **Not a compression account.** Does not measure description length and gives no quantitative ranking when two equally constrained mechanisms tie on current observations.

- **Popper, [Conjectures and Refutations](../../sources/popper-conjectures-and-refutations.ingest.md) (`Preface p. vii`, `Ch. 1 pp. 36, 51–52`, `Ch. 3`, `Ch. 10 §§XVI–XVIII pp. 239–242`):**
  - *Status:* **Already states** independent testability, depth, corroboration, and Duhem holism; **challenges** equating past-fit compression or repeated tests with progress.
  - *Establishes (quoted):* A new theory must yield "new and testable consequences (preferably consequences of a new kind)" (`Ch. 10 §XVIII p. 241`) and "pass some new, and severe, tests" (`p. 242`); repeating familiar tests yields declining severity (`§XVII p. 240`); deeper explanation deduces an earlier theory from "a more general theory (which should be independently testable)" (`Ch. 3`); tests implicate whole theoretical chunks, though "in quite a few cases" we can localize the responsible premise (`§XVI p. 239`).
  - *Limit:* **Not a compression account.** Philosophical standards without an operational severity measure for prose claims.

---

## 3. Causal composition and invariance (`machines-and-pigeonholes.md`, `compression-and-reach.md`)

- **Pearl, [A Probabilistic Calculus of Actions](../../sources/pearl-a-probabilistic-calculus-of-actions-1994.ingest.md) (*ingest summary prose only — no verbatim quotes yet*):**
  - *Status:* **Entails with an extra premise** (correct DAG + mechanism invariance) how familiar component mechanisms compose to predict an unbuilt arrangement; **challenges** equating observational compression with interventional prediction.
  - *Establishes (per ingest):* Conditioning (observation) and `do(X=x)` (intervention) require different update operators; mechanism-factorized DAGs compose unanticipated joint actions by replacing one local mechanism while holding others invariant.
  - *Limit:* Never validates whether the chosen variables, DAG topology, or mechanism-invariance assumptions hold (e.g., if pump pressure alters drain rate).

- **Peters, Bühlmann & Meinshausen, [Causal Inference Using Invariant Prediction](../../sources/causal-inference-using-invariant-prediction.ingest.md) (`Abstract`, `§1.2`, `§3`):**
  - *Status:* **Entails with an extra premise** (no intervention on target or hidden confounders) that cross-environment stability licenses conservative causal identification; **challenges** treating single-environment fit as causal reach.
  - *Establishes (quoted):* Intersecting predictor subsets whose conditional distribution `Y | X_S` is invariant across environments `e ∈ E` gives conservative error control (`≥ 1 - α`) without knowing how environments arise (`§1.2`, `§3`), **assuming** no intervention hits the target or a hidden confounder. "In the worst case, the set `Ŝ(E)` might be empty" (`§3`).
  - *Limit:* Invariance is assumption- and diversity-dependent; passive or insufficiently varied environments yield an empty set rather than discovery.

---

## 4. Shared derivations, procedures, and operationalization (`machines-and-pigeonholes.md`, `successive-advances.md`)

- **Ellis et al., [DreamCoder](../../sources/dreamcoder-wake-sleep-full-paper.ingest.md) (`abstraction phase eq. 1`, `search`, `evaluation`):**
  - *Status:* **Already states** a worked empirical bridge from MDL compression of shared derivations to reusable executable procedures; **challenges** treating compression alone as sufficient for search or explanation.
  - *Establishes (quoted):* Two-part MDL library refactoring (`abstraction phase`) discovers higher-level routines that **reduce search depth**, paired with a neural recognition model trained in dreaming sleep that **reduces search breadth** (`search`), solving the most held-out tasks across tested domains (`evaluation`).
  - *Limit:* Operates inside a fixed symbolic decomposition without explaining *why* domain laws hold or when primitives/objectives are wrong; compression alone did not solve recognition (search breadth).

- **Mitchell, Keller & Kedar-Cabelli, [Explanation-Based Generalization](../../sources/explanation-based-generalization-unifying-view.ingest.md) (*ingest summary prose only — no verbatim quotes yet*):**
  - *Status:* **Challenges** conflating deductive operationalization with discovering a new abstraction or revising a theory.
  - *Establishes (per ingest):* EBG deductively regresses a goal concept through one proof from a *supplied* complete domain theory to produce an operational sufficient condition. Incomplete, intractable, and inconsistent theories are explicitly left as open problems.
  - *Limit:* Separates **operational compilation** (making existing knowledge faster to use) from both inductive compression and empirical theory revision.

---

## 5. Deep-dive: Meta-Harness & Niklaus (`niklaus-and-commonplace.md`)

- **Meta-Harness ([code-grounded review](../../agent-memory-systems/reviews/meta-harness.md), commit `95175f70`):**
  - *What the proposer actually receives and reuses:* `meta_harness.py` uses **instruction-guided pull** over retained files—not blind score-only search. The Claude Code proposer reads `evolution_summary.jsonl`, `frontier_val.json`, prior candidate Python harnesses (`agents/*.py`), `pending_eval.json` manifests (containing hypotheses/descriptions), and raw execution traces/trajectories (prediction rows, prompt hashes, verifier rewards, costs, turns). Evaluated harnesses do *not* see the outer evolution history.
  - *Implication:* Challenges any caricature that harness evolution lacks trace inspection or hypothesis formation. Trust still rests on fixed benchmark splits and scalar/Pareto frontiers, with no cross-problem explanation store tested outside the benchmark loop.

- **Niklaus, [Don’t Train the Model, Evolve the Harness](../../sources/niklaus-evolve-the-harness.ingest.md) (`lines 19, 103, 209, 211, 270, 272, 274` + ingest summary):**
  - *What the proposer actually received and reused:* Quoted (`line 103`): `"reads the run history, forms a hypothesis, and writes one new mechanism into the harness."` Ingest summary confirms access to prior single-file Python harnesses, dev scores, frontier lineage **and rejected orphans** (`_history_digest()`), execution traces (including causal transcript replay and fix/regression slices), and `pending_eval.json` hypotheses, while `_touched_test()` blocked held-out test access.
  - *What is established (quoted):*
    1. Frozen `DeepSeek-V4-Pro` rose from **63.4% → 80.1%** criterion pass rate and **0% → 5.0%** whole-task success on 100 held-out Legal Agent Benchmark tasks (`line 19`).
    2. Executable code abstractions transferred across model families (`toolcall_json_repair` cleared crashes on `Nemotron-3 Ultra`), while DeepSeek-tuned prompt playbooks hurt tasks Nemotron could already finish (`lines 209, 211`); now integrated into [why a harness function is external predicts its fate across upgrades](../../theory/why-a-harness-function-is-external-predicts-its-fate-across-upgrades.md#evidence-that-qualifies-the-claim).
    3. The promotion-rule bug came from manual mid-run objective drift (cost weight lowered `0.02 → 0.01`) compared against a stale stored incumbent score (`lines 270, 272`); the automated search did not modify the objective (`line 274`).
  - *What remains open for `niklaus-and-commonplace.md`:*
    - Because Niklaus/Meta-Harness *already* inspect traces, form hypotheses, and discover transferable code abstractions, Commonplace cannot distinguish itself by claiming those capabilities.
    - What Niklaus did **not** test is whether an explicit explanation or reusable comparison abstraction measurably helps successors notice and solve *new, different* problems (e.g., changing review rubrics with missing observations) better and more cheaply (counting authoring, retrieval, verification, and human judgment) than raw history + working code—or whether earlier discoveries compound into later search productivity (see [reflective method revision does not compound by construction](../../theory/reflective-method-revision-does-not-compound-by-construction.md) and [repairing a self-induced regression is weaker evidence than an independent fault](../../theory/compounding-is-tested-in-later-improvement-not-by-the-accepting-metric.md#repairing-a-self-induced-regression-is-weaker-evidence-than-an-independent-fault)).

---

## Synthesis across existing sources

Existing Commonplace sources already strongly support the workshop’s negative/discriminating hypothesis: **no single compression measure does all the jobs the research programme article needs.**
- **Curiosity / MDL compression** (Schmidhuber, Grünwald) is code-relative and history-bound; **weakness** (Bennett) beats brevity under uniform priors.
- **Explanatory reach and severe testing** (Deutsch, Popper) are not compression accounts; **causal invariance** (Pearl, Peters et al.) requires structural assumptions beyond observational fit.
- **Procedural compression** (DreamCoder) reduces search *depth* inside a fixed basis while still needing a separate recognition model for search *breadth*; **EBG** compiles supplied knowledge without discovering or repairing theories.
- **Harness evolution** (Meta-Harness, Niklaus) already achieves trace-guided hypothesis formation and transferable code fixes without a separate wiki—making cross-problem successor discovery and cost-accounted explanation reuse the exact open wager for Commonplace.
