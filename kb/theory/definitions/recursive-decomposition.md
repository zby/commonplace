---
description: "Definition — a recursive decomposition describes a system by parts, local rules and their composition. Whether an inspector can use it to answer a question is a separate judgment."
type: types/definition.md
tags: [learning-theory, artifact-analysis]
---

# Recursive decomposition

A **recursive decomposition** describes a system in terms of its parts, what each part does, and how the parts combine. Any part can in turn be described the same way. An **atom** is a part whose behavior the decomposition takes as given rather than breaking down further. Describing the whole system directly, without splitting it into parts, is the single-atom case.

Whether a decomposition is fine enough depends on the question. Suppose a decomposition treats a sorting module as an atom whose behavior is simply that its output is a permutation of its input. Can sorting drop a record? No: that guarantee settles the question without looking inside the module. Do records with equal keys keep their original order? The guarantee does not say, so answering that question requires a finer decomposition that opens the module into its parts.

## Grade

A decomposition earns one of two grades once evidence establishes how well its rules describe the parts and how they combine:

- **Exact.** The rules hold throughout their stated domain under the stated semantics. They are the rules the mechanism executes, or rules proved to cover its behavior. Agreement on sampled inputs is not enough.
- **Idealized.** The rules approximate the behavior. They admit exceptions whose effects are bounded.

Until evidence establishes one of these grades, a proposed decomposition—such as routines recovered by a decompiler or features inferred from weights—is unverified.

To earn the idealized grade, a decomposition must pass [idealization assessment](../domain-pricing-routes-an-exception-to-idealization-assessment.md): a stated use, an account of the omitted mechanisms, a bound on the consequences of those omissions when the parts work together, and rules that still explain most of the behavior. Because the same bound can be acceptable for one use and too large for another, a use that tolerates no exceptions cannot rely on an idealized rule.

When a detailed exact decomposition is too costly to work with, there are two ways to simplify it: coarsen the rules while keeping them exact (losing answers on finer questions, as with the permutation guarantee on equal keys), or move to an idealized decomposition that still answers while conceding bounded exceptions ([sound abstractions withhold answers while idealizations accept bounded errors](../sound-abstractions-withhold-answers-while-idealizations-accept-errors.md)).

## Cost of inspection

A decomposition fixes the parts and how they combine, which is separate from the cost of using it to answer a question. A neural network's primitive operations, weights and wiring describe its computation exactly, yet tracing them for a behavioral question can still exceed any practical budget.

Whether an inspector can afford to use a decomposition depends on both per-step limits—such as [how many rules fit in view at once](../feasibility-is-the-heaviest-forks-net-load.md)—and [total effort](../pre-inspection-dependency-structure-predicts-accurate-local-reading.md) across the parts the question touches. Whether an available decomposition settles a question within a given budget is recorded by the [decomposition class](./decomposition-class.md).

[Elmoznino and co-authors' complexity-based theory of compositionality](../../sources/complexity-based-theory-of-compositionality.ingest.md) formalizes a closely related structure: representations are "compressible in principle as simple functions of constituent parts, regardless of whether or not we know what that optimal compression scheme is." ([Elmoznino et al., 2024](../../sources/complexity-based-theory-of-compositionality.ingest.md), verbatim), balancing simple composing functions against prediction error—the same shape as parts, rules, and the exceptions of an idealized decomposition. The contrast matters for bounded inspection (our transfer, not the paper's framing). The paper charges only total description length in principle, and "Like Kolmogorov complexity, then, C(Z) is intractable to compute because it requires an exponentially-large search over all possible tuples (pw , W, f )." ([Elmoznino et al., 2024](../../sources/complexity-based-theory-of-compositionality.ingest.md), verbatim). By contrast, a recursive decomposition serves an inspector answering a stated question: whichever cost binds counts, per-step limits apply alongside total effort, and exceptions are judged against the question's tolerance rather than their average.

## Where a decomposition comes from

Parts can come from the artifact's own structure, such as named functions in source code, or be recovered or constructed—for example, routines lifted by a decompiler or features proposed by an interpretability method. Origin does not confer warrant: how the parts were found does not establish that their rules hold.

A [checked proof certificate](../an-inspector-reading-less-than-an-artifact-needs-non-reading-warrant.md) can also stand in for reading the whole system. One decomposition derives the result from the certificate's lemmas; another takes the certified rule as a single atom. Even a single-input rule can be exact: if a certificate proves that the system returns *y* on input *x*, its rule has the single input *x* as its entire domain. Merely observing that pair in a run, by contrast, is evidence of what happened once, not by itself a rule for what must happen on *x*.

## Exclusions

- **Runs and tests.** One observed counterexample can refute a universal claim, and a sample can establish a rate for the cases observed. Neither shows how the parts combine or what an edit would change, though instrumenting the parts can suggest candidate rules.
- **Passive probes.** [Decoding a concept from a hidden state](../probe-decodability-does-not-establish-a-causal-part-in-weights.md) shows that the information is present, not how the system uses it.
- **Modularity.** Module boundaries identify parts, not the rules that connect them. Conversely, a proof can supply a decomposition even when a system has no visible modules.

## Misuse Cases

- Calling a list of components a decomposition when it supplies no local rules or account of how the parts combine.
- Assuming that having an exact decomposition means it answers a particular question, or answers it affordably.
- Using this term for the verdict on what an inspector can establish within a budget; that belongs to [decomposition class](./decomposition-class.md).

---

Relevant Notes:

- [decomposition class](./decomposition-class.md) — extends: sorts a case by which warranted grade of decomposition is available
- [sound abstractions withhold answers while idealizations accept bounded errors](../sound-abstractions-withhold-answers-while-idealizations-accept-errors.md) — extends: why sound abstractions withhold answers while idealizations accept bounded errors
- [probe decodability does not establish a causal part in weights](../probe-decodability-does-not-establish-a-causal-part-in-weights.md) — extends: what a constructed decomposition of weights must pass
- [domain pricing routes an exception to idealization assessment but does not decide it](../domain-pricing-routes-an-exception-to-idealization-assessment.md) — grounds: the warrant an idealized decomposition needs
- [symbolic specification does not guarantee affordable inspection](../symbolic-specification-does-not-guarantee-affordable-inspection.md) — extends: explains why individually readable rules can still be costly to inspect together
- [an inspector reading less than an artifact needs non-reading warrant for the rest](../an-inspector-reading-less-than-an-artifact-needs-non-reading-warrant.md) — grounds: checked proxies as decompositions
- [Elmoznino et al., A Complexity-Based Theory of Compositionality](../../sources/complexity-based-theory-of-compositionality.ingest.md) — see-also: formalizes compositional structure via total description length in principle, contrasting with inspection's per-step limits and tolerance-bound exceptions
