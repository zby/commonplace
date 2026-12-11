---
description: "Definition — a recursive decomposition describes a system by parts, local rules and their composition. Whether an inspector can use it to answer a question is a separate judgment."
type: types/definition.md
tags: [learning-theory, artifact-analysis]
---

# Recursive decomposition

A **recursive decomposition** describes a system in terms of its parts, what each part does, and how their rules combine. Any part can in turn be described the same way. An **atom** is a part whose rule the decomposition takes as given. A description that gives one rule for the whole system is the single-atom case.

Which parts an inspector needs to examine depends on the question. Suppose a sorting module guarantees that its output is a permutation of its input. Can sorting drop a record? No: the guarantee settles that without a look inside the module. Do records with equal keys keep their original order? The guarantee does not say. To find out, the inspector may need to examine the module's parts. If the module is an atom in this decomposition, that means finding a finer decomposition. Stopping at the module for the first question did not make it an atom.

## Grade

The grade records what the evidence establishes about the rules and how they combine.

- **Exact.** The rules hold throughout their stated domain under the stated semantics. They are the rules the mechanism executes, or rules proved to cover its behavior. Agreement on sampled inputs is not enough.
- **Idealized.** The rules explain the behavior to a first approximation. They admit exceptions whose effects are bounded.
- **Candidate.** The parts and rules are specified, but the evidence establishes neither grade. Recovered source code, features inferred from weights, and a clause-by-clause reading of a prompt all face the same test.

[Idealization assessment](../../../kb/theory/domain-pricing-routes-an-exception-to-idealization-assessment.md) requires a stated use, an account of which mechanisms the rules omit, and a bound on the consequences of those omissions. The rules must still explain most of the behavior. For a decomposition, the bound must cover the effects of those omissions when the parts work together. The same bound may be acceptable for one use and too large for another. A use that tolerates no exceptions cannot rely on an idealized rule.

A conclusion is only as well supported as the weakest rule or composition step it relies on. Exactness does not guarantee an answer: a [sound abstraction can leave a question unanswered](../../../kb/theory/sound-abstractions-withhold-answers-while-idealizations-accept-errors.md), but it does not give a false answer. An idealized rule can give an answer that is sometimes wrong.

## Cost of inspection

The decomposition fixes the number of parts and how they connect. The cost of inspection depends on what the inspector needs to do with those parts.

A network's primitive operations, weights and wiring describe its computation exactly; a list of weights alone does not. With four Boolean inputs, the complete input–output table has 16 rows. Adding a fifth input doubles the row count. Adding internal units while keeping four inputs leaves the row count unchanged, but tracing each computation can take more work. Running all 16 cases gives the table without showing how the parts produce the outputs.

The inspector's budget sets limits on a single step and [limits on total effort](../../../kb/theory/pre-inspection-dependency-structure-predicts-accurate-local-reading.md). A single step may be limited by [how many rules the inspector can hold at once](../../../kb/theory/feasibility-is-the-heaviest-forks-net-load.md). Total effort includes the work of obtaining, composing and checking rules or bounding their exceptions. The inspector can leave a part unopened if the structure or a proof shows its internals cannot affect the answer beyond what its rule describes. If that still needs to be shown, the work counts.

## Where a decomposition comes from

A program may already name its functions. A decompiler may recover routines from a binary, or an interpretability method may propose features that act as parts of a network. How the parts were found does not establish that their rules hold.

A [checked proof certificate](../../../kb/theory/an-inspector-reading-less-than-an-artifact-needs-non-reading-warrant.md) can stand in for a reading of the whole system. One decomposition derives the result from the certificate's lemmas. Another takes the certified rule as an atom. If the certificate proves that the system returns *y* on input *x*, the rule can have the single input *x* as its entire domain. Observing that pair in a run is evidence of what happened, not by itself a rule for what must happen on *x*.

## Exclusions

- **Runs and tests.** One observed counterexample can refute a universal claim. A sample can establish a rate for the cases observed. Neither tells us how the parts combine or what an edit would change. Instrumenting the parts can suggest candidate rules.
- **Passive probes.** [Decoding a concept from a hidden state](../../../kb/theory/probe-decodability-does-not-establish-a-causal-part-in-weights.md) shows that the information is present, not how the system uses it.
- **Modularity.** Module boundaries identify parts, not the rules that connect them. A proof can supply a decomposition even when the system has no visible modules.

## Misuse Cases

A list of components is not yet a decomposition: it needs local rules and an account of how they combine. Conversely, having those rules does not mean they settle a particular question. Use [decomposition class](../../../kb/theory/definitions/decomposition-based-answerability.md) for the judgment about what an inspector can answer with warranted rules and a given budget.

---

Relevant Notes:

- [decomposition class](../../../kb/theory/definitions/decomposition-based-answerability.md) — extends: sorts a case by which warranted grade of decomposition is available
- [sound abstractions withhold answers while idealizations accept bounded errors](../../../kb/theory/sound-abstractions-withhold-answers-while-idealizations-accept-errors.md) — extends: the opposite failure modes of the two warranted grades
- [probe decodability does not establish a causal part in weights](../../../kb/theory/probe-decodability-does-not-establish-a-causal-part-in-weights.md) — extends: what a constructed decomposition of weights must pass
- [domain pricing routes an exception to idealization assessment but does not decide it](../../../kb/theory/domain-pricing-routes-an-exception-to-idealization-assessment.md) — grounds: the warrant an idealized decomposition needs
- [symbolic specification does not guarantee affordable inspection](../../../kb/theory/symbolic-specification-does-not-guarantee-affordable-inspection.md) — extends: explains why individually readable rules can still be costly to inspect together
- [an inspector reading less than an artifact needs non-reading warrant for the rest](../../../kb/theory/an-inspector-reading-less-than-an-artifact-needs-non-reading-warrant.md) — grounds: checked proxies as decompositions
