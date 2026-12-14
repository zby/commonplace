---
description: "A simulation proof checks one SIGNAL-to-C translation: source guarantees transfer to the generated program only for behavior covered by the observation mapping."
source: https://doi.org/10.1007/BFb0054170
captured: "2026-12-09"
capture: pdftotext
capture_scope: full-source
doi: "10.1007/BFb0054170"
genre: scientific-paper
snapshot_sha256: d83b4d54f6f2b76505b963e630b5e60b76729bf94cd93ccd120e39fc665d4168
ingested: "2026-12-09"
occasion: "What evidence licenses using source code as a checked proxy for a particular translated artifact, for a stated question?"
type: types/ingest-report.md
tags: [evaluation, learning-theory, constraining]
domains: [translation validation, clocked simulation, SIGNAL, compiler verification]
---

# Ingest: Translation Validation

## Classification

Pnueli, Siegel and Singerman's [1998 paper](https://doi.org/10.1007/BFb0054170) gives a sufficient condition for correct translation and works through a generated program. The authors report the proof obligations they checked as part of the SACRES research project.

## Summary

Rather than prove a compiler correct for all inputs, the authors check its output against its input after one translation. Their example models a reactive SIGNAL program and the generated sequential C program as transition systems. At a designated point in each C iteration, clock flags distinguish a present signal from a stored value left over from an earlier iteration. Intermediate C steps map to permitted source idling. The authors report using TLV to check that initial states correspond and that concrete transitions preserve the correspondence under an inductive invariant. Consequently every mapped C history is an observable history permitted by the SIGNAL program. The proposed validator separates the analyzer that finds a proof from the simpler checker that accepts its script.

## Contribution assessment (our opinion)

Checking each output gives a changing compiler a useful alternative to re-establishing a theorem about the compiler itself. The strongest contribution appears to be adapting an existing simulation method to a case where one source step takes several target steps and even signal presence needs interpretation. The worked proof shows how to check more than agreement on selected inputs. It does not show how often a validator can find such a proof for other generated programs or at what cost.

## Quotes

> Rather than proving in advance that the compiler always produces a target code which correctly implements the source code
> (compiler verification), each individual translation (i.e. a run of the compiler) is
> followed by a validation phase which verifies that the target code produced on
> this run correctly implements the submitted source code.
> --- `kb/sources/.snapshots/pnueli-siegel-singerman-translation-validation.md` @ `sha256:d83b4d54f6f2b76505b963e630b5e60b76729bf94cd93ccd120e39fc665d4168` — Introduction: per-run validation instead of compiler verification

> Intuitively, the generated Ccode correctly implements the original SIGNAL program if the sequence of states
> obtained at the designated control location corresponds to a possible sequence
> of states in the abstract system.
> --- `kb/sources/.snapshots/pnueli-siegel-singerman-translation-validation.md` @ `sha256:d83b4d54f6f2b76505b963e630b5e60b76729bf94cd93ccd120e39fc665d4168` — Section 2: correctness as correspondence to a possible abstract sequence (OCR "Ccode" = "C-code")

> T h a t is, C refines A relative to E if applying the mapping I to any concrete
> computation ~ E IICII, we obtain an abstract computation restricted to the
> observable variables E A .
> --- `kb/sources/.snapshots/pnueli-siegel-singerman-translation-validation.md` @ `sha256:d83b4d54f6f2b76505b963e630b5e60b76729bf94cd93ccd120e39fc665d4168` — Section 4.1, gloss of Definition 3 (OCR-garbled symbols: refinement of A by C relative to the interface mapping; every mapped concrete computation is an abstract observable computation)

> Refinement mappings, or more generally simulation techniques
> (see, e.g., [Jon91,LV91]), are the means to inductively prove a semantically defined notion of containment between observable behaviors.
> --- `kb/sources/.snapshots/pnueli-siegel-singerman-translation-validation.md` @ `sha256:d83b4d54f6f2b76505b963e630b5e60b76729bf94cd93ccd120e39fc665d4168` — Section 4.2: simulation proves containment of observable behaviours

> The central observation is t h a t there exists a designated control location in the
> C-code (15 in our example) where the variables of the concrete (target) system
> correspond to their abstract (source) counterparts.
> --- `kb/sources/.snapshots/pnueli-siegel-singerman-translation-validation.md` @ `sha256:d83b4d54f6f2b76505b963e630b5e60b76729bf94cd93ccd120e39fc665d4168` — Section 2: designated control location

> The values of the persistent variables FB, N, and ZN are
> considered to be present only when being at location 15 and if their respective
> clock expressions have the value true.
> --- `kb/sources/.snapshots/pnueli-siegel-singerman-translation-validation.md` @ `sha256:d83b4d54f6f2b76505b963e630b5e60b76729bf94cd93ccd120e39fc665d4168` — Section 3.2, "The observation point": observations depend on location and clocks

> To increase the confidence in the correctness of the validation tool itself, it has been structured into
> an analyzer which produces a proof script and a (rudimentary) proof checker.
> This decomposition enables us to make the proof checker, which is responsible
> for providing the last seal of approval, very simple and almost "verifiable by
> inspection".
> --- `kb/sources/.snapshots/pnueli-siegel-singerman-translation-validation.md` @ `sha256:d83b4d54f6f2b76505b963e630b5e60b76729bf94cd93ccd120e39fc665d4168` — Introduction: analyzer / proof-checker split

> In general, there is no chance of developing an algorithm which, presented with
> arbitrary systems A and C, can automatically construct the needed invariant inv
> and refinement substitution a as well as automatically verify the validity of the
> premises in rule REF. The reason that this is possible in the case of translation
> validation applied to the language SIGNAL is that we rely on some very strong
> assumptions about the connections between A and C, based on the fact that C
> was produced as a result of translation of system A by a code generator of a
> very specific structure and mode of operation.
> --- `kb/sources/.snapshots/pnueli-siegel-singerman-translation-validation.md` @ `sha256:d83b4d54f6f2b76505b963e630b5e60b76729bf94cd93ccd120e39fc665d4168` — Section 5.2: limit of automation (OCR "a" = alpha)

> The detailed algorithm for computing the clock expressions above, and the
> accumulative invariant inv, which is omitted here for lack of space, is described in
> the full version of this paper.
> --- `kb/sources/.snapshots/pnueli-siegel-singerman-translation-validation.md` @ `sha256:d83b4d54f6f2b76505b963e630b5e60b76729bf94cd93ccd120e39fc665d4168` — Section 5.2: construction algorithm omitted

> We have verified all the premises of rule REF, using the TLV proof system of
> [PS96]. The script files, which are omitted here for lack of space, will appear in
> the full version of this paper.
> --- `kb/sources/.snapshots/pnueli-siegel-singerman-translation-validation.md` @ `sha256:d83b4d54f6f2b76505b963e630b5e60b76729bf94cd93ccd120e39fc665d4168` — Section 5.2: what was checked for MUX, scripts omitted

> A more detailed discussion of the proof-checker and the decision procedures
> that were used is saved for the full version.
> --- `kb/sources/.snapshots/pnueli-siegel-singerman-translation-validation.md` @ `sha256:d83b4d54f6f2b76505b963e630b5e60b76729bf94cd93ccd120e39fc665d4168` — Introduction: proof checker details deferred

> The approach described here seems to work in all cases that the source and
> the target programs each consist of a repeated execution of a single loop body,
> and the correspondence between the executions is such that a single loop iteration in the source corresponds to as single iteration in the target.
> --- `kb/sources/.snapshots/pnueli-siegel-singerman-translation-validation.md` @ `sha256:d83b4d54f6f2b76505b963e630b5e60b76729bf94cd93ccd120e39fc665d4168` — Section 6: stated scope of applicability

## Connections Found

The paper gives [program refinement](../theory/definitions/program-refinement.md) a concrete instance of checking the artifact rather than trusting its producer. Here the permitted behaviors are observable histories, not just final outputs: neither program is meant to terminate. The proof supports using the source to rule out a target history only after specifying how that history would appear at the source interface.

## Extractable Value

1. **Check the direction of the question.** A property true of every permitted source history holds for every mapped history of this target. A history merely possible in the source need not occur in the target. Thus even a successful check does not license treating the two programs as interchangeable witnesses. [quick-win]
2. **State when a value counts as an observation.** In MUX the C input variable can still contain the last input when SIGNAL records no input at all. The designated control location and the input clock together make the correspondence meaningful. A source-level answer about input events does not answer a question about every read of the underlying storage. [quick-win]

## Limitations (our opinion)

The theorem concerns the two semantic models. Applying it to actual programs depends on the encodings and on whether the mapped observations capture the property of interest; it does not cover elapsed time or a later translation of the C code to machine code. Section 5.2 derives the mapping and invariant using the generator's predictable loop structure. The authors report checking the MUX obligations, but omit the scripts and detailed construction algorithm. The example therefore supports the proof method without establishing an automatic decision procedure for arbitrary translations.

## Recommended Next Action

Add the MUX example to the “Candidate and checked” section of [Program refinement](../theory/definitions/program-refinement.md) to distinguish a source guarantee that transfers to this target's observed histories from a source possibility that need not occur there.
