---
description: "Separates the analytic budget lemma that a bounded inspector reads only a part plus prior summaries from the refutable conjecture that every warranted method relies on block-and-interface localization."
type: types/note.md
traits: [title-as-claim]
tags: [learning-theory, artifact-analysis]
---

# An inspector with a budget smaller than the artifact answers from a part and summaries of the rest

An inspector whose reading budget is smaller than an artifact cannot examine the entire artifact. Assuming the budget and artifact size share a reading unit, any answer the inspector produces must come from the subset it reads plus whatever assumptions or summaries it already holds about the unread remainder. That budget identity is an **analytic lemma**, not an empirical conjecture. Its value is diagnostic: it exposes arguments that treat some inspector as needing no abstractions or aggregate concepts as secretly assuming an unbounded budget.

A separate, **universal empirical conjecture** sits on top of that lemma: every affordable, *warranted* inspection method — whether performed by a human, a model call, or a program analyzer — relies on reading material with block-and-interface structure under an independent structural criterion, either in the artifact itself or in a checked proxy artifact such as a proof certificate or an abstraction.

## The analytic budget lemma and its diagnostic use

An inspector with an unlimited budget is the limiting case, not a counterexample. Laplace's demon, which tracks every particle, needs no summaries. A demon able to track every molecule in a glass of water, but no more, still needs aggregate summaries such as temperature for the ocean around the glass.

The lemma's practical work is diagnostic. Claims that a sufficiently strong model or analyzer needs no aggregate concepts often leave the premise *"its budget is at least as large as the system it inspects"* unstated. Stating the budget identity makes clear that a larger budget shifts the granularity at which summaries become necessary without eliminating the need.

For one artifact and one question, inspectors with different budgets operate at different granularities: a larger budget permits a larger examined block or tighter tolerance, while a smaller budget forces smaller blocks and coarser summaries. A different question can change which interactions matter and therefore change the partition itself, not only its fineness — for example, a single codebase partitioned along call-graph boundaries for a control-flow question may require a different partition along shared-state boundaries for a data-ownership question.

## The empirical conjecture: block-and-interface localization

The analytic lemma says only that a bounded inspector omits part of the artifact. Calling whatever subset an inspector happened to read a "block" and the unread remainder "summarized within tolerance" turns necessity into a tautology, because any correct bounded answer — even a lucky guess — constructs its own read/unread split after the fact.

To make the necessity claim falsifiable, the partition must satisfy an **independent structural criterion** checked before the question is answered, and the answer must be **warranted** rather than accidental. A usable criterion is that each checked step references a bounded number of other units, and any relied-on interface summaries exist before the question is answered and are smaller than the material they replace.

Under that criterion, this note conjectures that methods appearing to avoid decomposing the artifact actually relocate local reading rather than bypass it:

- **Proof certificates.** Checking a certificate is local reading of the certificate itself: each step is verified against a bounded number of referenced steps, with the rest of the proof summarized by their verified conclusions — a block-and-interface structure built for the checking question, typically with zero tolerance for unsummarized steps.
- **Abstractions.** An abstraction moves the local reading onto a smaller proxy artifact; it yields a warranted answer only where its omitted dependencies stay within the question's tolerance.

**Need does not imply availability.** The conjecture states what warranted bounded inspection requires, not that a usable structure exists. Where no affordable block-and-interface structure exists for an inspector and question — in the artifact or in an available proxy — the artifact stays opaque to that inspector for that question. An artifact lacking one therefore does not refute the conjecture; an affordable, warranted, correct answer obtained without local block-and-interface reading of any artifact would.

## Hard test cases

Three families of non-local inspection methods directly challenge the empirical conjecture because they answer within tolerance from scattered reads rather than cohesive blocks:

- **Random sampling and statistical estimation.** Estimating an aggregate property of a large dataset or corpus reads scattered units and relies on sampling assumptions rather than a block-and-interface partition.
- **Sublinear property testing and probabilistically checkable proofs (PCPs).** Randomized spot-checks decide global properties or verify proofs from a tiny random query set without reading a coherent module or checking every step sequentially.
- **Execution-based evidence.** Running an artifact and inspecting its outputs examines traces rather than the artifact's structure. Whether sampled execution answers a question or only bounds failure rates determines whether execution can refute the conjecture.

Under the loose outcome-defined reading, all three can be absorbed trivially ("block = the sample, summary = the uniformity assumption"). Under an independent structural criterion, they are genuine candidate counterexamples that have not yet been worked through.

## Scope

- The budget lemma assumes budget and artifact size are measured in a shared reading unit. Where a method compresses reading through a cheaper physical channel (such as hardware-accelerated execution versus line-by-line reading), the relevant comparison is cost in the inspector's actual budget, not raw byte count.
- The empirical conjecture is untested against the hard cases above. Keeping the analytic lemma separate from the empirical conjecture ensures that refuting the structural localization bet does not invalidate the diagnostic budget argument.

## Open Questions

- Can sublinear property testing, random sampling, or PCP verification be reconstructed as block-and-interface reading under an independent structural criterion, or do they refute the universal empirical conjecture and narrow it to deterministic inspection?
- Does sampled execution count as local reading of a trace artifact, or does it establish that behavioral probing escapes structural decomposition whenever bounded-error answers suffice?

---

Relevant Notes:

- [Pre-inspection dependency structure is conjectured to predict where local reading is accurate](./near-decomposability-may-make-local-inspection-affordable.md) — extends: states the converse budget lemma and empirical necessity conjecture alongside the sufficiency conjecture for pre-inspection dependency structure
- [Opacity depends on the inspection question and budget](./opacity-depends-on-the-inspection-question-and-budget.md) — grounds: defines opacity relative to the inspection question and affordable budget that this note's lemma constrains
- [A borrowed term's built-in hedge belongs in explicit claim conditions when its measure stays behind](./a-borrowed-terms-built-in-hedge-belongs-in-claim-conditions.md) — grounds: explains why the necessity claim must separate an analytic tolerance identity from an independently checkable structural criterion
