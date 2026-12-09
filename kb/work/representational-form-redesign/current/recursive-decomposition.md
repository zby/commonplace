---
description: "Definition — a recursive decomposition answers a question about a system from rules for its parts, split until each part fits the inspector's budget; it is exact or idealized by the warrant of those rules."
type: types/definition.md
brief: recursive-decomposition.brief.md
tags: [learning-theory, artifact-analysis]
---

# Recursive decomposition

In ordinary use, to decompose a system is to break it into parts. That leaves open what the parts are for. A **recursive decomposition** (*decomposition* for short) is a way of answering a question Q about a system without running every case. It does three things:

1. It splits the system into parts.
2. It gives each part a local rule.
3. It composes those rules toward Q.

A part whose rule is too large to take whole is split again in the same way. The splitting stops at **atoms**. An atom is a part whose whole rule fits the inspector's budget B for Q. A system small enough to understand whole is a single atom.

Reading a program module by module is a recursive decomposition. So is reading a prompt clause by clause, checking a proof lemma by lemma, and analysing a network through a tested set of features. Commonplace needs the term because claims about inspection, review and meaningful editing all depend on whether such an analysis exists and what warrants it.

## The budget

A decomposition is usable only when it fits the budget. The budget counts whatever costs bind the inspector, for example:

- obtaining the parts and their rules;
- holding the rules needed at one level;
- composing the rules toward the answer;
- bounding the exceptions of an idealized rule;
- checking each step.

Some costs bind at each step and some in total, and a decomposition must meet both limits ([feasibility is the heaviest fork's net load](../../../theory/feasibility-is-the-heaviest-forks-net-load.md); [pre-inspection dependency structure is conjectured to predict accurate local reading](../../../theory/pre-inspection-dependency-structure-predicts-accurate-local-reading.md)). Parts the question does not touch enter by their rules alone, so the size of the system outside the visited parts does not count.

## Exact and idealized decompositions

A decomposition has one of two grades, according to what warrants its rules for Q.

- An **exact decomposition** uses rules shown to hold throughout Q's input domain. They are the rules the system's consumer applies, or rules proved to cover them.
- An **idealized decomposition** uses rules that are a first-order model of what the system does. It concedes exceptions and bounds them within Q's tolerance.

An idealized decomposition is warranted only when it passes idealization assessment for Q: a declared use, named omitted mechanisms, a bound on the exceptions that is measured with the parts composed, and rules that account for most of the behavior instead of leaving it to the exceptions ([domain pricing routes an exception to idealization assessment but does not decide it](../../../theory/domain-pricing-routes-an-exception-to-idealization-assessment.md)). A question that tolerates no exceptions rejects every idealized decomposition.

The two grades fail in opposite ways. An exact decomposition can coarsen: a proved sound abstraction may be silent on Q, but it never gives a false answer. An idealized decomposition answers and is sometimes wrong ([coarsening goes silent where idealization concedes exceptions](./coarsening-goes-silent-where-idealization-concedes-exceptions.md)).

## Where a decomposition comes from

- **The system's own structure.** Functions and modules, or clauses and sections, supply parts before any inspection work.
- **Recovery or construction.** A decompiler recovers routines from a binary. An interpretability method constructs features over weights.
- **A checked proxy.** A proof certificate or a proved sound abstraction answers for the system without a reading of all of it ([an inspector reading less than an artifact needs non-reading warrant for the rest](../../../theory/an-inspector-reading-less-than-an-artifact-needs-non-reading-warrant.md)).

One evidence threshold applies to anything recovered, constructed or handed over, such as a claimed source, a decompiler's output or an interpretability dictionary. It is exact where it is checked against the system. It is idealized where its discrepancies are bounded and it passes idealization assessment. Otherwise it is a candidate to test.

## Exclusions

- **Not a run or a test.** Running the system on one input observes one outcome. Sampling many runs estimates a rate for the whole and gives no rule for any part.
- **Not a passive probe.** Decoding a concept from a hidden state shows the information is present. It does not give the state a rule that composes with the rest ([probe decodability does not establish a causal part in weights](./probe-decodability-does-not-establish-a-causal-part-in-weights.md)).
- **Not modularity.** Modularity is a property of how a system is built. A decomposition is an analysis for one question. A modular system may supply no decomposition for a global question, and a system with no visible modules may be given one by proof.
- **Not the [decomposition class](./decomposition-class.md).** The class is the verdict for a case: which grade of decomposition, if any, is available to a given inspector for a given question.

## Misuse Cases

- Calling a split into parts a decomposition when the parts have no rules, or when the rules do not compose toward the question.
- Calling a decomposition exact because the system is deterministic or fully specified, when its rules for Q are not shown to hold.
- Calling a set of rules an idealized decomposition when nothing bounds the exceptions.
- Treating a decomposition for one question as a decomposition for another.

---

Relevant Notes:

- [decomposition class](./decomposition-class.md) — extends: sorts a case by which grade of decomposition is available
- [coarsening goes silent where idealization concedes exceptions](./coarsening-goes-silent-where-idealization-concedes-exceptions.md) — extends: the opposite failure modes of the two grades
- [probe decodability does not establish a causal part in weights](./probe-decodability-does-not-establish-a-causal-part-in-weights.md) — extends: what a constructed decomposition of weights must pass
- [domain pricing routes an exception to idealization assessment but does not decide it](../../../theory/domain-pricing-routes-an-exception-to-idealization-assessment.md) — grounds: the warrant an idealized decomposition needs
- [symbolic specification does not guarantee affordable inspection](../../../theory/symbolic-specification-does-not-guarantee-affordable-inspection.md) — extends: develops the budget's costs
- [an inspector reading less than an artifact needs non-reading warrant for the rest](../../../theory/an-inspector-reading-less-than-an-artifact-needs-non-reading-warrant.md) — grounds: checked proxies as decompositions
