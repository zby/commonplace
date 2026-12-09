---
description: "Definition — a recursive decomposition answers a question about a system from rules for its parts within an inspector's budget; unlike the ordinary sense, a split that does not fit the budget is not a decomposition."
type: types/definition.md
brief: recursive-decomposition.brief.md
tags: [learning-theory, artifact-analysis]
---

# Recursive decomposition

In ordinary use, to decompose a system is to break it into parts, and any system that has parts can be decomposed. This definition is narrower in two ways, and the second departs from ordinary use:

- **The parts must carry rules that answer a question.** A list of parts is not enough.
- **The analysis must fit a budget.** A split that is too large to work through does not count. In this sense a trained model is *not* decomposed by its weights, although it is made of nothing else.

A **recursive decomposition** (*decomposition* for short) is an analysis that answers a question Q about a system within an inspector's budget B, without running every case. It has this structure:

1. It splits the system into parts.
2. It gives each part a local rule.
3. It composes those rules toward Q.

A part whose rule is too large to take whole is split again in the same way. The splitting stops at **atoms**. An atom is a part whose whole rule fits B. The inspector takes that rule from the part's description, by reading it or by a proof about it, and not from watching what the part outputs.

Not every answer needs a split. A system small enough to understand whole is a single atom, and that one-atom case counts as a decomposition here. A three-line script and a 4-weight model are answered this way. Watching the whole system run is different: it yields observations and no rule, so it is not the one-atom case (see Exclusions).

So a decomposition is always a decomposition *for a question and a budget*. Every atom must fit B, and so must the work of composing the atoms. Write "a decomposition for Q within B", or name the default the context declares. "The system has a decomposition", said with no question and no budget, is not a complete claim.

The budget is in the definition because it is what makes the recursion stop. Without it "atom" has no meaning, and every system executed by a mechanism would count as decomposed by its primitives.

Two further facts are separate from the structure:

- **Its outcome.** It either answers Q or is silent on it.
- **Its grade.** What warrants its rules makes it exact, idealized, or only a candidate.

Reading a program module by module is a recursive decomposition. So is checking a proof lemma by lemma, and analysing a network through a tested set of features. Reading a prompt clause by clause has the same structure; it is a candidate until its exceptions are bounded. Commonplace needs the term because claims about inspection, review and meaningful editing all depend on whether such an analysis exists for the budget at hand and what warrants it.

## A decomposition is a model

A decomposition is a model of a system, and everything in this definition is a statement about the model. An exact decomposition takes its rules from the system's description under a stated execution model, such as source code under the language's semantics. Its answers are deduced within that model. Whether the physical system matches its description is outside the definition: bugs in the mechanism and hardware faults are departures from the model, not exceptions to it.

## Grade

The grade says what warrants the rules for Q.

- An **exact decomposition** uses rules shown to hold throughout Q's input domain. They are the rules a mechanism executes, or rules proved to cover those.
- An **idealized decomposition** uses rules that are a first-order model of what the system does. It concedes exceptions and bounds them within Q's tolerance.
- A **candidate** has the structure and neither warrant. A claimed source, a decompiler's output, an interpretability dictionary and an untested reading of a prompt all start as candidates, whatever their origin.

A candidate becomes exact where it is checked throughout Q's input domain. Agreement on sampled inputs is not that check. It becomes idealized where it passes idealization assessment for Q: a declared use, named omitted mechanisms, a bound on the exceptions, and rules that account for most of the behavior instead of leaving it to the exceptions ([domain pricing routes an exception to idealization assessment but does not decide it](../../../theory/domain-pricing-routes-an-exception-to-idealization-assessment.md)); for a decomposition, this note adds that the bound must be measured with the parts composed. A question that tolerates no exceptions rejects every idealized decomposition.

A decomposition that mixes rules of different warrant takes the weakest grade among the rules and composition steps it relies on.

The two warranted grades fail in opposite ways. An exact decomposition can coarsen: a proved sound abstraction may be silent on Q, but it does not give a false answer. An idealized decomposition answers and is sometimes wrong ([coarsening goes silent where idealization concedes exceptions](./coarsening-goes-silent-where-idealization-concedes-exceptions.md)).

## The budget

The budget B counts whatever costs bind the inspector, for example:

- obtaining the parts and their rules;
- holding the rules needed at one level;
- composing the rules toward the answer;
- bounding the exceptions of an idealized rule;
- checking each step.

Some costs bind at each step and some in total, and a decomposition must meet both limits ([feasibility is the heaviest fork's net load](../../../theory/feasibility-is-the-heaviest-forks-net-load.md); [pre-inspection dependency structure is conjectured to predict accurate local reading](../../../theory/pre-inspection-dependency-structure-predicts-accurate-local-reading.md)).

The weights case shows the budget at work. Every system executed by a mechanism can be split into its primitives, with one exact rule per instruction or per multiplication. Each such rule is an atom at any budget. Composing billions of them toward a question about the model's behavior fits no budget an inspector has, so the split is not a decomposition for that question. It becomes one only where the system is small enough to compose, as in a 4-weight model.

Parts the question does not touch enter by their rules alone, so their size does not count. That holds only where the system's structure or a proof shows they cannot interfere. Otherwise establishing that they do not interfere is a cost like any other.

## Where a decomposition comes from

- **The system's own structure.** Functions and modules, or clauses and sections, supply parts before any inspection work.
- **Recovery or construction.** A decompiler recovers routines from a binary. An interpretability method constructs features over weights.
- **A checked proxy.** A proof certificate or a proved sound abstraction answers for the system without a reading of all of it ([an inspector reading less than an artifact needs non-reading warrant for the rest](../../../theory/an-inspector-reading-less-than-an-artifact-needs-non-reading-warrant.md)). The certificate's lemmas are its parts. A certificate that is only run through a checker is a single atom whose rule is that the checker accepts it.

Origin confers no grade. The grade comes from the warrant alone.

## Exclusions

- **Not a run or a test.** Running the system on one input observes one outcome. Sampling the whole system from outside estimates a rate for the whole and gives no rule for any part. A measured rate is also not the rule of a one-atom decomposition, because it is not taken from the system's description. Runs can still answer some questions: one observed counterexample settles whether something ever happens, and sampling settles a rate on the stream that was sampled. What they do not give is a prediction for an edit, a new composition or an input stream that was not observed. Take a true black box, with no description at all, that has printed 2026 on every run so far. Nothing licenses a prediction. It may print 2027 on the first of January, or 42 tomorrow. This is the border of the definition: a decomposition is a model taken from a description, and where there is no description there is nothing to reason from. Even a measured rate assumes that the box stays the same and depends only on what the runs varied, and neither is known. Give the inspector a description, even a partial one such as "it reads only the clock", and a model becomes possible: "print the current year" predicts 2027. Instrumented sampling can suggest rules for parts; those are candidates.
- **Not a passive probe.** Decoding a concept from a hidden state shows the information is present. It does not give the state a rule that composes with the rest ([probe decodability does not establish a causal part in weights](./probe-decodability-does-not-establish-a-causal-part-in-weights.md)).
- **Not modularity.** Modularity is a property of how a system is built. A decomposition is an analysis for one question. A modular system may supply no decomposition for a global question, and a system with no visible modules may be given one by proof.
- **Not the [decomposition class](./decomposition-class.md).** The class is the verdict for a case: which warranted grade of decomposition, if any, a given inspector holds or can obtain for a given question and budget.

## Misuse Cases

- Using the word in its ordinary sense, as any split into parts, where this definition is linked. Say "split" or "parts" for that.
- Stating that a system has or lacks a decomposition without a question and a budget.
- Calling a split into parts a decomposition when the parts have no rules, or when the rules do not compose toward the question.
- Inferring that a system has an exact decomposition because it is deterministic or fully specified. Exact rules for its primitives are a decomposition only if composing them fits the budget.
- Calling a candidate idealized when nothing bounds its exceptions, or exact because it agreed with the system on sampled inputs.
- Treating a decomposition for one question as a decomposition for another.

---

Relevant Notes:

- [decomposition class](./decomposition-class.md) — extends: sorts a case by which warranted grade of decomposition is available
- [coarsening goes silent where idealization concedes exceptions](./coarsening-goes-silent-where-idealization-concedes-exceptions.md) — extends: the opposite failure modes of the two warranted grades
- [probe decodability does not establish a causal part in weights](./probe-decodability-does-not-establish-a-causal-part-in-weights.md) — extends: what a constructed decomposition of weights must pass
- [domain pricing routes an exception to idealization assessment but does not decide it](../../../theory/domain-pricing-routes-an-exception-to-idealization-assessment.md) — grounds: the warrant an idealized decomposition needs
- [symbolic specification does not guarantee affordable inspection](../../../theory/symbolic-specification-does-not-guarantee-affordable-inspection.md) — extends: develops the budget's costs
- [an inspector reading less than an artifact needs non-reading warrant for the rest](../../../theory/an-inspector-reading-less-than-an-artifact-needs-non-reading-warrant.md) — grounds: checked proxies as decompositions
