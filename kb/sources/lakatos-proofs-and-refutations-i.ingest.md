---
description: "Lakatos's 1963 dialogue, Part I: a proof decomposes a conjecture into lemmas, local and global counterexamples criticize different things, and surrender and monster-barring are rejected; lemma-incorporation is only announced"
source: https://matthewjbrown.net/teaching-files/hps/lakatos.pdf
captured: "2026-12-16"
capture: pdftotext
capture_scope: full-source
genre: scientific-paper
snapshot_sha256: 1efabd579a2ab2555a72bead5272672aeb4c1987933ca98765a609470bba79b7
ingested: "2026-12-16"
occasion: "kb/work/decomposition-and-search asks what diagnosing a failure adds beyond varying and selecting parts, and its main case (kb/work/decomposition-and-search/criticism.md) is a failure where every part of a procedure kept its stated promise and the conclusion still failed, because the inference connecting them was unsupported. Report what Lakatos says a counterexample does to an argument that has parts: the distinction between local and global counterexamples, what a counterexample that refutes the conclusion but none of the stated lemmas reveals, the method of lemma-incorporation, and the responses he contrasts it with (surrender, monster-barring, exception-barring, monster-adjustment). Say which of these this part of the text actually covers and which belong to later parts not captured. Say where the account supports or limits the claim that examining the parts of an argument turns a failure of the whole into a reason about a specific assumption."
type: types/ingest-report.md
learning_claims: true
domains: [proofs-and-refutations, local-and-global-counterexamples, monster-barring, proof-analysis]
tags: [discovery, learning-theory]
---

# Ingest: Lakatos, Proofs and Refutations (I)

## Classification

A peer-reviewed article in *The British Journal for the Philosophy of Science* (vol. 14, no. 53, May 1963, pp. 1–25). Its argument is a philosophical case study written as a classroom dialogue. Its evidence is the history of the Euler polyhedron conjecture, documented in footnotes that cite the primary mathematical literature from Euler (1750) to de Jonquières (1890). The dialogue is, in Lakatos's words, a rationally reconstructed history; the footnotes carry the real one.

Author: Imre Lakatos, then at the London School of Economics. The paper was first read in Popper's seminar in 1959 and is dedicated to Pólya and Popper. This is Part I of four; it ends with "(to be continued)".

## Summary

Lakatos argues that informal mathematics grows by improving guesses through proofs and refutations, not by accumulating established theorems. A class conjectures that V − E + F = 2 for all polyhedra. The Teacher offers Cauchy's proof in three steps: stretch the polyhedron flat after removing a face, triangulate the network, remove the triangles one by one. He redefines "proof" as a thought-experiment that decomposes the conjecture into lemmas and so gives criticism more targets; it does not guarantee truth. Section 3 defines a local counterexample as one that refutes a lemma and a global counterexample as one that refutes the main conjecture. A counterexample that is local but not global criticizes the proof, not the conjecture, and the Teacher answers it by replacing the false lemma, three times over. Section 4 introduces global counterexamples: the hollow cube, twin tetrahedra, the star-polyhedron ("urchin"), the picture-frame and the cylinder. Two responses are played out. Gamma's surrender abandons the conjecture and the proof together. Delta's monster-barring keeps the conjecture by redefining "polyhedron" and its defining terms after each counterexample (Defs. 1 to 6). The Teacher rejects both: surrender discards a decomposition that may still be interesting, and monster-barring is always ad hoc. Exception-barring, monster-adjustment and lemma-incorporation appear only in the table of contents. So does section 5, on counterexamples that criticize the proof in a further way.

## Contribution assessment (our opinion)

The problem is important: how informal mathematical knowledge improves, and what a proof does when its conclusion can still be refuted. Formal accounts of proof leave that question out, and Lakatos says so in the Introduction. Part I contributes two things that stand without the later parts. The first is the reinterpretation of proof as decomposition into criticizable subconjectures. The second is the local and global vocabulary, which separates criticism of an argument from criticism of its conclusion. It also names monster-barring and documents it from the historical record, which makes a common defensive move recognizable. Our guess is that the significance is high. The basis is our background knowledge that the series became a standard reference in the philosophy of mathematics; this ingest did not survey that literature. The positive method, lemma-incorporation, is announced but not argued in this part, so Part I alone demonstrates mostly the negative half: which responses fail and why. The support is one reconstructed case. That narrows the claim's scope and does not undermine the distinctions themselves, which can be checked against any argument that has parts. The paper credits Pólya's heuristic and Popper's critical philosophy as its background, so originality lies in carrying them into the phase of proving, which Lakatos says Pólya did not treat.

## Quotes

> TEACHER: This decomposition of the conjecture suggested by the proof opens new vistas for testing. The decomposition deploys the conjecture on a wider front, so that our criticism has more targets. We now have at least three opportunities for counterexamples instead of one!
> --- `kb/sources/.snapshots/lakatos-proofs-and-refutations-i.md:753-758` @ `sha256:1efabd579a2ab2555a72bead5272672aeb4c1987933ca98765a609470bba79b7`

## Connections Found

For the occasion, this source is a partial technical basis. It supplies the primary definitions of local and global counterexamples and the first two rejected responses. It does not supply the case the occasion's main example needs: a counterexample that refutes the conclusion and none of the stated lemmas. That case and lemma-incorporation belong to later parts.

Within the KB, the source is a precedent for [addressable theory](../theory/definitions/addressable-theory.md). The comparison basis is whether decomposition creates separately criticizable parts. The Teacher's proof does: three lemmas, each open to its own counterexample. The dialogue also shows something the definition does not discuss: attacking one lemma changes the lemma list, and the third revision removes the instruction the proof originally gave. The local-but-not-global counterexample is a concrete case for [theory warrant tracked at the finest granularity evidence licenses](../theory/theory-warrant-tracked-at-the-finest-granularity-evidence-licenses.md): Gamma's interior triangle defeats one lemma and leaves the conjecture untouched for the cube. Lakatos does not discuss warrant tracking, so this is an adjacent illustration, not support.

The source is independent historical evidence for [narrowing bought to survive review is paid for in content](../theory/narrowing-bought-to-survive-review-is-paid-for-in-content.md). Delta's definitions each exclude one counterexample, and Alpha names the limit, Def. P, which defines a polyhedron as whatever satisfies the formula. Alpha's complaint is that the conjecture "has turned into a poor convention". Lakatos calls the move ad hoc; he does not analyse the content cost in this part.

It also resolves a caveat in the [How to think in writing ingest](./how-to-think-in-writing.ingest.md), which warned against attributing the local and global terminology to Lakatos unchecked. The terms are Lakatos's, defined in section 3. They concern lemmas against the main conjecture; Karlsson applies them to premises against conclusions in prose. Compared with the [Popper, Logic of Scientific Discovery ingest](./popper-logic-of-scientific-discovery.ingest.md) on defending a claim by redefinition, Popper gives the rule against conventionalist stratagems and Lakatos gives a named, historically documented instance of breaking it.

One connection has a limit. [Claim modality is the inference form of the refuter](../theory/claim-modality-is-the-inference-form-of-the-refuter.md) mentions "Lakatos's anomaly". Part I does not contain that concept. It supports only the narrower points that one global counterexample refutes a universal conjecture and that the refutation depends on agreed meanings of the terms.

## Learning Claims (our opinion)

**Mechanism on the source's terms.** A problem leads to a naive conjecture. A proof then decomposes the conjecture into lemmas. Counterexamples criticize either a lemma or the conjecture. The response to a counterexample decides whether knowledge improves: replacing a false lemma keeps the criticism's result, while redefining terms to exclude the case does not. Lakatos claims this pattern, not the accumulation of proved theorems, is how informal mathematics grows.

**Mapping onto the theory builder conditions.** The system judged is the reconstructed classroom, with the footnoted mathematical community behind it. See [theory builder](../theory/definitions/theory-builder.md).

- Localized content: met, and at a finer grade than the minimum. The proof's steps are stated lemmas that participants refer to by number. The evidence is strong for the dialogue, which is constructed to show this.
- Consumption: partly shown. The lemmas are instructions for a thought-experiment, and Kappa observes that the third version of lemma 3 no longer tells anyone which triangle to remove. A change in a part's content changed what could be done with it. The text gives this one instance.
- Content-directed criticism: met. The Teacher rules that suspicion is not criticism and a counterexample is. Each counterexample is aimed at a named lemma or at the conjecture.
- Iteration: met within the dialogue. Lemma 3 goes through three versions and "polyhedron" through six definitions, each a response to the previous round.

**Persistence.** The footnotes show results persisting across decades in print, and also failing to persist. By Lakatos's account, Lhuilier published the picture-frame in 1812–13, and Grunert (1827) and Poinsot (1858) did not know it. Persistence in the historical community was partial.

**Learning and improvement come apart.** Both lemma replacement and monster-barring are retained changes that alter later behaviour, so both count as learning in our sense. Lakatos's contribution is a criterion for telling them apart that does not depend on whether the claim survives. Monster-barring keeps the conjecture true and reduces what it says. This matches our distinction between acceptance and improvement, and it adds a named failure pattern with a history. Whether lemma replacement improved the proof is disputed inside the text: Kappa says the patched lemma is less plausible and the thought-experiment has disappeared, and the Teacher answers that sophisticated conjectures matured in criticism may hit on the truth. The source leaves that open.

**Fixed decomposition.** All criticism in Part I works inside Cauchy's decomposition. The Teacher says he expects at least one subconjecture to be false when the conjecture is false. That expectation holds only if the stated lemmas are the complete set of assumptions. Part I states it and does not test it. An assumption the proof uses without stating it lies outside what local criticism can reach, as in [learning inside a fixed decomposition inherits its mistakes](../theory/learning-inside-a-fixed-decomposition-inherits-its-mistakes.md). The outline shows Lakatos takes this up in section 5. The mapping to our account therefore stays partial until that part is read.

**Evidence strength.** One case, reconstructed by the author to exhibit the pattern. The historical footnotes show that the moves occurred. They do not show how often criticism of a decomposed argument finds the faulty part.

## Extractable Value

1. **Coverage boundary for the occasion's five topics** -- Part I's dialogue covers the local and global distinction (section 3), surrender (4a) and monster-barring (4b). Exception-barring (4c), monster-adjustment (4d) and lemma-incorporation (4e) appear only as headings in the table of contents. The case the occasion cares most about, a counterexample that refutes the conclusion and no stated lemma, is not in the dialogue. Section 5's heading is truncated in the capture; from background knowledge, not from this snapshot, it concerns counterexamples that are global but not local. No claim about these four topics can be grounded here. [just-a-reference]

2. **What a counterexample does to an argument with parts, as Part I states it** -- A local counterexample that is not global criticizes the proof and leaves the conjecture standing: the conjecture may be true while the proof fails to prove it. A global counterexample criticizes the conjecture and not necessarily the proof. The proof keeps its value as a decomposition even when the conjecture is false. This gives the occasion a primary-text statement that a failure of the whole and a failure of a part are different findings with different targets. [quick-win]

3. **Support: one global failure traced to one stated assumption** -- The hollow cube is both global and local. It gives V − E + F = 4, and Alpha names the lemma it breaks: the nested cubes cannot be stretched flat after removing a face, so lemma 1 fails. Here the parts turn "the conjecture is false for this solid" into "the stretching assumption fails for this solid". That is the occasion's claim in a single worked instance. [quick-win]

4. **Limit: the localization rests on an untested completeness assumption** -- The Teacher expects a false conjecture to have at least one false subconjecture. Part I never checks this against the later counterexamples. The twin tetrahedra, the urchin, the picture-frame and the cylinder are argued only as questions about the word "polyhedron"; no one asks which lemma each breaks. The occasion's main case, where every stated part holds and the conclusion fails, is the case in which that expectation is wrong for the lemma list as written. Part I neither supports nor refutes the claim for that case. [deep-dive]

5. **Limit: repairing the located part can empty it** -- The third version of lemma 3 says the triangles can be numbered so that removing them in order leaves V − E + F unchanged. Kappa first mocks it as near-tautology, then objects that it asserts an order without constructing one, so the thought-experiment is gone. A failure can become a reason about a specific assumption, and the repair can still convert that assumption into a restatement of what was to be shown. The check is whether the revised part still tells the reader how to do the step. [experiment]

6. **Limit: a counterexample localizes only under agreed terms** -- The Teacher concedes that refutation by counterexample depends on the meaning of the terms, and that he had assumed the extension of "polyhedron" was familiar. Each of Delta's definitions moves the failure out of the argument and into the vocabulary. Examining the parts yields a reason about an assumption only after the participants fix what counts as an instance. [quick-win]

7. **Monster-barring as a named, sourced repair escape** -- The Teacher's definition: any counterexample can be eliminated by an ad hoc redefinition of the term, of its defining terms, or of their defining terms. The limit case is Def. P. This is a primary source for the KB's narrowing-by-redefinition account, with historical instances (Jonquières, Möbius, Baltzer, Schläfli) in the footnotes. [quick-win]

8. **Gamma's argument for keeping the exceptional cases** -- To understand the ordinary case, study it in its critical state. Counterexamples dismissed as monsters may be "hopeful monsters". This is an argument, by biological analogy, for treating a hard counterexample as information about the structure and not as noise. It is context-bound: the dialogue asserts it and does not test it. [just-a-reference]

9. **The decomposition is a product of the proof, not of the conjecture** -- The Teacher notes that the proof embeds a conjecture about solids in a theory of rubber sheets that its originators never imagined. The parts available for diagnosis depend on which proof was chosen. A different proof would give different lemmas and different local counterexamples. [just-a-reference]

## Limitations (our opinion)

The source is one quarter of a serial paper. The capture is the full text of Part I, so `capture_scope` is accurate for the article, but the argument it opens is not complete here. The positive method is promised and withheld. Any statement of what Lakatos concludes about hidden lemmas, lemma-incorporation, exception-barring or monster-adjustment needs the later parts.

The capture is lossy. Figures are scrambled, and many lines in the Introduction, the table of contents and several footnotes are cut off at the right edge. The section 5 heading is among the truncated lines, so its wording cannot be confirmed from this snapshot. The dialogue text of sections 3 and 4 is mostly intact.

What was not tested: the account rests on one case, chosen and reconstructed to display the pattern. The dialogue's participants are devices; the Teacher wins exchanges because the author wrote them. The footnotes establish that monster-barring definitions and the counterexamples occurred in the literature. They do not establish that the dialogue's ordering matches the historical order, and Lakatos does not claim it does. No rival account of the same history is considered in this part, for example that definitions were tightened for reasons other than protecting the conjecture.

The Teacher's verdict against monster-barring is weaker than it reads. He says counterexamples deserve more respect and gives no test for when excluding a case is legitimate. The KB's [domain pricing](../theory/domain-pricing-routes-an-exception-to-idealization-assessment.md) note addresses that decision; Lakatos in Part I does not. The claim that a decomposition "might still be interesting" when the conjecture is false is asserted with the Columbus analogy and not yet shown.

The transfer from mathematical proof to procedures and prose arguments is ours, not Lakatos's. In his case a counterexample is a constructible object that anyone can count. In an argument about an empirical procedure, establishing that a part "kept its promise" is itself fallible, which adds a step his account does not need.

## Recommended Next Action

Capture and ingest the continuation of the series through section 5, starting with "Proofs and Refutations (II)" (*BJPS* vol. 14, no. 54, 1963), before the decomposition-and-search workshop cites Lakatos for lemma-incorporation or for what a counterexample reveals when it refutes the conclusion and no stated lemma. Which later part carries section 5 is not established by this snapshot; check each part's opening outline.
