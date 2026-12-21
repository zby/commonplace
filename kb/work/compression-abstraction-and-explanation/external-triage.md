# External literature triage (`compression-abstraction-and-explanation`)

*Status:* Triage leads from web search (2026-12-21, Neon). **These are scouting summaries, not verified primary-text attributions.** Commission `cp-skill-ingest` before citing any passage as evidence in a library note.

## Ranked ingest shortlist (highest workshop leverage first)

### Tier 1 — Direct tests of the workshop’s core conjectures

1. **Ellison, Mahoney & Crutchfield (2009), *Prediction, Retrodiction, and the Amount of Information Stored in the Present*** (and companion *Time’s Barbed Arrow: Irreversibility, Crypticity, and Stored Information*, 2009; arXiv open access)
   - **Workshop target:** [One regularity, two directions?](./compression-and-reach.md)
   - **Why ingest first:** Directly refutes a naive "time symmetry of mutual information = equal cost/structure in both directions" claim. Shows that while excess entropy $E = I(\text{Past};\text{Future})$ is symmetric, the internal memory required for optimal forward prediction ($C_\mu^+$) and backward retrodiction ($C_\mu^-$) can differ (**causal asymmetry**), and **crypticity** ($\chi^+ = C_\mu^+ - E$) measures stored state information hidden from future observations.
   - **Strongest value:** Separates symmetric shared information from asymmetric resource/representation requirements for a bounded learner.

2. **Philip Kitcher (1981), *Explanatory Unification*** (and 1989 follow-up *Explanatory Unification and the Causal Structure of the World*)
   - **Workshop target:** [Machines and pigeonholes](./machines-and-pigeonholes.md) & [One regularity, two directions?](./compression-and-reach.md)
   - **Why ingest:** Formalizes the exact "economy of argument patterns" idea (minimizing independent schematic argument patterns + background premises while maximizing derived conclusions). Equally valuable for the **three classic objections** it attracted: (a) gerrymandered/vacuous universal patterns (requiring non-trivial stringency constraints), (b) causal asymmetry (flagpole/shadow), and (c) Strevens’s local-vs-global critique (global unification need not explain a local event).
   - **Access:** Journal paper (1981 *Philosophy of Science*) / book chapter (1989 *Minnesota Studies in the Philosophy of Science*, widely available as university PDFs).

3. **Bialek, Nemenman & Tishby (2001), *Predictability, Complexity, and Learning*** (`https://arxiv.org/abs/physics/0007070`, open access)
   - **Workshop target:** [One regularity, two directions?](./compression-and-reach.md)
   - **Why ingest:** Defines **predictive information** $I_{\text{pred}}(T) = I(\text{Past};\text{Future})$ as the non-extensive part of entropy, proves its scaling distinguishes finite-parameter models (logarithmic in $T$) from nonparametric/infinite-dimensional dynamics (power-law in $T$), and establishes past/future symmetry of predictive vs. postdictive information while bounding what *any* learner can extract—without settling a bounded learner’s extraction cost.

4. **Benjamin F. Jones (2009), *The Burden of Knowledge and the “Death of the Renaissance Man”: Is Innovation Getting Harder?*** (*Review of Economic Studies*, working paper / NBER / Fed summaries accessible)
   - **Workshop target:** [What can the next scientist take for granted?](./successive-advances.md) & [What the research programme article needs](./article-needs.md)
   - **Why ingest:** The primary empirical economics anchor for the "replacing a lifetime with a day" predicament. Shows how an expanding stock of knowledge pushes human innovators toward longer training, narrower specialization, and larger teams—highlighting the exact contrast between *coping by specialization/teamwork* vs. *coping by compression/abstraction that lowers what each successor must understand*.

### Tier 2 — Anchor-case boundaries (causal composition & mathematical explanation)

5. **James Woodward (2003), *Making Things Happen*** (book—extract/ingest targeted chapters on invariance under interventions and modularity, or SEP summary + primary chapter PDF if accessible)
   - **Workshop target:** [Machines and pigeonholes](./machines-and-pigeonholes.md) (the pump-and-drain novel arrangement)
   - **Why ingest:** Supplies the cleanest account of why independently tested component relations transfer to **novel arrangements**: **invariance under interventions** + **modularity** (local intervention on one mechanism without disrupting others). Directly answers *which changes invalidate the inference* (loss of modularity / coupling between pump pressure and drain rate).

6. **Mark Steiner (1978), *Mathematical Explanation*** & **Marc Lange (2017), *Because Without Cause*** (plus SEP *Explanation in Mathematics* `https://plato.stanford.edu/entries/mathematics-explanation/` for map + primary examples)
   - **Workshop target:** [Machines and pigeonholes](./machines-and-pigeonholes.md) (Dirichlet’s pigeonhole principle)
   - **Why ingest:** Separates *valid/short proof* from *explanatory proof*. Steiner tests whether a proof depends on a **characterizing property** that tracks variation across deformations; Lange argues for non-causal explanations by **constraint, symmetry, and unification** that often work precisely *without* specifying localized grounds—giving a sharp boundary against reducing mathematical explanation to either causal invariance or raw proof-length compression.

7. **A. P. Dawid (1984), *Statistical Theory: The Prequential Approach*** (*JRSS Series A*)
   - **Workshop target:** [One regularity, two directions?](./compression-and-reach.md)
   - **Why ingest (lower urgency):** Commonplace already has Grünwald’s MDL tutorial and Elmoznino et al. on prequential coding. Dawid (1984) is worth ingesting mainly to separate *sequential predictive evaluation* (Weak/Strong Prequential Principles) from *coding theory* proper, and to check whether log-loss / coding equivalence requires anything beyond Dawid’s forecasting frame.

### Tier 3 — Historical baseline (likely sufficient via SEP / existing ingests unless a specific citation is needed)

8. **Hempel & Oppenheim (1948), *Studies in the Logic of Explanation*** & **Wesley Salmon (1984), *Scientific Explanation and the Causal Structure of the World***
   - **Workshop target:** [One regularity, two directions?](./compression-and-reach.md)
   - **Triage verdict:** The classic D-N **explanation-prediction symmetry thesis** and Bromberger/Salmon’s **flagpole objection** (deriving flagpole height from shadow length predicts without explaining because causation is asymmetric) are well-known baseline results. Ingesting the SEP survey (`https://plato.stanford.edu/archives/spr2021/entries/scientific-explanation/`) or Hempel & Oppenheim (1948) is useful if we cite symmetry explicitly, but Ellison/Mahoney/Crutchfield + Woodward + Kitcher give much sharper leverage on our specific questions.

## Key takeaway from triage (preliminary, pending primary ingests)

No single literature tradition equates compression, abstraction, and explanation:
- **Information theory / computational mechanics** (Bialek et al., Ellison/Mahoney/Crutchfield) separates *symmetric past–future shared information* from *asymmetric internal state complexity (crypticity)* needed to predict vs. retrodict.
- **Causal interventionism** (Woodward) grounds novel-arrangement reasoning in *invariance under interventions* and *modularity*, not brevity.
- **Unification & mathematical explanation** (Kitcher, Steiner, Lange) shows that even in pure mathematics, *economy of argument patterns* faces gerrymandering and local-explanation objections, and explanatory proofs differ from merely short proofs.
- **Economics of science** (Jones) shows that human civilization largely copes with the accumulating frontier through *specialization and teamwork*, making our conjecture about *abstraction and compression lowering per-successor prerequisites* a sharper, testable alternative rather than a foregone conclusion.
