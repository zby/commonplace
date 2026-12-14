---
description: "A description-length test distinguishes reusable parts from a lookup table; its symbolic languages clarify what an explanation-length comparison takes as given."
source: https://arxiv.org/abs/2410.14817
captured: "2026-12-08"
capture: pdftotext
capture_scope: full-source
genre: scientific-paper
snapshot_sha256: 7f00a769cde18f29da67a84d6de44b90c4de0888b97758dfd7af8e6964c06734
ingested: "2026-12-08"
type: types/ingest-report.md
tags: [evaluation, learning-theory]
learning_claims: true
domains: [representational compositionality, Kolmogorov complexity, prequential coding, iterated learning]
---

# Ingest: A Complexity-Based Theory of Compositionality

## Classification

In this [research preprint](https://arxiv.org/abs/2410.14817), Eric Elmoznino, Thomas Jiralerspong, Yoshua Bengio and Guillaume Lajoie (Mila and Université de Montréal) propose a formal definition and test its consequences on synthetic representations and language data.

## Summary

A lookup table can decode every message correctly without using any of its parts. The authors therefore charge for the decoder as well as for its errors. They define compositionality as the ratio of the shortest description of a set of representation samples `Z` to the shortest description given discrete symbol sequences `W`. The denominator pays for the decoding rule and the bits needed to correct its predictions. For the intrinsic score, the sequences, their probability model and the decoder are chosen together to minimize total description length, not to maximize the ratio. A separate score takes the messages as given. The paper checks the intrinsic definition on known lookup-table and grammar generators. It estimates only the supplied-message score for emergent languages and translated image captions; it does not recover the intrinsic parts of an unfamiliar neural representation.

## Contribution assessment (our opinion)

The strongest advance over reconstruction error alone is that two equally accurate accounts can now make different predictions about compositionality: a rule that reuses word meanings costs less to specify than a separate entry for every sentence. The synthetic comparisons discriminate this proposal from topological similarity, a correlation between pairwise distances: at fixed output dimension, lengthening sentences in the word-lookup generator raises the proposed score while lowering that correlation. This makes the definition useful for testing what a metric rewards. Its significance as a predictor of successful action on unseen combinations remains open.

## Quotes

> In such a case, the semantics function f would identify each centroid with a unique sentence and the resulting error K(Z|W, f ) would be low. However, because these centroids lack any structure, f would have to define an arbitrary mapping from each sentence to its corresponding centroid. In other words, f would function as a lookup table from w to z that does not leverage the internal structure (i.e., words and their ordering) in the sentence to achieve a more compressed mapping. The resulting description length of f would be equal to the size of the lookup table, which would grow exponentially with the sentence size.
> --- `kb/sources/.snapshots/complexity-based-theory-of-compositionality.md:590-595` @ `sha256:7f00a769cde18f29da67a84d6de44b90c4de0888b97758dfd7af8e6964c06734` — Example 1, lookup-table semantics

> The parts W can be thought of as the intrinsic language of the representation, in the sense that this language enables optimal compression. In C L (Z), however, the language W L is externally defined
> --- `kb/sources/.snapshots/complexity-based-theory-of-compositionality.md:399-401` @ `sha256:7f00a769cde18f29da67a84d6de44b90c4de0888b97758dfd7af8e6964c06734` — Definition 3 discussion, intrinsic vs. externally defined language

> Like Kolmogorov complexity, then, C(Z) is intractable to compute because it requires an exponentially-large search over all possible tuples (pw , W, f ).
> --- `kb/sources/.snapshots/complexity-based-theory-of-compositionality.md:376-377` @ `sha256:7f00a769cde18f29da67a84d6de44b90c4de0888b97758dfd7af8e6964c06734` — Section 3, Definition 2 discussion, intractability of finding intrinsic parts

> Compositional representations are those that are compressible in principle as simple functions of constituent parts, regardless of whether or not we know what that optimal compression scheme is.
> --- `kb/sources/.snapshots/complexity-based-theory-of-compositionality.md:431-432` @ `sha256:7f00a769cde18f29da67a84d6de44b90c4de0888b97758dfd7af8e6964c06734` — Section 3, Constituent "parts" are intrinsic to Z

> When a computer program is written in such a way that it can be refactored into a small number of functions and classes that are reused several times, the total length of the program decreases substantially. Programs that are not written with modularity in mind tend to be much longer and complex. Modular functions therefore tend to have far lower complexity because the modules only need to be defined once, but can then be reused many times inside the function.
> --- `kb/sources/.snapshots/complexity-based-theory-of-compositionality.md:640-644` @ `sha256:7f00a769cde18f29da67a84d6de44b90c4de0888b97758dfd7af8e6964c06734` — Section 4, Example 5, modular functions in computer programs

> The difference in the function’s behaviour for two different inputs, w and g(w), can therefore be compactly described by a single vector, whereas in the general non-equivariant case the change in the function’s behaviour can be arbitrarily complex.
> --- `kb/sources/.snapshots/complexity-based-theory-of-compositionality.md:658-660` @ `sha256:7f00a769cde18f29da67a84d6de44b90c4de0888b97758dfd7af8e6964c06734` — Section 4, Example 6, equivariance and describing input changes

> “systematicity” is a term from cognitive science that roughly means “structured” or “non-arbitrary”. If f arbitrarily maps sentences w to their representations z in a way that does not take the structure or words of the sentence into account (as in the case of idioms), then its complexity K(f ) is necessarily high and compositionality is low (we demonstrate this through experiments in Section 5.1). In addition, if f is inaccurate in how it maps sentences to their representations, the error K(Z|W, f ) is high and the compositionality low. A representation that is highly compositional according to our definition thus benefits from the generalization ability of simple functions (low K(f )) that fit their data well (low K(Z|W, f )). Crucially, this ability of f to generalize to novel sentences and representation samples explains the
> --- `kb/sources/.snapshots/complexity-based-theory-of-compositionality.md:437-443` @ `sha256:7f00a769cde18f29da67a84d6de44b90c4de0888b97758dfd7af8e6964c06734` — Section 3, decoder complexity K(f) and prediction-error bits K(Z|W, f)

## Connections Found

The paper supplies a worked comparison for [fixing the unit vocabulary before comparing explanation lengths](../theory/comparing-explanation-lengths-requires-fixing-the-unit-vocabulary.md). If an inspector is handed a vocabulary, the question is what it takes to account for the observations *given* those units. Choosing the units is a different problem: a short account may rely on an expensive dictionary. The paper makes that distinction precise for decoding representation samples, not for the time a reader spends finding or checking an explanation.

## Learning Claims (our opinion)

In the communication game, a speaker sends two symbols and a listener identifies an object with two attributes. Resetting the agents and pretraining each generation on the preceding generation’s message–object pairs produced a language that a separate decoder could learn with fewer examples than under uninterrupted training, as measured by cumulative prediction cost. The interface and the 64 possible objects stayed fixed. This is evidence for easier transmission under the combined training procedure, not for the superiority of two-symbol messages or for transfer to unseen objects: no objects were withheld during agent training.

Against the [theory builder](../theory/definitions/theory-builder.md) criteria, individual messages are identifiable and listeners use them to choose referents, but the agents do not state a rule for how the parts determine the referent. Task feedback adjusts weights; no reported criticism identifies a false claim in such a rule. Examples persist across generations within the run and shape later behavior, but they are not a retained criticism or its outcome. Easier acquisition of a convention is thus a learning result distinct from iterative revision of a stated explanation.

## Extractable Value

1. **Use a lookup table as a control for claims of reuse.** For the same observations and supplied units, compare a shared decoding rule plus its exceptions with a separate mapping for each case. Perfect reconstruction alone cannot distinguish the two. If the units also change, charge for the new vocabulary rather than crediting its shorter expressions alone. [quick-win]
2. **Measure acquisition separately from final accuracy.** With messages fixed, prequential coding charges each next answer according to the probability assigned by a decoder trained only on preceding examples. This can distinguish a convention learned early from one memorized late, even if both eventually fit. It measures learnability for that decoder, not transfer to a new task. [experiment]

## Limitations (our opinion)

The intrinsic score is uncomputable in general. Knowing the synthetic generator lets the authors cost its rules; it does not show that a practical search would recover those rules or rule out a shorter program. A prequential code length likewise gives an attainable upper bound for a chosen learner, not proof of the shortest decoder. As in [learning inside a fixed decomposition](../theory/learning-inside-a-fixed-decomposition-inherits-its-mistakes.md), the choice of what the decoder receives bounds what the comparison tests. In the caption study, four machine translations of English captions had similar coding costs, but the targets were multilingual model embeddings, not independent judgments of meaning. The decoder received pretrained word embeddings without paying to learn them, and equal expressivity across languages was assumed rather than measured. The comparison therefore cannot establish equal compositionality of whole natural languages.

## Recommended Next Action

Add the perfect-lookup-table counterexample to [the unit-vocabulary note](../theory/comparing-explanation-lengths-requires-fixing-the-unit-vocabulary.md) to illustrate why an account with no exceptions can still be expensive to describe.
