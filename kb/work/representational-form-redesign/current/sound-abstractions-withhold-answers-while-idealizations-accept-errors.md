---
description: "Proved sound abstractions trade precision for affordability by withholding answers rather than risking false positives, whereas idealized decompositions answer while accepting bounded errors — reversing what zero-tolerance questions accept."
type: types/note.md
traits: [title-as-claim, has-comparison, has-external-sources]
tags: [learning-theory, artifact-analysis, evaluation]
---

# Sound abstractions withhold answers while idealizations accept bounded errors

When tracing a system's exact elementary rules exceeds an inspector's budget, two different simplifications can bring a decomposition back within budget: **sound abstraction** (coarsening the rules while keeping them exact) and **idealization**. Both lose information about the underlying system, so informal descriptions often lump them together as "approximations." They pay for affordability in different ways and carry incompatible warrants.

## Two ways to pay for affordability

A **proved sound abstraction** replaces sets of concrete states or behaviors with coarser summaries whose local rules are checked to cover every concrete result. In [Cousot and Cousot's (1977)](../../../sources/cousot-abstract-interpretation-1977.ingest.md) lattice formulation, "the abstraction a(C) of a concrete context C may introduce some loss of information so that when concretizing again y(a(c)) we may get a larger context" ([Cousot and Cousot 1977](../../../sources/cousot-abstract-interpretation-1977.ingest.md), verbatim), while global consistency guarantees that every reachable concrete state stays inside the abstract result though "the abstract intervretations will not in general be powerful enough to establish the reciprocal." ([Cousot and Cousot 1977](../../../sources/cousot-abstract-interpretation-1977.ingest.md), verbatim).

Consider two programs at point `p`: in program A the integer `x` can be `1` or `3`; in program B it can be `1`, `2`, or `3`. Closed-interval analysis produces `[1, 3]` for both:

- **Is `x > 0` at `p`?** `[1, 3]` answers **yes** for both programs, and the decomposition is exact. Because each abstract instruction rule covers its concrete counterpart (a soundness proof paid once and reused), any run reaching `p` with `x <= 0` would expose a defect in the runtime, the language reference, or the covering proof — never an "exception to price."
- **Is `x = 2` unreachable at `p`?** `[1, 3]` treats A and B alike and therefore returns **no answer**. It withholds an answer rather than guessing.

Solver **widening** makes the same trade at composing time rather than in the abstract domain itself: "Section 9 introduces finite fixpoint approximation methods to be used when Kleené's sequences are infinite, Cousot( 76]. They are shown to be consistent with the abstraction process." ([Cousot and Cousot 1977](../../../sources/cousot-abstract-interpretation-1977.ingest.md), verbatim). Even when an interval could express an exact loop bound, widening jumps to a looser covering interval so iteration terminates within budget — sacrificing answers on tighter bounds while keeping every answered bound exact.

An **idealized decomposition**, by contrast, uses an approximate model of the system whose rules are not proved to cover every concrete execution — such as reading prompt clauses by their conventional English meanings under a model, or summarizing a large codebase with an unproved heuristic mental model. It **gives an answer** to the question while accepting bounded errors, earning warrant only when it meets the four idealization commitments: a declared use and tolerance, named omitted mechanisms, an empirically probed consequence bound, and explanatory dominance ([domain pricing routes an exception to idealization assessment but does not decide it](../../../theory/domain-pricing-routes-an-exception-to-idealization-assessment.md)).

| Simplification | How it fits the budget | Failure mode on hard cases | What a counterexample shows | Accepted by a zero-tolerance question? |
|---|---|---|---|---|
| **Sound abstraction** *(proved covering rules, type/schema invariant, solver widening)* | Merges concrete states or widens fixpoints under a checked covering relation | **Withheld answer:** fails to separate cases the question distinguishes | Defect in the mechanism, its stated rules, or the covering check | **Yes**, whenever the coarse bound still settles the question |
| **Idealization** *(conventional prompt reading, unproved heuristic summary, empirical feature dictionary)* | Replaces reference rules with a simpler approximate model plus probing | **Error (exception):** gives a wrong prediction on cases where omitted mechanisms dominate | An exception to price, or a refutation if unbounded or dominant for the declared use | **No**, because even a bounded exception exceeds zero tolerance |

## Three operational consequences

1. **Zero-tolerance questions separate the two.** A strict security invariant, memory-safety check, or schema guarantee cannot price conceded exceptions, so it rules out idealized decompositions regardless of average accuracy. It still accepts a much coarser proved-sound check (such as a type check, capability boundary, or decoder grammar) whenever that coarse bound suffices to rule out the forbidden state.
2. **One inconclusive analysis does not put the artifact in the opaque class.** When interval analysis `[1, 3]` leaves `x = 2` unanswered, *that* decomposition fails to answer the question. The artifact's [decomposition class](../../../theory/definitions/decomposition-class.md) is opaque for the question and budget only when no other available decomposition (such as tracking small finite sets, or checking a proof certificate; [an inspector reading less than an artifact needs non-reading warrant for the rest](../../../theory/an-inspector-reading-less-than-an-artifact-needs-non-reading-warrant.md)) settles it within budget ([symbolic specification does not guarantee affordable inspection](../../../theory/symbolic-specification-does-not-guarantee-affordable-inspection.md)).
3. **Merged-case test for a proposed coarse representation.** Before adopting a coarser representation or solver schedule, exhibit two concrete cases the coarser form maps to the same summary and ask whether the target decision requires different answers for them — separating precision lost by what the summary can express from precision lost by the solver to finish in time.

## Scope

Sound abstraction requires an identified mechanism and a justified covering relation over its concrete rules. It does not require that users adopted the mechanism as their [governing reference](../../../theory/definitions/governing-reference.md): an inspector can prove what a fixed, inspectable decoder can output whether or not anyone holds it as the standard. Where the consumer is not identified or not fixed (as with an instruction read by whatever model runs), there is nothing to prove a covering relation over. A schema or wrapper around the consumer's output can still enforce a sound coarse bound on what crosses the boundary.

---

Relevant Notes:

- [decomposition class](../../../theory/definitions/decomposition-class.md) — defined-in: the exact and idealized classes this note contrasts, and the opaque class an inconclusive analysis does not by itself establish
- [domain pricing routes an exception to idealization assessment but does not decide it](../../../theory/domain-pricing-routes-an-exception-to-idealization-assessment.md) — contrasts: governs exception-conceding idealizations through declared use, mechanism, bound, and dominance rather than a covering proof
- [an inspector reading less than an artifact needs non-reading warrant for the rest](../../../theory/an-inspector-reading-less-than-an-artifact-needs-non-reading-warrant.md) — extends: checked proxies and proved sound abstractions supply exact warrant without reading every elementary step
- [symbolic specification does not guarantee affordable inspection](../../../theory/symbolic-specification-does-not-guarantee-affordable-inspection.md) — extends: distinguishes an inconclusive coarse check from having no affordable decomposition at all
- [generality bought to avoid counterexamples is paid for in precision](../../../theory/generality-bought-to-avoid-counterexamples-is-paid-for-in.md) — contrasts: defensive vocabulary widening loses precision without earning the covering guarantee that makes formal widening useful
- [Cousot and Cousot, Abstract Interpretation (1977)](../../../sources/cousot-abstract-interpretation-1977.ingest.md) — abstracted-from: supplies the covering concretization, interval merging, and widening fixpoint trade transferred here to general inspection warrants
