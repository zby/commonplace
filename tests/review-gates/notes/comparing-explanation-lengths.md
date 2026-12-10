---
description: "Uses Grünwald's crude two-part MDL as a qualitative explanation-length proxy, showing why explanation-length comparisons hold only relative to a fixed unit vocabulary (or a common code that charges for each vocabulary)."
type: types/note.md
traits: [title-as-claim, has-external-sources]
tags: [learning-theory, artifact-analysis]
---

# Comparing explanation lengths requires fixing the unit vocabulary first

When estimating how much material an inspector must explain to answer a question about an artifact, [Grünwald's](../../../kb/sources/grunwald-mdl-tutorial.ingest.md) crude two-part minimum description length (MDL) principle provides a qualitative **explanation-length proxy** (one component of inspection cost, separate from finding or checking an explanation): "The best point hypothesis H ∈ H(1) ∪ H(2) ∪ . . . to explain the data D is the one which minimizes the sum L(H) + L(D|H), where • L(H) is the length, in bits, of the description of the hypothesis; and • L(D|H) is the length, in bits, of the description of the data when encoded with the help of the hypothesis." ([Grünwald, 2004](../../../kb/sources/grunwald-mdl-tutorial.ingest.md), verbatim).

Mapped onto local inspection, the data D is the question-relevant behavior or observations the inspector must account for, the hypothesis H is the examined block together with its interface summaries, and the residual L(D|H) is the question-relevant behavior left unexplained by that block-and-interface account (unsummarized cross-block effects and exceptions). In [the English prompt-approximation case](../../../kb/theory/english-can-approximate-a-model-defined-prompt-language.md), H is the coarse English account of the prompt's clauses and the residual records observed model behavior that the English account misses.

Both terms in `L(H) + L(D|H)` do necessary work. An account that leaves low or zero residual can still be expensive to describe when it lists each case separately instead of reusing shared structure. In Elmoznino and colleagues' complexity-based account of compositionality — formulated in terms of Kolmogorov complexity rather than Grünwald's crude two-part code — a semantics function `f` mapping discrete symbol sequences (sentences) to representations whose clusters share no structure can keep prediction error low yet act as a lookup table that "does not leverage the internal structure (i.e., words and their ordering) in the sentence to achieve a more compressed mapping. The resulting description length of f would be equal to the size of the lookup table, which would grow exponentially with the sentence size" ([Elmoznino et al., 2024](../../../kb/sources/complexity-based-theory-of-compositionality.ingest.md), verbatim). That exponential cost holds relative to a word-level vocabulary; under a vocabulary whose primitive units are whole sentences, the table would look cheap, illustrating why the unit vocabulary must be fixed first. Low or zero residual therefore does not establish a compact or reusable explanation on its own.

## Within one vocabulary versus across vocabularies

Practical MDL is always defined relative to a chosen description method C. Grünwald requires C to be "restrictive enough so that for any data sequence D, we can always compute the length of the shortest description of D that is attainable using method C" ([Grünwald, 2004](../../../kb/sources/grunwald-mdl-tutorial.ingest.md), verbatim), often guided by prior knowledge of the domain. For artifact inspection, C corresponds to the vocabulary of units exposed by a consumption path (source statements, prompt clauses, runtime kernels). Because different paths expose different units, the same artifact carries different explanation lengths under different paths — matching [representational form](../../../kb/theory/definitions/representational-form.md)'s rule that opacity is path-relative.

Grünwald cautions that an ad hoc hypothesis code is easily skewed because the length of a fixed hypothesis "can be very large under one code, but quite short under another, our procedure is in danger of becoming arbitrary." ([Grünwald, 2004](../../../kb/sources/grunwald-mdl-tutorial.ingest.md), verbatim). Given this proxy, two analytic rules follow for comparing explanation lengths:

- **Within one unit vocabulary:** Fixing the unit vocabulary beforehand prevents moving the goalposts mid-comparison, so the comparison is consistent *relative to that chosen vocabulary* (it does not remove the underlying choice of vocabulary).
- **Across different unit vocabularies** (for example, when comparing a low-level runtime path against a coarse semantic abstraction): a direct comparison is undefined unless both sides are expressed under a common code fixed in advance that also charges for describing each vocabulary — such as the dictionary or abstraction mapping that defines its units.

Elmoznino and colleagues mark the analogous split for symbolic representations, distinguishing an "intrinsic language of the representation, in the sense that this language enables optimal compression" ([Elmoznino et al., 2024](../../../kb/sources/complexity-based-theory-of-compositionality.ingest.md), verbatim) from an "externally defined" ([Elmoznino et al., 2024](../../../kb/sources/complexity-based-theory-of-compositionality.ingest.md), verbatim) symbolic vocabulary: accounting for observations given supplied units differs from choosing the vocabulary itself, where an apparently short rule can hide its cost inside an expensive dictionary.

In practice, this separates prepaid vocabularies from newly constructed ones. A reader who already knows a notation's syntax gets its unit boundaries without discovery work, while conventional meanings and execution behavior are separate holdings. By contrast, constructing a new feature dictionary over weights must be paid for in full up front, though once validated for an input domain that obtaining cost can be reused across questions on that domain.

## Limits of the proxy

- **Relative to the chosen vocabulary.** Even when held fixed, an ad hoc unit vocabulary remains an arbitrary choice; a ranking that holds under one unit vocabulary can flip under another.
- **Upper bound, not minimum.** A found explanation and its residual give only an upper bound on the shortest description available in C. Practical MDL achieves a computable minimum by restricting the code class C; an ad hoc search that keeps the shortest explanation found so far need not reach it.
- **Explanation length is not total inspection cost.** Description length is only a qualitative proxy for how much there is to explain. It does not measure the work of *finding* a useful partition or *checking* that its interface summaries hold, and no calibrated relation between explanation length and total inspection effort is established here.
- **Not computed by the KB.** Commonplace computes neither description length nor search-and-verification cost. The proxy's practical role is keeping informal cost comparisons honest about what they hold constant.

## Open Questions

- **Time-bounded compressibility versus inspection cost.** The [epiplexity](../../../kb/sources/from-entropy-to-epiplexity-rethinking-information-computational.ingest.md) ingest's time-bounded description length is the closest formal neighbor that incorporates observer compute bounds. A [worked comparison](../../../kb/notes/epiplexity-by-example-what-entropy-and-complexity-miss.md) illustrates how entropy, shortest description, and time-bounded epiplexity can distinguish different properties of the same inputs. Whether inspection cost and time-bounded compressibility measure one quantity or two remains open.

---

Relevant Notes:

- [Pre-inspection dependency structure is conjectured to predict where local reading is accurate](../../../kb/theory/pre-inspection-dependency-structure-predicts-accurate-local-reading.md) — extends: supplies the qualitative explanation-length proxy for the block-plus-interface material examined during local inspection
- [Symbolic specification does not guarantee affordable inspection](../../../kb/theory/symbolic-specification-does-not-guarantee-affordable-inspection.md) — grounds: defines inspection cost relative to question, consumption path, and budget
- [Representational form](../../../kb/theory/definitions/representational-form.md) — defined-in: names the notation, not the inspector's choice of unit vocabulary
- [Addressability grain, not compression ratio, sets a matched selective-read floor](../../../kb/theory/addressability-grain-sets-a-matched-selective-read-floor.md) — contrasts: contrasts whole-account explanation length (`L(H) + L(D|H)`) across block-and-interface partitions against raw addressed-unit read volume for one matched selective unit, both requiring a fixed common comparison basis
- [An inspector reading less than an artifact needs non-reading warrant for the rest](../../../kb/theory/an-inspector-reading-less-than-an-artifact-needs-non-reading-warrant.md) — contrasts: sibling split note separating the shared-reading-unit budget lemma and deterministic necessity conjecture from this qualitative explanation-length proxy
- [Learning inside a fixed decomposition inherits its mistakes](../../../kb/theory/learning-inside-a-fixed-decomposition-inherits-its-mistakes.md) — extends: develops why holding a unit vocabulary `C` fixed leaves omissions and ranking flips induced by `C` itself outside what internal comparison can test or repair
- [Grünwald, A tutorial introduction to the minimum description length principle](../../../kb/sources/grunwald-mdl-tutorial.ingest.md) — abstracted-from: crude two-part MDL, restricted computable description methods, and the arbitrary-L(H) warning
- [Elmoznino et al., A Complexity-Based Theory of Compositionality](../../../kb/sources/complexity-based-theory-of-compositionality.ingest.md) — evidenced-by: bounds low-residual accounts — a lookup table achieves low prediction error while incurring description length that grows exponentially with sentence size because it reuses no internal structure
