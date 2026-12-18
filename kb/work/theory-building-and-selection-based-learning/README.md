# Theory building and selection-based learning

Posed 2026-12-15 by the operator, in conversation with an agent (Claude Fable 5.2). Restated 2026-12-16 at the operator's direction, after the goal narrowed. The goal and the fixed points are the operator's. The other files hold agent proposals unless they say otherwise.

## Goal

1. **Tidy the vocabulary.** This is the first goal. Deregister "theory builder", find what depends on it, and say which other terms those dependents can use.
2. **Describe Commonplace from terms that are registered:** what it is, what its parts are, and how they work together.

The workshop began with a wider question: how to state the specialized system Commonplace builds, and what work "theory builder" and "reflective" do in that statement. The record of that phase is in [hypotheses.md](./hypotheses.md).

## Fixed by the operator

- **Selection-based learning stays as the base.** It is broader than what Commonplace builds, and that is intended. As first fixed (2026-12-15) it was a definition of a kind of learning. It is now a view, and what Commonplace builds is described by the mechanisms the view picks out.
- **The main line is the article** [Continual learning with fixed model weights](../../articles/continual-learning-with-fixed-model-weights-llm-selected-updates.md). This workshop is secondary to it.
- **"Theory builder" need not be a registered term** (2026-12-15). It is to be used in the ordinary way, and deregistered (2026-12-16). Our own machinery does not need it, or "software factory".
- **The terms for the parts and mechanisms are the selection-based view, the proposal-selection loop and the reflective system.** On 2026-12-15 the operator named "selection-based learning" and "reflective system". Since `5e32186b9` (2026-12-16) [selection-based learning](../../theory/definitions/selection-based-learning.md) names a view of learning systems and the [proposal-selection loop](../../theory/a-proposal-selection-loop-requires-search-evaluation-and-retention.md) names the mechanism.
- **"Reflective selection-based learner" is withdrawn** (2026-12-16). The operator accepted it on 2026-12-15 and withdrew it once the term stopped naming a kind of learner: "not good any more". No replacement phrase is fixed.
- **"Reflective self-improvement by selection" is withdrawn** (2026-12-16), for the same reason. Selection-based learning is a view, not a subgroup of learners, so "by selection" distinguishes no process from any other. The proposal in the draft description (deleted 2026-12-18) to adopt the main article's phrase is rejected. Describe Commonplace by its mechanisms instead: the proposal-selection loop and the reflective system. It was removed on 2026-12-16 from the root README, `kb/index.md`, the bootstrapping article and its brief, and the [learning-loop question](../../theory/questions/what-gaps-remain-in-our-learning-loop.md); the README and index now use the wording of the draft description, since replaced by the research focus. It is still live in the main article, which has a [handoff](./remove-the-withdrawn-phrase-from-the-main-article.md). Whether the boundary ladder in the [definition](../../theory/definitions/selection-based-learning.md#system-boundary-class-of-changes-and-horizon), which names a step "self-improvement by selection", needs the same change is undecided.
- **The statement of Commonplace's focus moved to its own workshop** (2026-12-17). The operator returned to stating the focus by representational form: learning in natural-language and symbolic forms. That workshop closed on 2026-12-18. The statement is the [research focus](../../reference/commonplace-declared-frame.md#research-focus) in the declared frame. The draft description was deleted the same day, and its unsuperseded sections moved to the [research programme rewrite](../research-programme-rewrite/material-from-the-draft-description.md), which now owns the rewrite of the research note.
- **Commonplace learns by doing** (2026-12-16). Separate phases only for learning remain possible. Every piece of work is done on the assumption that the system will later need to learn from it. The phrase keeps its common sense, skill rising with practice, as an aim and not an established property.
- **Product and system coincide only during bootstrapping** (2026-12-16). Once built, the system will be used for other tasks and should learn on its own.
- **Learning is optional in a deployed system** (2026-12-16). Without it the system is an advanced knowledge base. With it the system is expected to be much more capable and harder to maintain.
- **The boundary decides which features the system has** (2026-12-15). Commonplace relies on operator interventions. Claims about it name whether the operator is inside the boundary.
- **Learning is read over a horizon** (2026-12-15). The default is the system's whole future, or until the system removes a change on purpose. A horizon is stated only when readings conflict. A product is inside the system only when the system stores it and later uses it. The definition of selection-based learning says this, and kept it when it became a view.
- **Inventing a concept that compresses the knowledge base is wanted.** Such a concept is proposed and selected like any other change.
- **Reflection connects to theory building.** Preserve the distinction in [H4](./hypotheses.md): explaining a method, changing it, and using criticism of its stated rationale to guide a change are different achievements. The last is a candidate account of how the two meet, not a definition of reflection.
- **Preserve the four conditions and checks during deregistration** (2026-12-16). Keep them as an analytical framework without prescribing a project-wide sense of the term. A retained winner and a retained criticism that shapes the next investigation are not interchangeable.
- **Separate learning about a subject from revising methods and criteria.** A learner can revise domain explanations under fixed procedures. Separate the source of experience from the timing of learning: ordinary work can supply evidence for a later dedicated inquiry.

## What would close it

1. "Theory builder" is deregistered: the vocabulary row is removed, the four-condition framework and checks remain usable, and each dependent is treated or listed with an owner. See [the decisions and remaining choices](./deregistering-theory-builder.md#decisions-and-remaining-choices).
2. Use prose or the existing schema label for criticism during cleanup. The [decomposition and search workshop](../decomposition-and-search/README.md) develops the idea through system decomposition and debugging. Neither deregistration nor the description waits on a decision about registering a term.
3. A description of Commonplace built from registered terms is placed where the root README and the main article can use it. Done on 2026-12-18: the [research focus](../../reference/commonplace-declared-frame.md#research-focus) in the declared frame, used by the root README and the KB index.
4. The resulting library edits are made, or listed with an owner. Then this directory is deleted.

A partial result is useful. Item 1 can close without item 3.

## Files

All files were revised on 2026-12-16 to the vocabulary of `5e32186b9`. Where a file records an earlier result, it now says what that result means in the current terms.

- [deregistering-theory-builder.md](./deregistering-theory-builder.md) — the dependents of the term, what each uses it for, the terms that could replace it, and the decisions needed.
- [remove-the-withdrawn-phrase-from-the-main-article.md](./remove-the-withdrawn-phrase-from-the-main-article.md) — handoff for the two local edits the main article needs, and the files left outside it.
- [residual-wording-fixes-from-the-selection-audit.md](./residual-wording-fixes-from-the-selection-audit.md) — seven local wording fixes proposed by the deleted audit of selection-based learning and not yet applied.
- [naming-consultation.md](./naming-consultation.md) — what two other models proposed for the names, and the errors they found in the first draft.
- [substitution-test.md](./substitution-test.md) — each use of "theory builder" in the theory notes read with only a proposal-selection loop asserted in its place.
- [reading.md](./reading.md) — what the library says about theory builders and proposal-selection loops, reflection and the boundary, and the two senses of "learns".
- [orientation.md](./orientation.md) — how "theory building" is used outside the KB in December 2026.
- [hypotheses.md](./hypotheses.md) — the first phase: five hypotheses, three checks from a sibling workshop, and background ideas with no task attached.
- [wording-migration-exclusions.md](./wording-migration-exclusions.md) — 22 files the learning and improvement wording sweep left to this workshop.

## Library changes already made from this workshop

- The definition of [selection-based learning](../../theory/definitions/selection-based-learning.md) and its checks gained the horizon and the rule for products.
- The note now titled [A proposal-selection loop requires possible rejection, not covariance or replication](../../theory/selection-based-learning-turns-on-rejection-not-covariance.md) was written, from two new ingests.
- The vocabulary table and the collision ledger now separate "learning", the process, from "improvement", the outcome.
- The definition type spec asks for a search of the words a definition fixes and for a stated relation to overlapping definitions.
- "Theory builder" was deregistered (2026-12-16): removed from `AGENTS.md` and the unification ledger, added to the [collision ledger](../../reference/vocabulary-collisions/theory-builder.md), reframed in place as the unregistered four-condition framework and checks, updated across the analysis schema, ingest instructions, tags, and theory notes. See [deregistration-change-packet.md](./deregistration-change-packet.md).

## Not done, and known limits

- The eight articles and `commonplace-builds-a-theory-builder-and-tests-whether-it-learns.md` (full rewrite) remain to be updated or checked by their owners.
- The rewrite of the research note belongs to the [research programme rewrite](../research-programme-rewrite/plan.md).
- Campbell's "Evolutionary Epistemology" (1974) was identified as bearing on selection by criteria applied before use. It was not read, and nothing here may be attributed to it.

## Bookkeeping

- Evaluation boundary: claims about outside usage rest on `orientation.md` and inherit its limits. Claims about the KB cite the file read.
- Commits for this workshop carry `Workshop: kb/work/theory-building-and-selection-based-learning`.
- The operator delegated two [theory-builder tag wording fixes](./wording-migration-exclusions.md#tag-wording) to this workshop. Changing the tag's name or membership, or the analysis record schema, needs the operator's decision.
