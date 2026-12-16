---
description: "Definition — an addressable theory states commitments that can be criticized and revised separately. Their effects on one another may still be unknown."
type: types/definition.md
tags: [self-improving-systems, learning-theory, theory-builder]
---

# Addressable theory

An **addressable theory** is a theory formulated in language whose text
identifies commitments that can serve as parts of a
[system decomposition](./system-decomposition.md). Each commitment states
an assumption, a scope condition, or a claim. A process working with the theory can then point at a
commitment, say what it claims, criticize it, and revise it while the rest stays in
place. A failure can guide a search over candidate parts.

The KB needs the term to keep a structural property apart from an epistemic
status. Every theory the KB retains is a [tentative theory](./tentative-theory.md);
only some are addressable. The [four-condition framework](./theory-builder.md) requires
only the minimum grade (condition 1, localized content).
Finer grades are Commonplace's design commitment, not a requirement of that framework.
The expected benefit is that criticism can name a part, so a revision keeps what
still works while changing what failed; whether that benefit arrives is an
empirical question.

## Scope

- **Each part states a commitment.** A decomposition in general can have parts
  that claim nothing, such as a module boundary. Here a part counts only if it
  says something that can be false and can be argued with. The
  [notation](./representational-form.md) supplies units that can be edited; a
  clause can state an assumption, while a tensor index is an edit location and
  states nothing. See
  [reflection buys addressability](../reflection-buys-addressability.md).
- **The parts are read from the theory.** No outside analysis is needed
  to obtain the parts, so any process that can read the theory holds them,
  including the system that retains and revises it.
- **The grade depends on how finely the text distinguishes commitments.** The minimum is the
  single-atom case: the whole theory is one unit that says something. Content
  at or above this minimum is **localized**. A theory with separately stated
  assumptions and scope conditions is more addressable than an undivided
  document. Whole replacement can still change a theory's scope;
  addressability lets the revision target that scope separately.
- **Recovered parts need warrant.** Model editing or an interpretability
  method can propose a part of a model's weights that carries a particular
  fact. That is a constructed decomposition, and its parts count as localized
  only as far as
  [evidence establishes the decomposition](../probe-decodability-does-not-establish-a-causal-part-in-weights.md).
  Stated parts need no such step, because the text is the theory.
- **Membership needs parts; the benefit needs composition rules.** Two clauses can be
  criticized separately even when their joint effect is unknown. A system
  decomposition at that grain would also specify their coupling.
  Naming a part helps a revision only as
  far as some rule connects that part to consequences and bounds what else an
  edit changes
  ([localized retention pays when sparse changes have bounded impact](../localized-retention-pays-where-change-is-sparse-in-a-matching.md)).
  Where a part is [codified](./codification.md), the rule can be exact: a
  validator or executable test mechanically checks a contradiction within the
  predicate it implements. Where a reader derives the implication from natural
  language, the rule is that reader's interpretation, idealized at best, and
  the interpretation also enters the diagnosis. Whether an inspector can
  predict what an edit will do is therefore a
  [decomposition-based answerability](./decomposition-based-answerability.md) question. Where the verdict is
  opaque, the parts are only places to vary and outcomes must be measured: a
  prompt under an adopted model package stays separately editable, and
  predicting an edit from its clauses needs evidence about the package.
- **A located part is a candidate.** A failure rarely
  identifies one faulty commitment. Popper notes that a test may bear on a
  large part of a theoretical system, while holding that some cases do
  identify the responsible hypotheses
  ([Conjectures and Refutations, Chapter 10, section XVI](../../sources/popper-conjectures-and-refutations.ingest.md#quotes)).
  Unchanged text also does not guarantee unchanged consequences; a revision
  is checked against the failure and against other cases.
- **Locating a fault and containing a repair are separate.** A trace can
  implicate a shared rule even when many other parts depend on it. That rule
  can be a repair candidate while checking the edit still requires cases across
  those dependencies ([locating an intervention point does not establish safe repair](../locating-an-intervention-point-does-not-establish-safe-repair.md)).
  Bounded inspection of a repair's effects is not a requirement for
  addressability or for identifying a candidate part.

## Precedent

The classical theory-refinement systems of machine learning,
[EITHER](../../sources/theory-refinement-analytical-empirical-methods.ingest.md)
and [FORTE](../../sources/automated-refinement-first-order-horn-clause-domain-theories.ingest.md),
are the fully addressable case with computed consequences: a Horn-clause rule
set, a proof procedure, and named repair operators. They show that, in such a
setting, proof traces can connect a discrepancy to candidate repair
locations. They do not show unique fault identification, and FORTE's search
can stop before its training cases are consistent. The KB cites them as a
precedent for repair under addressability. It takes neither its paradigm nor
a preference for minimal revision from them.

## Exclusions

- **A latent world model as such.** No unit in it states anything, so it is
  revised without separately stated assumptions or claims to target. An inspectable
  causal model or simulator program can expose those parts and be both a
  world model and an addressable theory.
- **Storage location.** A theory kept in a file is not thereby addressable,
  and addressability does not require a particular store. Traces with an
  index locating conjectures, their parts, and their testing record can
  implement the same addressable objects as separate theory documents.

## Misuse Cases

- Reading mechanically checked consequences into a prose part. For a
  natural-language part, "derived" means interpreted until the part is
  codified.
- Treating a successful local edit as confirmation of the theory that
  motivated it.
- Assuming an addressable prompt's consequences can be read from an adopted
  model reference. The prompt's clauses are stated parts; that does not
  expose the reference's instruction-level rule.

---

Relevant Notes:

- [Tentative theory](./tentative-theory.md) — contrasts: the epistemic status, which requires no structure
- [Four conditions for criticism of stated theories](./theory-builder.md) — extends: the analytical framework whose condition 1 is addressability's minimum; Commonplace's design commits to finer grades
- [System decomposition](./system-decomposition.md) — defined-in: the single-atom case and what an account of coupling adds to a list of parts
- [Representational form](./representational-form.md) — contrasts: notation supplies an editable unit, not an identifiable commitment
- [Decomposition-based answerability](./decomposition-based-answerability.md) — contrasts: whether an edit's consequences can be predicted from the parts
- [Codification](./codification.md) — grounds: the crossing that fixes a part's consequences against a reference, separately from whether those consequences are affordable to inspect
- [Reflection buys addressability](../reflection-buys-addressability.md) — extends: what addressability changes about an improvement pathway
- [Locating an intervention point does not establish safe repair](../locating-an-intervention-point-does-not-establish-safe-repair.md) — extends: separates finding an editable unit or fault candidate from verifying that an edit preserves required invariants
- [Theory refinement combining analytical and empirical methods](../../sources/theory-refinement-analytical-empirical-methods.ingest.md) — evidenced-by: the classical precedent
- [Automated refinement of first-order Horn-clause domain theories](../../sources/automated-refinement-first-order-horn-clause-domain-theories.ingest.md) — evidenced-by: the classical precedent and its search limits
