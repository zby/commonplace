---
description: "Field review framing network interpretation as decomposition, description and validation; architectural units are exact but polysemantic, constructed SDL units lack rules and bounded error, and composition stays open"
source: https://arxiv.org/abs/2501.16496
captured: "2026-12-10"
capture: pdftotext
capture_scope: full-source
genre: scientific-paper
snapshot_sha256: bb8b55fa09dd9f7fced5fb0b1158e3946a2762197a4125ba884f058c4a90ff5e
ingested: "2026-12-10"
occasion: "grounding kb/theory/definitions/recursive-decomposition.md and decomposition-based-answerability.md, which are the KB's basis for distinguishing LLMs from programs: both are built from exact primitive parts, but source code supplies intermediate levels with warranted, composable rules. Question: how does this source frame decomposing a network into parts, describing them and validating the descriptions, and what does it say remains unsolved?"
type: types/ingest-report.md
tags: [learning-theory, artifact-analysis, discovery, evaluation]
domains: [mechanistic interpretability, sparse dictionary learning, circuit discovery, neural network decomposition]
---

# Ingest: Open Problems in Mechanistic Interpretability

## Classification

A multi-author forward-looking review (arXiv 2501.16496v1, January 2025). It
surveys methods and applications, and lists open problems in an appendix. It
reports no new experiments; its evidence is the cited literature and the
authors' collective judgment. The text calls itself "a synthesis of their
views by Apollo Research on behalf of Schmidt Sciences" and disclaims that
it reflects any single author's view.
Author: Lee Sharkey (lead) with 28 co-authors from Apollo Research,
Anthropic, Google DeepMind, EleutherAI, MIT, Northeastern, Harvard and
others, including originators of several methods the review assesses
(SDL/SAEs, causal abstraction, ROME, circuit discovery). This is a strong
signal of field consensus, and of insider framing.

## Summary

The review splits mechanistic interpretability into two approaches. Reverse
engineering decomposes a network into components, then identifies their
roles. Concept-based interpretability starts from human concepts and searches
for components that carry them. Reverse engineering is framed as a cycle of
three steps "whether it is an engine, a piece of software, or a neural
network": decomposition into simpler parts, description of each part's
functional role as a hypothesis, and validation of that hypothesis by its
predictions. A failed validation sends the researcher back to redo the
decomposition or the description. The review's diagnosis is that no step is
solved. Architectural units (neurons, attention heads, layers) are
polysemantic or too coarse to be the joints. Sparse dictionary learning
(SDL), the leading constructed decomposition, leaves large, structured
reconstruction error. Its dictionary depends on the training data. It finds
directions in activation space, not the weight-level mechanisms that compute
them. There is no settled theory of what a "feature" is, and causal formalisms
have not yet produced canonical mediators. Descriptions built from highly
activating examples are correlational and prone to "interpretability
illusions". Probes show that information is decodable, not that it is used.
Circuit discovery yields subgraphs that approximate average task behavior but
fit individual inputs poorly, and its faithfulness scores depend on how the
intervention is implemented. Full automation of current pipelines would not
give satisfactory explanations. In applications, editing needs isolated
mechanisms that current decompositions do not supply, and formal
verification of large models is "well beyond" current capability. The appendix
turns these diagnoses into explicit question lists, including how to build
higher-level abstractions on low-level components and how to connect features
into circuits.

## Contribution assessment (our opinion)

The problem — whether a trained network's computation can be recovered as a
structure of understood parts — is central to AI assurance and to the science
of learned systems. The review adds no new tests; its contribution is a
problem map and a consensus statement. Its most useful move is explicit
criticism of the field's own conjectures: it says that hypotheses have often
been reported as conclusions. It names concrete failure modes for each leading
method (SDL error, metric dependence on the intervention, average-case
circuits, ROME's documented flaws). It also states what would count as
stronger tests: counterfactual prediction, handcrafted replacements,
ground-truth compiled models, and competitive comparisons on non-cherry-picked
tasks. That makes the field's claims easier to refute, which is progress in
the Popperian sense even without new results. The judgments inherit the
strength of the cited studies, which this ingest did not check. Because many
authors developed the methods under review, the critiques are well informed
but may share blind spots about alternatives outside the paradigm. Other
reviews exist and are cited by the paper; we cannot judge priority. The
plausible significance is as an agenda-setting reference for early-2025 open
problems, not as a settled account of what is impossible.

## Quotes

> The parameters of the network, along with its nonlinearities and other architectural components, implement these mechanisms, which are applied to the input’s hidden activations. SDL identifies directions in activation space. Being activations, they only interact with the network’s mechanisms, but are not the mechanisms themselves. Describing the mechanisms directly remains unresolved with SDL.
> --- `kb/sources/.snapshots/open-problems-in-mechanistic-interpretability.md` @ `sha256:bb8b55fa09dd9f7fced5fb0b1158e3946a2762197a4125ba884f058c4a90ff5e` — Section 2.1.2, SDL finds directions, not mechanisms

> However, while the sparse autoencoders identified interpretable latents, the error nodes contain ‘everything else’, making them an inadequate solution to the problem. Engels et al. (2024b) found that these reconstruction errors are not purely random, as much of the direction of the error and its norm can be linearly predicted from the initial activation vector.
> --- `kb/sources/.snapshots/open-problems-in-mechanistic-interpretability.md` @ `sha256:bb8b55fa09dd9f7fced5fb0b1158e3946a2762197a4125ba884f058c4a90ff5e` — Section 2.1.2, SDL reconstruction error is unaccounted and structured

> Initial descriptions of network components’ functional roles should be treated as hypotheses that first require validation to ensure that they are reasonable.
> --- `kb/sources/.snapshots/open-problems-in-mechanistic-interpretability.md` @ `sha256:bb8b55fa09dd9f7fced5fb0b1158e3946a2762197a4125ba884f058c4a90ff5e` — Section 2.1.4, descriptions are hypotheses

> Such models can be created by compiling simple programs into weights of models that exactly implement the known program
> --- `kb/sources/.snapshots/open-problems-in-mechanistic-interpretability.md` @ `sha256:bb8b55fa09dd9f7fced5fb0b1158e3946a2762197a4125ba884f058c4a90ff5e` — Section 2.1.4, compiled ground-truth models

> How should we build higher level abstractions on top of low-level network components?
> --- `kb/sources/.snapshots/open-problems-in-mechanistic-interpretability.md` @ `sha256:bb8b55fa09dd9f7fced5fb0b1158e3946a2762197a4125ba884f058c4a90ff5e` — Appendix A.1.1, open question on higher-level abstractions

## Connections Found

For the occasion, the source plays the role of a field-level anchor for
[recursive decomposition](../theory/definitions/recursive-decomposition.md)
and [decomposition-based answerability](../theory/definitions/decomposition-based-answerability.md). Its
three-step cycle closely tracks the definitions' structure. Decomposition
names the parts, description proposes each part's rule, and validation
supplies the warrant that grades it. Three terms need care. The source's
"decomposition" is only step 1 (choosing units); a recursive decomposition in
the KB's sense also needs the rules and how they combine, which the source
puts in steps 2 and 3. The source's "atomic units" means the fundamental units
of the network's computation. A KB atom is relative to a decomposition: a part
whose behavior the decomposition takes as given. The source's circuit
"faithfulness" is a metric of how closely a subgraph approximates the whole
network on a task. It is not the bounded-exception warrant that the KB's
idealized grade requires.

The review also supplies field-wide evidence for several theory notes:

- [Symbolic specification does not guarantee affordable inspection](../theory/symbolic-specification-does-not-guarantee-affordable-inspection.md) — is-evidence-for. Parameters and nonlinearities exactly implement the mechanisms. Yet architectural units are not joints, and constructed units carry large structured error. This matches the note's case of an exact specification with no affordable intermediate parts.
- [Probe decodability does not establish a causal part in weights](../theory/probe-decodability-does-not-establish-a-causal-part-in-weights.md) — is-evidence-for. §2.2.3 states as field practice that probes only generate hypotheses, which causal interventions must confirm. This broadens the note's single-study grounding. §2.3 adds that circuit faithfulness scores depend on the intervention implementation.
- [Locating an intervention point does not establish safe repair](../theory/locating-an-intervention-point-does-not-establish-safe-repair.md) — is-evidence-for. §3.2.2 says editing is harder than deleting and that ROME has documented flaws. Knowledge may sit in overlapping mechanisms, so editing without side effects depends on better decomposition and description.
- [Revision guided by rationale needs faithfulness, not just legibility](../theory/revision-guided-by-rationale-needs-faithfulness-not-just-legibility.md) — is-evidence-for. §2.1.4 says faithful explanations are hard to distinguish from merely plausible ones, and §2.1.3b says chains of thought are not entirely faithful.
- [Causal layer and claim modality jointly determine which tests bear](../theory/causal-layer-and-claim-modality-jointly-determine-which-tests-bear.md) — is-evidence-for. Correlational descriptions generate hypotheses; interventional and counterfactual tests confirm them. This is a worked field instance of lower-layer tests failing to settle interventional claims.

Among sources, the review is the field-level comparison point for single
studies already ingested. It compares with
[Geiger et al.](./geiger-causal-abstractions-of-neural-networks.ingest.md) on
probe-versus-intervention warrant, generalizing that result and adding that
causal formalisms have not yet produced canonical mediators. It compares with
[Scaling Monosemanticity](./scaling-monosemanticity-claude-3-sonnet.ingest.md)
on how far an SAE dictionary counts as a decomposition; the review adds the
field-level reconstruction-error and data-dependence limits. It compares with
[ROME](./rome-locating-and-editing-factual-associations-in-gpt.ingest.md) on
localized weight editing; the review cites later critiques and concludes that
the field has not found appropriate components to intervene on. It compares with
[compact proofs](./compact-proofs-mechanistic-interpretability.ingest.md) on
formal verification; the review treats that toy-model proof as a glimpse and
large-model verification as out of reach. It compares with
[Jacovi and Goldberg](./towards-faithfully-interpretable-nlp-systems.ingest.md)
on faithfulness versus plausibility, applying the distinction to component
descriptions.

## Extractable Value

1. **The exact primitive level is present; the missing piece is a warranted intermediate level.** The review says the network's parameters, nonlinearities and architecture implement its mechanisms. The architectural units of that exact level (neurons, heads, layers) are polysemantic or too coarse to be the joints, and the leading constructed units (SDL latents) are directions in activations, "not the mechanisms themselves". So the parts lack the combining rules. This is direct field-level support for the occasion's distinction between LLMs and programs. Both have exact primitives, but only source code supplies intermediate parts with stated, composable rules. It also gives the misuse case "a list of components is not a decomposition" a concrete instance. [quick-win]
2. **Constructed decompositions do not yet meet the idealized grade, and the obstacle is the exception bound.** SDL error is large: splicing a 16-million-latent dictionary into GPT-4 gives the loss of a model trained with about 10% of its compute. The error is also structured, being linearly predictable from the activation, and "error nodes" hold "everything else". Circuits approximate average-case task performance but fit individual inputs poorly. Faithfulness scores change with the intervention implementation. In KB terms, idealization assessment lacks a stable, method-independent bound on omitted mechanisms. This explains why current frontier checkpoints remain unverified or opaque for class-wide questions; it does not show that the rules are simply unknown. Useful as a worked example in decomposition-based answerability. [quick-win]
3. **Validation is framed as prediction under intervention, matching the KB's warrant requirement.** The review asks whether a hypothesis "make[s] good predictions about the neural network's behavior". It lists stronger tests: counterfactual prediction, explaining failures, handcrafted replacement parts (Cammarata et al.), ground-truth models and competitive engineering use. It also says the field has "regrettably" conflated hypotheses with conclusions. This supports the definition's "origin does not confer warrant" clause from inside the field. [quick-win]
4. **Compiled-program models are a contrasting case worth naming.** Interpretability benchmarks build ground truth by "compiling simple programs into weights of models that exactly implement the known program". The weights look like any other network's, but the inspector holds an exact decomposition through its provenance. This bears on the occasion: the difference between an LLM and a program is whether an inspector can obtain a warranted intermediate level, not the substrate. It also illustrates why the verdict belongs to the case and to what the inspector already holds. The claim that compilation is exact is the source's own and was not checked here. [quick-win]
5. **The unsolved frontier, stated as explicit questions.** Unsolved items include the nature of features, and whether superposition is "fundamentally valid or merely pragmatically useful". No canonical causal mediators exist. The review asks whether global feature geometry is needed, how networks compute natively in superposition, and how to connect features into circuits and build "higher level abstractions on top of low-level network components" (A.1.1a 1c, 4j). For program synthesis, it is uncertain whether real-network computations reduce to symbolic code and how long that code would be. These questions mark where the KB's LLM/program contrast could be overturned: a validated composable intermediate level for a frontier model would move some questions out of the opaque class. [deep-dive]
6. **"Pre-carved" training is the network-side analogue of declared interfaces.** Intrinsic interpretability (sparse activations, weight sparsity, modularity, concept bottlenecks) tries to make parts exist by construction. The review notes these attempts have mostly cost performance and let "superposition sneak through". This supports the probe-decodability note's point that declared bottlenecks carry exact rules only at the declared interface. [just-a-reference]

## Limitations (our opinion)

This is a review, so its claims are only as strong as the cited studies and
the authors' judgment. The ingest checked none of those studies. "Open
problem" here means "unsolved as of January 2025", not "unsolvable". The KB
should not cite the review as evidence that neural networks are opaque in
principle, only that no validated composable intermediate level had been
established for frontier models at that date. The field moves quickly. Later
work on cross-layer transcoders, attribution graphs and parameter-space
decomposition may have changed some diagnoses; this ingest cannot say how. The
review's consensus voice comes from a synthesis by one organization over
authors who built many of the methods assessed. That may underweight critiques
from outside the paradigm, which §4.2 itself raises: the field has graded tools
on its own curve and omitted non-interpretability baselines. One sentence sits
in tension with the KB's stance: "even confused concepts can be pragmatically
useful" (§2.1.2d). It is compatible with the requirement that parts be
warranted only if "useful" means search guidance or heuristic value, not a
part rule an inspector can compose. The review does not draw that line. Most
evidence concerns transformer language models and small vision models. Claims
about "neural networks" in general extend past the tested architectures.

## Recommended Next Action

Update
[recursive decomposition](../theory/definitions/recursive-decomposition.md)'s
"Where a decomposition comes from" section with one or two sentences citing
this ingest. The sentences should say that the interpretability field itself
treats constructed units as hypotheses needing validation. Its leading
decomposition (SDL) supplies activation directions without combining rules and
without a stable exception bound, so frontier-model decompositions remain
unverified. Retain the supporting quotes (§2.1.2c "not the mechanisms
themselves", §2.1.4 hypotheses-versus-conclusions) through `cp-skill-ground`
first.
