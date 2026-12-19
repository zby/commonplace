---
description: "Manifold arguments against LLM discovery work as a motte-and-bailey: bare-model generation limits are presented under sweeping 'can't discover new science' headlines, while 'new architecture' hedges overlook decades-old generate and verify."
type: types/note.md
brief: manifold-arguments-bound-llms-as-generators-not-generate-and-verify.brief.md
traits: [title-as-claim, has-external-sources]
tags: [learning-theory, continual-learning, discovery]
---

# Manifold arguments bound LLMs as generators, not generate and verify

*Why LLMs Can't Discover New Science* is the headline of [a16z’s interview with Vishal Misra (snapshot required)](../sources/misra-why-llms-cant-discover-new-science.ingest.md). It leaves one question unanswered: **who proposes the candidate theory?** The LLM might propose it, or a separate search process might propose it and ask the LLM to judge it.

That ambiguity lets the manifold argument function in public discourse as a **motte-and-bailey**. The narrow claim (the motte) concerns the LLM as **generator**: bare next-token sampling stays close to its training distribution. The broader reading of the headline (the bailey) is that no system built around an LLM can produce genuine discoveries without a new paradigm. A limit on what the model proposes does not establish that conclusion. Classical [generate and verify](./generate-and-verify-reaches-any-finite-configuration.md) already separates generation from verification using a decades-old architecture. What survives is not an impossibility proof, but two empirical questions: whether an LLM-assisted verifier can judge distant candidates reliably, and whether LLM guidance makes search fast enough.

## The generator-bound argument

In that interview, Columbia computer scientist Vishal Misra states the underlying manifold model (passages below come from a third-party machine transcript; speaker attribution is by context and unchecked against the audio).

Training, Misra argues, compresses the world into Bayesian manifolds: "as long as the LLM is going in, sort of traversing through these manifolds, it is confident and it can produce something which makes sense. The moment it sort of veers away from the manifold, then it starts hallucinating" ([Misra](../sources/misra-why-llms-cant-discover-new-science.ingest.md), verbatim). His summary is that "the output of the LLM is the inductive closure of what it has been trained on" ([Misra](../sources/misra-why-llms-cant-discover-new-science.ingest.md), verbatim), so "these models navigate, they do not create" ([Misra](../sources/misra-why-llms-cant-discover-new-science.ingest.md), verbatim). As his example, "any LLM that was trained on pre1915 physics would never have come up with a theory of relativity" ([Misra](../sources/misra-why-llms-cant-discover-new-science.ingest.md), verbatim), because "for that you have to go outside your training set" ([Misra](../sources/misra-why-llms-cant-discover-new-science.ingest.md), verbatim).

This note grants that picture of bare LLM generation without disputing it.

## Separating generator from verifier

Inferring that no system built with an LLM can reach a new concept treats the LLM as the system's only candidate generator. In a composed system ([the deployed system, not the model alone, is the unit of learning](./the-deployed-system-not-the-model-is-the-unit-of-learning.md)), generation and verification are distinct roles, and [generate and verify with a good oracle reaches any finite configuration](./generate-and-verify-reaches-any-finite-configuration.md): exhaustive enumeration covers every finitely encoded theory, rule, or program without staying on any training manifold, provided a good oracle selects valid candidates. Checking a proposed theory against evidence is often easier than originating it — just as a scientist can check a derivation they would not have thought to propose — and whether that asymmetry extends to LLMs on distant concepts is an empirical question, not something a generation bound settles.

Which compositions escape the manifold bound depends on who generates:

- **LLM-only generation stays bound.** A decoding loop around one model, one model feeding on its own output, several LLMs conversing with no external input, or a person who merely selects among an LLM's outputs all keep LLMs as the sole candidate generators. Misra explicitly extends his limit to self-feeding and multi-LLM loops: beyond unrolling algorithms they already hold, "these models can only sort of generate what they have been trained on" ([Misra](../sources/misra-why-llms-cant-discover-new-science.ingest.md), verbatim).
- **Adding a non-LLM generator breaks the bailey — and needs no new architecture for coverage.** Pairing an external search process (or a human who proposes alternatives) with verification breaks the inference from the model's generation range to the system's reach. Misra's own remedy — "we need a new architecture to sit on top of LLMs to reach AGI" ([Misra](../sources/misra-why-llms-cant-discover-new-science.ingest.md), verbatim) — concedes that composed systems are not bound by the bare model, while leaving two architectural demands undistinguished. If a new architecture is demanded to generate candidates outside the training manifold, classical generate and verify already does that; if one is needed to judge distant candidates reliably or find them at reasonable cost, the manifold argument never analyzed verification and has not established it. The interview never addresses a system where something outside the LLM generates candidates and the LLM helps evaluate or guide them.

## What survives for LLM-based generate and verify

Once generation coverage is separated from verification, two empirical bottlenecks remain for using LLMs inside generate and verify, both held in [Can fixed-weight systems form new concepts in localized forms?](./questions/can-fixed-weight-systems-form-new-concepts-in-localized-forms.md):

- **Verifier judgment and external evidence.** An oracle's [domain is distinct from a generator's search range](./warranted-autonomy-is-bounded-by-oracle-domain.md), and [for natural-language synthesis, evaluating candidates is the hard part](./automated-synthesis-is-missing-good-oracles.md). If an LLM is unreliable far from its training data when generating, that is also a reason to doubt an isolated LLM when judging distant candidates. In open domains, however, verification is not closed over training text: it tests candidates against experiments, physical measurements, formal checks, and new observations. Even a paradigm shift that rewrites internal axioms — such as relativity replacing Newtonian mechanics — is a finite candidate theory judged against outer consistency constraints and experimental anomalies rather than Newtonian rules. Whether an LLM combined with formal checks and world feedback warrants acceptance on distant candidates remains open.
- **Search speed and problem framing.** If an LLM proposes mostly what lies near its training data, its search guidance — including which anomalies or subproblems it prioritizes investigating — may help little on distant targets. That is an empirical risk to search cost, not a deduction of impossibility: distant concepts may be reachable through intermediate steps, and reserving trials for exhaustive enumeration preserves coverage while leaving practical speed open.

## Scope

- **Bare-model premise granted, not endorsed.** This note bounds what follows from manifold and inductive-closure arguments without deciding whether they hold for bare LLM generation.
- **Logical refutation, not empirical demonstration.** Showing that the impossibility inference fails does not show that any current fixed-weight system originates new science, or that an LLM contributes net value over non-LLM search and verification. Running Misra's pre-1915 relativity backcast after the fact would also [test reachability rather than prospective discovery](./known-target-discovery-benchmarks-show-reachability-not-discovery.md).
- **Outer evaluation criterion required.** Rewriting internal axioms or subproblems stays inside generate and verify when an outer check (such as predictive fit to experiment) evaluates the result; inventing a terminal criterion where no external check or world feedback exists sits outside generate and verify altogether.

---

Relevant Notes:

- [Generate and verify with a good oracle reaches any finite configuration](./generate-and-verify-reaches-any-finite-configuration.md) — grounds: supplies the classical generate-and-verify reachability lemma that separates candidate coverage from verification
- [The deployed system, not the model alone, is the unit of learning](./the-deployed-system-not-the-model-is-the-unit-of-learning.md) — grounds: sets the composed-system boundary for evaluating behavior, extended here to generation versus verification roles
- [Warranted autonomy is bounded by oracle domain](./warranted-autonomy-is-bounded-by-oracle-domain.md) — grounds: separates an oracle's domain from a generator's search range
- [Automated synthesis is missing good oracles](./automated-synthesis-is-missing-good-oracles.md) — grounds: offers the working diagnosis, for natural-language synthesis, that evaluating candidates is harder than generating them
- [Can fixed-weight systems form new concepts in localized forms?](./questions/can-fixed-weight-systems-form-new-concepts-in-localized-forms.md) — extends: holds the verifier-judgment and search-speed questions that survive
- [Known-target discovery benchmarks show reachability, not discovery closure](./known-target-discovery-benchmarks-show-reachability-not-discovery.md) — extends: limits what a retrospective pre-1915 relativity benchmark would establish
- [Misra on why LLMs cannot discover new science (snapshot required)](../sources/misra-why-llms-cant-discover-new-science.ingest.md) — abstracted-from: states the manifold argument this note bounds, with whole-interview silence on external non-LLM generators verified against the local snapshot
