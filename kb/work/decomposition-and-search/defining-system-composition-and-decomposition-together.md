# Handoff: define system composition and system decomposition together

The operator wants the next agent to develop a paired definition and work out how to use it in Commonplace. Start from the registered [system decomposition](../../theory/definitions/system-decomposition.md). The [earlier rename](./rename-recursive-decomposition-to-system-decomposition.md) has happened. Do not repeat it. Return a proposed definition and a recommendation on how to publish and use it. This handoff alone does not authorize a library migration.

## State the relationship once

We were asking how to decompose a learner even when our task was to **build** one. A designer can stipulate which parts to connect. An investigator examining a running learner must establish which account of its parts fits. Both can use the same knowledge of component behavior and coupling.

Try this wording, not as a settled definition:

> A **system composition** specifies how components with given rules of behavior are coupled to form a whole. To compose a system is to construct or specify such an arrangement.
>
> A **system decomposition** describes a given whole in terms of such a composition. It states the component rules and coupling on which the account relies.

Test whether the nouns name distinct things or the same arrangement considered from two directions. Distinguish the arrangement from the activity of building it, and an account from the act of discovering it. Do not force a distinction where either direction is natural. Keep bare *composition* and *decomposition* available for ordinary uses.

For orientation, write `S = K(A, B)` for a system built by coupling components A and B according to K. Given A, B and K, ask what follows about S. Given S, seek A, B and K. The second problem need not have a unique answer. Given A, K and a requirement on S, one can instead seek a suitable B. This last question connects analysis to improvement. The notation illustrates the questions; do not make exact identity a condition that rules out the existing idealized accounts.

## Make the pair earn its keep

Use the existing sorting example in both directions. A designer connects stages that each preserve all records. Passing each output unchanged to the next suffices to derive preservation for the pipeline. An investigator who observes only that no records disappeared cannot infer that wiring or even that every stage preserved every record. A stage could set records aside and another restore them. What evidence would justify the proposed account? What would remain unknown about equal keys?

Then use a learner. A designer connects a candidate generator to a checker whose verdict controls installation. Observing only the installed results need not reveal that checker. A direct calculation could give the same results. Show what a reader would say about the stipulated design, the implementation and the evidence for the latter. Do not settle the [selection-based learning question](./what-depends-on-selection-based-learning.md) by definition.

Preserve what existing readers rely on: one level suffices, feedback is possible, an atom is relative to the account, and the whole may count as one atom. Check proofs as well as machines. Explain where exactness, idealization and lack of verification apply. A design stipulation is not evidence that an implementation conforms. Check [decomposition-based answerability](../../theory/definitions/decomposition-based-answerability.md) and [addressable theory](../../theory/definitions/addressable-theory.md) for unintended changes. Keep the distinction between present parts and production history. A coordinate change alone supplies neither component rules nor coupling. Use the existing Ashby grounding for what it actually supports; the proposed pair is our formulation.

## Can a reader use one definition note for two terms?

The practical problem is not just where to put the prose. An author may need only one term, while a reader or reviewer may need the contrast. **One term per concept does not imply one concept per file.** Find out where Commonplace actually assumes the latter. Distinguish a writing convention, a mechanical constraint and a reader inconvenience.

- Inspect the [definition type](../../types/definition.md), [schema](../../types/definition.schema.yaml), [theory contract](../../theory/COLLECTION.md), [link vocabulary](../../reference/link-vocabulary.md) and active vocabulary in `AGENTS.md`. The type template uses a singular term; the schema does not itself declare a term count. Check what authoring, review, lookup and validation actually use before proposing changes.
- Examine [single-loop and double-loop learning](../../theory/definitions/single-loop-and-double-loop-learning.md), [collection and text contract](../../reference/definitions/collection.md), and *atom* in the existing definition. Can a reader start from either name and recover the right meaning? Which precedents cover two equally important terms rather than an auxiliary one?
- First try one short note with both names visible and the shared account stated once. Compare keeping the existing path, giving the pair a joint title and path, and using two linked notes if a real consumer needs separate targets. Consider the cost of breaking existing references as well as that of maintaining duplicated text. Do not assume fragments work in every link slot.
- Show the actual vocabulary entry or entries, first-mention wording and links for a note using only composition, one using only decomposition, and one using both. Show how an author records a `defined-in` dependency where permitted. Can someone find uses of just one term when its meaning changes? Can a reviewer check both boundaries without treating them as synonyms? If a tool fails, identify the exact assumption and smallest remedy; do not generalize the schema on speculation.

## Return and stop

Return the shortest workable draft, the worked uses, the strongest objection to the proposed arrangement, and a change map separating necessary edits from optional improvements. Say what you checked and what remains uncertain. If ordinary conventions already work, demonstrate that and recommend no framework change. If a scope change or a new type, link rule or tool change seems necessary, bring the concrete failing example to the operator before implementation. Keep drafts in this workshop, validate edited artifacts and coordinate with any concurrent vocabulary work. The wider [mathematical investigation](./system-space-decomposition-and-learning.md) need not be finished first.
