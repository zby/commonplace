---
type: types/note.md
description: "Standing query on whether a fixed-weight model can use, and separately create, concepts that exist only as written definitions, with a two-part failure condition on unfolding and width, and five tests."
brief: can-a-fixed-model-create-and-use-concepts-stated-outside-its-weights.brief.md
traits: [has-external-sources]
tags: [learning-theory, continual-learning, discovery, context-engineering]
---

# Can a fixed model create and use concepts stated outside its weights?

## Stakes

Commonplace's working conjecture is that a system can keep accumulating knowledge without limit while its model weights stay fixed and each model call stays within a bounded capacity. [Deployed systems can learn from feedback with fixed model weights](../deployed-systems-can-learn-from-feedback-with-fixed-model-weights.md) states the retention half of that conjecture. The capacity half needs more. A growing record fits a bounded call only if later work can replace many retained cases with a few concepts that sort them. If a fixed model can use only the concepts it acquired in training, every new distinction must be spelled out in training-time vocabulary at each use, and the material one call needs grows with the record.

Sutton and Javed place concept formation in weight learning: "Well, so think of all the structuring and generation of new concepts that went into creating the large language models. All that is the weight learning. And you want to be able to continue doing that." ([Sutton and Javed](../../sources/sutton-javed-why-ai-models-stop-learning.ingest.md), verbatim) If they are right about fixed models, the conjecture fails at this point, whatever the retention machinery does. The [research program](../../articles/research-program.md) states the opposite suspicion without a test. This question holds the claim that would have to be true, and what would count against it.

## What counts as a concept here

"Concept" keeps its ordinary meaning: a representation that stands for a kind and is used to sort cases and draw inferences. This note registers no new term.

Under that meaning a written definition is already a concept. A name together with usage conditions that sort cases is a concept in natural-language [representational form](../definitions/representational-form.md): the model takes the stated unit as guidance, and a reviewer can point at it and edit it. A predicate in code is a concept in formal-symbolic form. The two together are the [localized forms](../definitions/representational-form.md#applying-the-labels).

Two descriptive phrases are used below. A **stated concept** has a unit in localized form. A **native concept** is one the model applies without any stated unit in its context. The same concept can be both. The question concerns concepts that are stated and not native.

## Comparison with mathematical definitions

A stated concept is a definition in the mathematical sense. A definition introduces a new name by a condition written in terms that are already available. Those terms may themselves be defined, and every chain ends in terms taken as understood. For a model, the terms taken as understood are its native concepts. This gives depth a meaning: the **depth** of a stated concept is the number of definitional steps between it and native vocabulary.

Four standard features of mathematical definitions bear on the sub-conjecture. They are stated here from general mathematical practice, without a tracked source.

- **A definition can be eliminated.** Any statement that uses a defined name can be rewritten without it by substituting the defining condition. The definition therefore adds no new provable statement. Its whole value is that statements and proofs become shorter, and the unfolded text can grow very fast with depth. Mathematics is the standing case where stacked definitions pay for a bounded reader. That reader is a person who absorbs each definition through practice until using it costs little. A fixed model cannot absorb a definition this way and must load it in every call. Whether stacking still pays under that condition is what the sub-conjecture claims.
- **Only the stated condition may be used.** Mathematics redefines common words such as "group", "field" and "normal". A proof may rely on the defining condition and on nothing else the word suggests. Training enforces this for people, and a proof checker enforces it mechanically. So a redefined word can work, at the price of training or a checker.
- **A definition is one statement of a concept.** One mathematical concept can have several equivalent definitions, and knowing a concept includes knowing examples and consequences. "Concept as something defined" is therefore a simplification: the tests below measure whether the model can work from one stated definition, not whether it has everything a practitioner means by having the concept.
- **Proof checks use, not choice.** A proof shows that a definition was applied correctly. It does not show that the definition was worth making. Mathematicians choose and revise definitions by what they make provable and by which counterexamples they must handle. This is the same split as use and creation below.

The comparison fails at one point. A mathematical definition can be unfolded mechanically. A stated concept in this KB is usually in natural-language form, with usage conditions that the model interprets. Elimination and the effect of an edit are guaranteed in the mathematical case and are empirical questions here.

## The sub-conjecture

A fixed model can create concepts and use them competently when they are stated only in localized form. This includes concepts defined in terms of each other.

Use and creation are separate claims:

- **Use.** Given a stated concept the model lacks natively, the model sorts new cases and draws inferences with it about as well as with a native concept of similar difficulty. [LLM agents may put a definition to work much like code](../llm-agents-may-put-a-definition-to-work-much-like-code.md) conjectures the single-definition case.
- **Creation.** A fixed model, with software that assembles evidence and tests proposals, can write a new stated concept and select it for retention because it improves later work.

Use can hold while creation fails. Then the system depends on people for its concepts and is not open-ended on its own.

**What the claim concedes.** A learner that absorbs a concept into its weights pays once and then uses the concept at little cost. A fixed model pays at every use: it must load the definition and defend it, which means keeping the stated sense from being replaced by a familiar meaning of the same word. [One case for continued weight updates](../one-case-for-continued-weight-updates-rests-on-the-recurring-cost-of.md) rests on this recurring cost. The sub-conjecture does not deny the cost. It claims the cost per call can stay bounded as the record grows, so that it prices progress without stopping it.

The cost stays bounded only if a stated concept can be used from its own definition and a few retained consequences, without loading the concepts beneath it. A proof uses a lemma's statement in the same way, without its proof. The load of a call then depends on its **width**, the number of stated concepts the call must apply together, and not on their depth.

**Failure condition.** The sub-conjecture fails in either of two cases:

- **Use needs unfolding.** Applying a stated concept correctly requires loading the definitions it rests on. Load then grows with depth, and stated concepts help only at shallow depth.
- **Width grows without limit.** As the record grows, single steps need more stated concepts at once than one call can apply together. Use from the definition alone does not help here, because every one of those definitions must be loaded. This is where absorption has its clearest advantage: a practitioner holds many absorbed concepts at little cost.

In both cases accumulation stops where a call can no longer hold what a step needs.

Two KB claims make the first case plausible. [Model-resolved indirection adds interpretation work](../model-resolved-indirection-adds-interpretation-work-to-llm-execution.md): each definition the model must resolve is work inside the call. And [soft degradation can bind before the hard cap](../soft-degradation-often-binds-before-the-hard-cap-when-evidence-fits.md): its complexity dimension reports one-shot accuracy falling with compositional depth at small token counts.

## Evidence so far

- **Shallow use works in this KB, untested.** The vocabulary table in `AGENTS.md` registers about twenty terms with linked definitions. Agents working here apply terms such as [codification](../definitions/codification.md) and [program refinement](../definitions/program-refinement.md) in ordinary work. This is observation under normal operation. No run removed a definition to see whether competence dropped, and several registered terms are close to meanings the model already has. The depth is small and has not been measured: some registered definitions rest on others, as [decomposition-based answerability](../definitions/decomposition-based-answerability.md) rests on [system decomposition](../definitions/system-decomposition.md), but no chain of registered terms has been counted.
- **A familiar meaning competes with the stated one.** The [vocabulary collision ledger](../../reference/vocabulary-collision-ledger.md) lists terms where a registered sense and at least one other sense share a name: two concepts under one name. Each record exists because a written decision was needed to keep them apart. [Vocabulary collisions should be prevented at write time](../vocabulary-collisions-prevented-at-write-time-not-read-time.md) gives the mechanism: when an excerpt drops the qualifier, "the prior pulls toward the common reading". The ledger shows that defending a stated sense costs effort. It does not measure how often an agent resolves the wrong sense.
- **Creation evidence is human-plus-agent.** In [one Commonplace revision](../evidence/commonplace-revision-used-theory-guided-computational-search.md) a model proposed changes from retained theory and the operator selected among them. The KB's registered terms were produced the same way. The autonomous version of the creation claim has no support here. [What gaps remain in our learning loop?](./what-gaps-remain-in-our-learning-loop.md) lists the operator roles that remain.
- **Selection has no checker.** One conceptual paper separates the two abilities creation needs: "Vocabulary autonomy: can it create and reuse new conceptual primitives?" ([vocabulary and verifier gaps](../../sources/beyond-fixed-representations-vocabulary-verifier-gaps.ingest.md), verbatim) and a verifier that can value them. It reports no experiment. [Learning inside a fixed decomposition inherits its mistakes](../learning-inside-a-fixed-decomposition-inherits-its-mistakes.md) explains why a fixed evaluator cannot credit a concept whose value its criteria cannot express. [Can an LLM recognize a useful new concept?](./can-an-llm-recognize-a-useful-new-concept.md) asks whether the model can make that judgment itself.

None of this is a test the sub-conjecture could have failed.

## Tests

Each test compares fresh instances of one fixed model with tools, evidence and budget held equal.

- **Ablation.** Remove the stated unit and keep the task. If the concept is stated and not native, competence on cases that turn on it should drop. No drop means the model had the concept natively or the task did not need it. [A linked note's durable payload](../linked-note-durable-payload-is-what-consumption-path-cannot-supply.md) describes the same ablation for notes.
- **Edit propagation.** Change one usage condition in the stated unit. Verdicts on the cases that condition decides should change, and other verdicts should not. If behaviour follows the old condition, the name is cueing a native meaning and the definition is not in use.
- **Depth.** Define concepts on top of other stated concepts and measure performance against depth, at matched total definition length. Compare with the same content written out flat, which is the unfolded text of the mathematical comparison: every defined name replaced by its defining condition. The stack must beat the flat version by a margin that does not shrink to zero as depth grows. Then test unfolding directly: supply a deep concept with only its own definition and retained consequences, and compare with supplying every definition beneath it. If the lower definitions are needed for correct use, the first part of the failure condition holds.
- **Width.** Set tasks in which one step must apply several stated concepts together, each supplied by its own definition only. Measure performance against the number of concepts. Compare with tasks of the same shape built from native concepts of similar difficulty. A much faster fall for stated concepts locates the width one call can carry. The test measures that limit. It does not show whether real work stays under it, which is unsettled below.
- **Coined name against redefined word.** Give the same definition under a coined compound with no established meaning and under a redefined common word. The prediction is that the coined name is cheaper to use: fewer wrong-sense verdicts and less defensive text needed. The vocabulary-collision note already predicts fewer imported associations for an unfamiliar compound. An equal result would mean that the defence cost does not depend on a competing native meaning, and the failure condition would need restating. Mathematical practice suggests the difference may be removable: redefined words work there once training or a checker holds use to the stated condition.

A creation test needs a selection criterion first, which is unsettled below.

## Limits

A native concept has no stated unit. It is attributed to the model from behaviour, so "the model already had this concept" is an inference and not an observation. The ablation and edit tests therefore show whether the stated unit carries the competence in these cases. They do not show what the weights contain. [The Bitter Lesson selects production methods, not representational forms](../the-bitter-lesson-selects-production-methods-not-representational.md#open-questions) keeps the related open problem of when two formulations express the same concept.

The tests supply the definition to every call. They skip the problem of finding it when needed, since [knowledge storage does not imply contextual activation](../knowledge-storage-does-not-imply-contextual-activation.md).

## Unsettled

- **What is the per-invocation limit on joint use?** The failure condition compares context cost with joint work saved, and both need a measure of how many stated definitions one call can hold and apply together. "Integration capacity" has been used for this limit in discussion. The term is not registered, and it collides with the Integration phase of the [discovery lifecycle](../definitions/discovery-lifecycle.md). The limit may be the soft-degradation boundary under another name, or a distinct quantity.
- **Does the width of a step grow as the record grows?** The second part of the failure condition is about the work, not the model. Whether steps at the edge of a growing record can be arranged to need a bounded number of stated concepts is the claim that [decomposition](./when-do-we-need-decomposability.md) is available where it is needed. The KB has no measurement of how many registered terms its own tasks apply together, or of whether that number has risen.
- **Which sources ground the mathematical comparison?** The comparison section cites none. Two leads need work before they can be cited. The [Lakatos Part I ingest](../../sources/lakatos-proofs-and-refutations-i.ingest.md) covers a dialogue in which a definition is revised under counterexamples, but its retained quotes do not cover that revision. Tall and Vinner's 1981 paper on concept image and concept definition reports students reasoning from their image of a concept in place of its definition, which resembles a native meaning replacing a stated one. It has no tracked ingest.
- **Does codification remove the depth limit?** A stated concept can be [codified](../definitions/codification.md) into a program that applies it. Later calls then use its verdicts without loading its definition, as a program uses a compiled library without reading its source. If that works at each level, depth costs build effort and not call context. It works only where the usage conditions can be made mechanical.
- **Does splitting calls move the limit?** [Under sub-agent decomposition, feasibility is the heaviest fork's net load](../feasibility-is-the-heaviest-forks-net-load.md). Whether a deep stack of stated concepts can be divided so that no fork needs the whole stack is the conceptual case of [when decomposability is needed](./when-do-we-need-decomposability.md).
- **What selects a fruitful concept?** Creation needs a criterion for keeping one candidate concept over another before its later uses are known. The KB has none that runs without a person.
- **Will stronger models make the question moot?** A later model may have a concept natively that today must be stated. That relieves the load for concepts already public at training time. It does not cover concepts a deployment forms afterwards, which is the case this question is about. [Will stronger models dissolve off-weights improvements?](./will-stronger-models-dissolve-off-weights-improvements.md) holds the general version.

---

Relevant Notes:

- [Representational form](../definitions/representational-form.md) — defined-in: the natural-language, formal-symbolic and distributed-parametric labels that separate a stated concept from a native one
- [One case for continued weight updates rests on the recurring cost of using retained experience](../one-case-for-continued-weight-updates-rests-on-the-recurring-cost-of.md) — extends: prices recognition and application of an existing concept across forms and leaves formation open
- [Minimum viable vocabulary is the naming set that most reduces extraction cost for a bounded observer](../minimum-viable-vocabulary-is-the-naming-set-that-most-reduces.md) — grounds: states why a small set of names can lower what a bounded reader must compute, the saving the failure condition weighs against context cost
- [Does LLM guidance speed up the search for new concepts?](./does-llm-guidance-speed-up-the-search-for-new-concepts.md) — contrasts: asks how fast candidate concepts are found, where this question asks whether a stated concept can be used and kept at all
- [A fixed-model house must retain missing procedures for theory use](../a-fixed-model-house-must-retain-missing-procedures-for-theory-use.md) — grounds: a stated concept is usable only if the model already has, or is given, the procedures to apply it
- [A compact cue can activate a methodology already in model weights](../a-compact-cue-can-activate-a-methodology-already-in-model-weights.md) — contrasts: the case where a name works because the concept is native, which the ablation and edit tests must rule out
