---
description: "SCION’s verification team explains how a protocol variant can inherit a proof by meeting stated conditions. The ingest separates that reuse from evidence that later changes cost less to verify."
source: https://arxiv.org/abs/2405.06074
captured: "2027-01-01"
capture: pdftotext
capture_scope: full-source
genre: scientific-paper
snapshot_sha256: 30a2a5ec548190ba395dacf77d749dddd64eadff0ffb8137a499208017db4b29
ingested: "2027-01-01"
occasion: "As a learner accumulates capabilities, when does the organization of earlier work make it affordable to add a capability while preserving earlier ones?"
type: types/ingest-report.md
domains: [SCION, Igloo, Gobra, parameterized proofs]
tags: [constraining, learning-theory]
learning_claims: true
---

# Ingest: Protocols to Code: Formal Verification of a Next-Generation Internet Router

## Classification

The [paper](https://arxiv.org/abs/2405.06074) presents mechanized proofs, reports verification coverage and describes how the team maintained the proofs during development. João C. Pereira and colleagues at ETH Zurich carried out the verification independently of the router implementation team. They report that the developers confirmed all thirteen implementation issues the verification team raised.

## Summary

Pereira and colleagues show how local router checks restrict the paths packets can take across SCION, an Internet architecture. Rather than revise every model for each proposed protocol change, the team adopted a general proof and specified what a variant must establish to inherit its guarantees. The authors describe the proof effort per variant as minimal but do not measure whether successive changes became cheaper to verify. Using the Isabelle/HOL proof assistant, they prove path authorization, valley freedom (no uphill link after a downhill link) and loop freedom under stated assumptions. They show that these properties survive the introduction of a stronger symbolic adversary and the division of forwarding into router and environment operations. Igloo generates a specification of permitted router I/O from the resulting model. After an unchecked manual translation, the team uses Gobra to check independently written Go code against that specification and to check safety, functional correctness and finite packet processing. The authors report five protocol attacks, thirteen implementation issues and a stronger loop guarantee.

## Contribution assessment (our opinion)

The main advance is connecting a network-wide argument to the forwarding behavior of a fixed version of the Go router. Compared with earlier SCION work on single segments in one direction, the paper covers combinations of segments and reaches optimized concurrent code without requiring the developers to generate it from a proof. The authors report that the I/O check caught behavior that testing had missed.

## Quotes

> Our initial formalization would have required laborious modifications to all models in the refinement sequence for each proposed protocol change, in order to evaluate their effects on the security properties. To adapt to (proposed) changes quickly, we instead build on [24, 26], which provide a formalization that is generic and covers an entire class of data plane protocols.
> --- `kb/sources/.snapshots/protocols-to-code-scion-router.md` @ `sha256:30a2a5ec548190ba395dacf77d749dddd64eadff0ffb8137a499208017db4b29` — §7.2, proposed changes

> The proof effort for each instance is minimal and only involves defining the parameters and proving the conditions.
> --- `kb/sources/.snapshots/protocols-to-code-scion-router.md` @ `sha256:30a2a5ec548190ba395dacf77d749dddd64eadff0ffb8137a499208017db4b29` — §7.2, cost per instance

> We then switched to a different mode, where we ported changes in the SCION repository into our code base every week, such that the annotated implementation stayed in sync with the current SCION code base. We fixed the version of the code base prior to the submission in order to have a stable target.
> --- `kb/sources/.snapshots/protocols-to-code-scion-router.md` @ `sha256:30a2a5ec548190ba395dacf77d749dddd64eadff0ffb8137a499208017db4b29` — §7.3, upstream revisions

> The SCION router implementation contains several large functions (e.g., function Run has 96 LoC and prepareSCMP has 101 LoC) for which verification was too slow. Since we did not want to restructure the code or compromise on the verified properties, we designed a new code annotation (called outline statement) that effectively extracts a code segment into a separate function, similar to a code refactoring but only for verification purposes. Analogously to functions, outline statements have pre- and postconditions and are verified separately, such that they split functions into smaller logical parts without actually changing the implementation.
> --- `kb/sources/.snapshots/protocols-to-code-scion-router.md` @ `sha256:30a2a5ec548190ba395dacf77d749dddd64eadff0ffb8137a499208017db4b29` — §7.4, verification-only boundaries

> An additional 12 functions are verified except for a few paths (related to error handling) due to two implementation errors that we detected and reported, but that were fixed too late for us to verify the fix. Another three functions are verified partially because of performance problems of Gobra.
> --- `kb/sources/.snapshots/protocols-to-code-scion-router.md` @ `sha256:30a2a5ec548190ba395dacf77d749dddd64eadff0ffb8137a499208017db4b29` — §6.1, remaining coverage

> Our formalization led us to discover an additional check that routers could perform, which allowed us to prove a stronger loop freedom property. In the original protocol, we could prove that a loop can exist only if there is some compromised on-loop AS. With our improvement, loops can exist only if all on-loop ASes are compromised. The developers implemented our recommendation.
> --- `kb/sources/.snapshots/protocols-to-code-scion-router.md` @ `sha256:30a2a5ec548190ba395dacf77d749dddd64eadff0ffb8137a499208017db4b29` — §6.2, strengthened properties

> Originally, SCION routers checked for valleys only when switching between segments, as it was assumed that the control plane would correctly and securely construct internally valley-free segments. While modeling and carrying out our formal proofs, we noticed that substantially stronger valley- and loop-freedom properties can be achieved if valley checks are also added to the intra-segment forwarding logic.
> --- `kb/sources/.snapshots/protocols-to-code-scion-router.md` @ `sha256:30a2a5ec548190ba395dacf77d749dddd64eadff0ffb8137a499208017db4b29` — Appendix A.2, the additional check

## Connections Found

The paper distinguishes two ways to preserve a guarantee. Across protocol variants, the team uses a general theorem with conditions for each variant (§7.2). Across levels of detail within a protocol, the authors use [program refinement](../theory/definitions/program-refinement.md): they map concrete packets to their abstract counterparts and prove that concrete steps respect the abstract rules. The stronger adversary can submit more packets. What stays restricted is the path along which routers forward a packet, not the set of possible inputs.

Keeping the code current was a separate task. The independent verification team’s annotated copy initially fell behind upstream development. Weekly ports then kept it current until the team froze a version for submission (§7.2, Implementation changes). This illustrates the work of synchronizing two copies, not the defining step of the [live specification strategy](../theory/specification-strategy-should-follow-where-understanding-lives.md): recording consequential interpretations discovered during implementation in a shared specification.

## Learning Claims (our opinion)

The adaptation here belongs to the verification team and developers working with their tools, not to the running router. The team built on a formalization of a protocol family from earlier work (the paper’s references 24 and 26). To apply the theorem to a variant, the team must supply the variable parts, such as a checking function, and prove that they meet sufficient conditions for the result. If a variant falls outside those conditions, it needs a further argument. Filling in parameters cannot extend the theorem’s scope.

One episode illustrates how the team and its tools acted as a [theory builder](../theory/definitions/theory-builder.md). The models state forwarding rules separately from the properties claimed for them. Through the manually translated I/O specification, the model’s send rule guides what Gobra checks at a write call. The team questioned whether checking link order only at segment boundaries gave the strongest protection. They added checks within segments to the model and report that developers adopted the change. The improvement they proved is specific: previously, a loop required at least one compromised network on it; now every network on the loop must be compromised. For the link from model to code and the stronger loop guarantee, see §§4.5, 5.4, 6.2 and Appendix A.2 (snapshot required).

## Extractable Value

1. **Ask what the next change must prove.** For a KB procedure, ask whether meeting a stated obligation for a new branch suffices to preserve the existing guarantees. If not, identify which shared rules or other branches need review. This is a proposed analogy to §7.2, not a proof for prose procedures. [experiment]
2. **Count revision work separately from checking work.** When reviewing a KB change, record what had to be rechecked as well as what changed. The team could adjust annotations locally, yet continuous integration checked the whole implementation on every push (§§5, 7.2). They also changed the checks without changing the code: `outline` annotations split slow functions into separately verified parts, and Gobra filtered out irrelevant assumptions that could overwhelm the solver (§7.4). [quick-win]

## Limitations (our opinion)

The authors omit the detailed parameterization and give no matched costs for applying the same changes under the original and generic designs. They estimate two to three person-years for the Isabelle development and about 2.5 for code verification. Neither those totals nor the reported three-hour Gobra run on a laptop establishes when the investment pays off (§§6.1, 7.2). The same limit matters for an [addressable theory](../theory/definitions/addressable-theory.md): stating assumptions so they can be criticized and revised separately does not tell us how much to recheck after a revision.

The proofs assume an adequate environment model, perfect symbolic cryptography, a correct control plane, trusted tools and execution platform, and library behavior as specified. The manual translation into Gobra is unchecked. The authors count 332 functions as fully verified, including twelve that rely on unproved lemmas relating packet bytes to their logical representation. Outside that count, twelve functions lack checks on some error paths and three are only partially verified because of tool performance. These results do not certify every path in every deployed version. For the full assumptions and coverage breakdown, see §§3.4 and 6.1 (snapshot required).

## Recommended Next Action

Pilot the branch test in item 1 using the [report-exporter example](../theory/specification-strategy-should-follow-where-understanding-lives.md). Add the same format with and without explicit per-format obligations. In both versions, use the same acceptance tests for existing formats and for selection: a JSON-only importer must still get JSON, but a different permitted choice is not a regression. Record setup, review and full rechecking effort separately. If the new branch meets its obligations but the exporter selects a forbidden format, those obligations are insufficient.
