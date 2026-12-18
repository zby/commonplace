---
type: types/note.md
description: "Standing query on whether proposal-selection loops over natural-language and formal-symbolic artifacts around fixed model weights can originate needed new concepts and abstractions, or hit a ceiling requiring weight updates."
traits: [has-external-sources]
tags: [learning-theory, continual-learning, discovery]
---

# Can fixed-weight systems form new concepts in localized forms?

## Stakes

Even if delivering retained knowledge were costless and infallible and usable context unlimited — removing [the recurring use-time cost case for continued weight updates](../one-case-for-continued-weight-updates-rests-on-the-recurring-cost-of.md) — an open-ended learner with fixed model weights would still stall if new concepts and abstractions could only be formed by updating `distributed-parametric` weights.

Richard Sutton and Khurram Javed frame concept and abstraction formation as a central reason to keep updating weights after deployment: "Well, so think of all the structuring and generation of new concepts that went into creating the large language models. All that is the weight learning. And you want to be able to continue doing that." ([Sutton and Javed](../../sources/sutton-javed-why-ai-models-stop-learning.ingest.md), verbatim) They connect that capability directly to world modeling and planning: "there’s no instances of learning the model and then planning with the model in our field." ([Sutton and Javed](../../sources/sutton-javed-why-ai-models-stop-learning.ingest.md), verbatim) — "At least not with self-discovered abstractions." ([Sutton and Javed](../../sources/sutton-javed-why-ai-models-stop-learning.ingest.md), verbatim)

This query asks how far search, criticism, and retention in [localized forms](../definitions/representational-form.md#applying-the-labels) (`natural-language` claims and instructions paired with `formal-symbolic` code, schemas, and checks) around fixed weights can originate new concepts, and where weight plasticity becomes necessary. It stays open while fixed-weight loops lack clean demonstrations of autonomous concept origination outside human-framed search skeletons or human-assisted inquiry.

## Current answer

Existing KB notes separate three pieces of the problem without settling the ceiling:

- **Search over localized forms vs. fixed formal grammars.** [The Bitter Lesson selects production methods, not representational forms](../the-bitter-lesson-selects-production-methods-not-representational.md) separates compute-driven search and selection from whether the retained product is weights, prose, or code. However, [learning inside a fixed decomposition inherits its mistakes](../learning-inside-a-fixed-decomposition-inherits-its-mistakes.md): searching inside a pre-declared symbolic grammar selects among expressions that grammar already admits rather than inventing distinctions outside it.
- **Natural language as a pre-formal prototype stage.** [Improvements outside the admitted formal language need a pre-formal stage somewhere](../unformalized-improvements-need-a-pre-formal-stage-in-the-loop.md) argues that natural language can state, criticize, and revise candidate distinctions before any formal schema admits them. Once a distinction stabilizes, naming it can [amortize later recognition of shared structure](../recognition-not-linking-is-the-hard-problem-in-knowledge-systems.md) and [codification](../definitions/codification.md) can turn formalizable parts into mechanical rules or checks.
- **Compositional uptake is not origination.** Fixed-weight agents can apply novel post-training definitions supplied in context when those definitions compose primitives already present in pretrained competence. Following an authored definition demonstrates compositional uptake; it does not show that an autonomous fixed-weight loop will notice the shared structure across episodes and coin the concept on its own.

## Unsettled

- **Expressive and evaluative span of pretrained primitives.** Which needed abstractions in software, research, and system operation can be constructed by recombining a frozen base model's linguistic and formal repertoire, and which domains (such as dense sub-symbolic regularities or unfamiliar formalisms where intermediate candidates look unpromising to pretrained priors) require weight updates to form usable internal features?
- **Originating concepts without human problem framing.** Reported fixed-weight discovery systems optimize inside human-supplied skeletons and evaluators ([six reported self-improvement paths expose bounded redesign surfaces](../evidence/six-reported-self-improvement-paths-expose-bounded-redesign-surfaces.md)), while human-assisted KB loops still rely on an operator to decide [what is worth understanding next](./what-gaps-remain-in-our-learning-loop.md). What selection signal warrants keeping an unfamiliar distinction that initially lengthens an account before its downstream reach appears?
- **Separating formation ceilings from delivery and context ceilings.** When a fixed-weight system fails to develop a unifying abstraction across many runs, what diagnostic test separates an inability to form the concept in localized artifacts from retrieval misses, context interference, or premature commitment to an earlier framing?

---

Relevant Notes:

- [One case for continued weight updates rests on the recurring cost of using retained experience](../one-case-for-continued-weight-updates-rests-on-the-recurring-cost-of.md) — contrasts: isolates the recurring per-decision cost of recognizing and applying existing concepts from this open question of originating new ones
- [The Bitter Lesson selects production methods, not representational forms](../the-bitter-lesson-selects-production-methods-not-representational.md) — grounds: establishes that scalable search and selection need not write their retained outputs into model weights
- [Improvements outside the admitted formal language need a pre-formal stage somewhere](../unformalized-improvements-need-a-pre-formal-stage-in-the-loop.md) — grounds: explains how natural-language prototyping states and criticizes candidate distinctions outside a loop's current formal vocabulary
- [Learning inside a fixed decomposition inherits its mistakes](../learning-inside-a-fixed-decomposition-inherits-its-mistakes.md) — grounds: bounds purely formal localized search when the required distinction lies outside the admitted representation
- [What gaps remain in our learning loop?](./what-gaps-remain-in-our-learning-loop.md) — contrasts: tracks the broader autonomy gaps in fixed-weight proposal-selection loops, including originating new inquiry when nothing has failed
- [Representational form](../definitions/representational-form.md) — defined-in: defines distributed-parametric and localized forms on the consumption path
