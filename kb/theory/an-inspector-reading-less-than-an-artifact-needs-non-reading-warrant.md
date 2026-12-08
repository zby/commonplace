---
description: "Separates the analytic budget lemma that reading less than an artifact leaves the unread remainder reliant on non-reading warrant from the deterministic conjecture that non-sampling inspection needs block-and-interface localization."
type: types/note.md
traits: [title-as-claim]
tags: [learning-theory, artifact-analysis]
connected: "2026-12-05"
---

# An inspector reading less than an artifact needs non-reading warrant for the rest

When an inspector's reading budget is smaller than an artifact (measured in a shared reading unit), the inspector cannot read the whole artifact and therefore has no reading-based warrant for the unread remainder. Whatever the answer depends on about that unread part must be warranted by something else: prior summaries, structural assumptions, statistical guarantees, or the question's independence of the unread part. That **budget lemma** is analytic, not empirical. Its practical value is diagnostic: it exposes claims that a powerful inspector needs no abstractions or outside assumptions as quietly assuming an unbounded budget.

A separate, **universal empirical conjecture** sits on top of that lemma — narrowed to deterministic questions that cannot rely on sampling guarantees: every affordable, deterministically warranted inspection method (whether human, model, or static analyzer) relies on reading blocks of a pre-fixed block-and-interface partition, either in the artifact itself or in a checked proxy artifact tied to it.

## The analytic budget lemma and its diagnostic use

An inspector with an unlimited budget is the limiting case, not a counterexample. Laplace's demon, which tracks every particle, needs no outside warrant. A demon able to track every molecule in a glass of water, but no more, still needs non-reading warrant (such as temperature aggregates or independence assumptions) for any question that depends on the surrounding ocean beyond tolerance.

The lemma's main use is exposing hidden premises. Arguments that some future model or analyzer will dispense with abstractions or aggregate concepts silently assume a budget at least as large as the inspected system. Increasing the budget moves the granularity at which non-reading warrant becomes necessary without removing the limit.

For one artifact and one question, different budgets support different granularities: a larger budget permits reading a larger block or meeting a tighter tolerance. A different question can change which dependencies matter and therefore change the partition itself, not only its fineness — for example, one codebase partitioned along call-graph boundaries for a control-flow question may need a different partition along shared-state boundaries for a data-ownership question.

## Why probabilistic methods already refute the unrestricted conjecture

Calling whatever subset an inspector read a "block" and the unread part "summarized within tolerance" makes necessity a tautology, because any bounded answer — even a lucky guess — constructs a read/unread split after the fact. To test whether bounded inspection really requires block-and-interface localization, the conjecture must use the same structural criterion as [the companion pre-inspection conjecture](./pre-inspection-dependency-structure-predicts-accurate-local-reading.md): a partition fixed before the question, cross-block dependencies routed through named interfaces, reads drawn from blocks of that partition, and — when a proxy artifact is checked instead — a verified relation tying the proxy to the artifact (which rules out treating the inspector's own execution trace as a proxy).

Under that criterion, probabilistic and statistical methods already refute an unrestricted universal claim over all bounded inspection:

- **Uniform random sampling** estimates an aggregate over a random-access collection from scattered reads, warranted by random access and concentration bounds rather than by a cohesive block-and-interface partition.
- **Sublinear property testing and probabilistically checkable proofs (PCPs)** establish stated-confidence guarantees from a handful of randomized spot-checks without reading a coherent module or verifying a proof step by step.

Because these methods deliver genuine stated-confidence warrant without block-and-interface structure, any surviving necessity conjecture must be restricted to **deterministically warranted** answers about a specific artifact (where sampling assumptions or probabilistic error bounds are not permitted).

## The narrowed empirical conjecture: deterministic inspection

For questions requiring a deterministic guarantee about a specific artifact, this note conjectures that methods appearing to avoid decomposing the artifact relocate block-and-interface reading onto a checked proxy rather than bypass it:

- **Proof certificates.** Checking a deterministic certificate reads the certificate locally: each step is checked against a bounded set of referenced prior steps, with earlier derivations summarized by their verified conclusions — a block-and-interface partition built for the checking question, typically with zero tolerance for unsummarized steps.
- **Sound abstractions.** A sound abstraction replaces the artifact with a smaller proxy tied to it by a checked soundness relation; answering locally from the abstraction holds only where omitted dependencies stay within tolerance.

**Need does not imply availability.** The conjecture states what deterministic bounded inspection requires, not that a usable structure exists. Where no affordable block-and-interface partition exists for an inspector and question — in the artifact or in a checked proxy — the artifact stays opaque for deterministic inspection. An affordable, deterministically warranted, correct answer obtained without block-and-interface reading of either the artifact or a checked proxy would refute the conjecture.

## Scope

- The budget lemma assumes budget and artifact size share a reading unit. Where a method lowers cost through a faster physical channel (such as hardware execution versus line-by-line reading), the binding comparison is cost in the inspector's actual budget, not raw byte count.
- Probabilistic methods (sampling, property testing, PCPs) are already outside the empirical conjecture's scope as shown above. Keeping the analytic budget lemma separate ensures that any future refutation of the deterministic conjecture leaves the diagnostic budget argument intact.

## Open Questions

- Does execution-based testing count as a counterexample to the deterministic conjecture (when exhaustive over a bounded input domain, or via symbolic execution), or do exhaustive traces exceed the budget whenever block-and-interface structure is absent?
- Are there deterministic global algebraic checks (for example, checksums or invariant-preserving homomorphisms) that answer a specific structural question affordably without decomposing either the artifact or a checked proxy into blocks and interfaces?

---

Relevant Notes:

- [Pre-inspection dependency structure is conjectured to predict where local reading is accurate](./pre-inspection-dependency-structure-predicts-accurate-local-reading.md) — extends: states the analytic budget lemma and the deterministic necessity conjecture complementing the companion note's sufficiency conjecture
- [Symbolic specification does not guarantee affordable inspection](./symbolic-specification-does-not-guarantee-affordable-inspection.md) — grounds: defines opacity relative to the inspection question and affordable budget that this note's budget lemma constrains
- [A borrowed term's built-in hedge belongs in explicit claim conditions when its measure stays behind](./a-borrowed-terms-built-in-hedge-belongs-in-claim-conditions.md) — grounds: explains why the necessity claim must separate an analytic budget lemma from an independently checkable structural criterion
- [A note is an atomic step relative to the check that reads it](./a-note-is-an-atomic-step-relative-to-the-check-that-reads-it.md) — extends: develops the sub-artifact reading-budget constraint into the choice between capping a reviewer's reading budget and bounding the artifact by construction
- [A linked note discharges its own grounding, so a citing note owes representation, not re-grounding](./a-linked-note-discharges-its-own-grounding-so-a-citing-note-owes.md) — extends: instantiates the checked-proxy route in KB citations, where a grounded note replaces re-reading underlying sources when representation is checked
- [An insufficient summary precedes the source rather than replacing it](./an-insufficient-summary-precedes-the-source-rather-than-replacing.md) — extends: states the stopping consequence when a prior summary cannot supply enough non-reading warrant for the task's required reliability
- [Comparing explanation lengths requires fixing the unit vocabulary first](./comparing-explanation-lengths-requires-fixing-the-unit-vocabulary.md) — contrasts: sibling split note contrasting a shared reading unit for budget versus artifact size against fixed-vocabulary explanation-length comparisons
- [Soft degradation can bind before the hard cap even when required evidence fits](./soft-degradation-often-binds-before-the-hard-cap-when-evidence-fits.md) — evidenced-by: qualifies what counts as an LLM inspector's binding budget under the Scope reading-unit caveat even when raw bytes fit the hard context window
- [A five-link cap missed four grounding findings in twelve reviews](../reports/retained/a-five-link-cap-missed-four-grounding-findings-in-twelve-reviews.md) — evidenced-by: qualifies the budget lemma's diagnostic stakes with a bounded Commonplace case where a five-link reader cap hid four findings in unread links 6–16
