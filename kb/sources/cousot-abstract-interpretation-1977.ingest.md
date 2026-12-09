---
description: "Cousot and Cousot show what a coarser program analysis must preserve; their examples distinguish information lost by the representation from precision lost by the solver."
source: https://doi.org/10.1145/512950.512973
captured: "2026-12-09"
capture: Ghostscript OCR with column-aware extraction
capture_scope: full-source
doi: "10.1145/512950.512973"
genre: scientific-paper
snapshot_sha256: 8d77d9b384656fcde0df1ced2193dd14b7e93bcb03d1ec0d6cddc93bb66227f1
ingested: "2026-12-09"
occasion: "What does this paper contribute to the representational-form-redesign workshop?"
type: types/ingest-report.md
domains: [abstract interpretation, static semantics, fixpoint approximation, interval analysis]
---

# Ingest: Abstract Interpretation — A Unified Lattice Model for Static Analysis of Programs

## Classification

Patrick Cousot and Radhia Cousot present definitions, proofs and worked analyses in the [1977 ACM Symposium on Principles of Programming Languages paper](https://doi.org/10.1145/512950.512973). The evidence is mathematical rather than a benchmark of competing analyzers.

## Summary

What can a compiler know about a program without running it on every input? Cousot and Cousot start with the set of environments that can occur at each program point. An analysis can replace those sets with simpler objects, such as intervals, provided its answers still cover every reachable environment. The authors give conditions under which checking the interpretation of each elementary instruction suffices to establish that guarantee for the whole program. They distinguish what the chosen objects can express from what an algorithm can compute in finite time. Even with intervals, an upper bound can grow indefinitely during iteration. Widening lets the analyzer jump to an unbounded interval and stop; narrowing can then rule out some of the extra values without excluding a reachable one.

## Contribution assessment (our opinion)

The strongest contribution seems to be a reusable correctness argument across analyses that previously had different justifications. Instead of trusting the resemblance between a calculation on signs or intervals and a calculation on values, an analyst can challenge a particular instruction rule: does it omit a possible concrete result? The local-to-global theorem explains why those checks suffice under the stated order and mapping assumptions. The comparison with earlier data-flow algorithms demonstrates unification, not that every analysis fits or that the resulting solver is faster.

## Quotes

> limits of finite Kleene[52]'s sequences. Section 9 introduces finite fixpoint approximation methods to be used when Kleené's sequences are infinite, Cousot( 76]. They are shown to be consistent with the abstraction process. Practical examples illus-
> --- `kb/sources/.snapshots/cousot-abstract-interpretation-1977.md:111-115` @ `sha256:8d77d9b384656fcde0df1ced2193dd14b7e93bcb03d1ec0d6cddc93bb66227f1` — Section 2 overview, finite fixpoint approximation consistent with abstraction

> a is surjective and y is injective. 6.4 introduces the idea of approximation :the abstraction a(C) of a concrete context C may introduce some loss of information so that when concretizing again y(a(c)) we may get a larger context y(a(C)) = C. Note that
> --- `kb/sources/.snapshots/cousot-abstract-interpretation-1977.md:606-610` @ `sha256:8d77d9b384656fcde0df1ced2193dd14b7e93bcb03d1ec0d6cddc93bb66227f1` — Section 6.1, hypothesis 6.4 on sound information loss under abstraction

> any abstract interpretation I of P, consistent with Igg (Igg < (QO, Y)I) is consistent with the seman- tics of P, which implies : ¥q € Arcs, let tw be the result of 1, {ine 0, di, € I-states | <q,e>=n-state (i,)} => fe « y(Cv(q))} As previously noticed, the abstract intervretations will not in general be powerful enough to establish the reciprocal.
> --- `kb/sources/.snapshots/cousot-abstract-interpretation-1977.md:662-670` @ `sha256:8d77d9b384656fcde0df1ced2193dd14b7e93bcb03d1ec0d6cddc93bb66227f1` — Section 6.1, global semantic consistency without reciprocal completeness

> Let P be a program with a single integer variable, (the generalization is obvious). Environments will be integers (the value of the variable). Contexts are sets of integers (the set of values at some program point). A context el be ce by a closed interval a(S) bounds = will Emin(S), eventually max(S)J. be When -*®or S +™. 1s infinite e y(La, bl) = {x | a <x <b}. The abstract contexts are then, (Cousot[76]) :
> --- `kb/sources/.snapshots/cousot-abstract-interpretation-1977.md:791-799` @ `sha256:8d77d9b384656fcde0df1ced2193dd14b7e93bcb03d1ec0d6cddc93bb66227f1` — Section 7 example, integer sets abstracted as closed intervals

## Connections Found

For the redesign workshop, the paper gives a formal comparison case for [the distinction between generality and precision](../theory/generality-bought-to-avoid-counterexamples-is-paid-for-in.md). An interval can admit impossible values and still answer a bounds question correctly. What earns that loss is a stated guarantee: no reachable value was excluded. Broader wording earns no corresponding guarantee merely by covering more examples. The paper also supplies the starting point for [Amato et al.’s change to the solver schedule](./efficiently-intertwining-widening-narrowing.ingest.md): the 1977 interval example narrows *after* widening, whereas the later solver can narrow before a coarse result propagates further. That is a change in how the representation is used, not in what an interval means.

## Extractable Value

1. **Compare forms by the question they leave answerable.** Section 7 places constant propagation and sign analysis on incomparable branches. A sign analysis can retain positivity where the exact constant varies; a constant analysis can distinguish two different positive constants where signs cannot. For a proposed redesign, give a pair of cases the new form merges and ask whether the intended user must distinguish them. A change of notation alone need not merge any cases. [quick-win]
2. **Locate the loss before changing the form.** An interval spanning 1 and 3 cannot express that 2 is absent. By contrast, the interval in §§9.2–9.4 *can* express the exact loop exit value, 101. Widening loses its finite upper bound; narrowing recovers it in this example. The first loss calls for a different representation if the gap matters; the second need not. [quick-win]

## Limitations (our opinion)

The soundness result relates specified interpretations of the same program. It requires a meaning for each abstract value and a check that each abstract operation covers the corresponding concrete results. It does not show that prose, a schema and executable code have those relationships, or that one should replace another. Even within the model, soundness is not usefulness: an interval containing every integer is safe but cannot justify removing an array bounds check. The exact recovery of 101 is not a general guarantee of narrowing. For proof details, consult §6 and the appendix of the original paper; OCR obscures several inequality signs.

## Recommended Next Action

Add one worked comparison to the representational-form-redesign workshop: take two cases that a proposed form treats alike and show whether the intended decision requires different answers.
