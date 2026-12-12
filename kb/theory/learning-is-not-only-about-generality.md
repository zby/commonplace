---
description: Per Simon, any capacity change is learning; accumulation is the basic operation, explanatory-reach its key property (facts low, theories high); capacity splits into generality vs reliability/speed/cost
type: types/note.md
traits: [has-external-sources, title-as-claim]
tags: [learning-theory]
---

# Learning is not only about generality

People often equate learning with generality: knowing more, handling more cases, and covering wider scope. But making something more reliable, faster, or cheaper is equally learning. A system that can now multiply without hallucinating has learned, even though it handles no new cases. Capacity is not a single axis.

Herbert Simon's definition grounds this: "learning is any change in a system that produces a more or less permanent change in its capacity for adapting to its environment." By this definition, almost every KB improvement is learning. But not all capacity changes are equal: a typo fix and a design principle discovery both increase capacity, but on different dimensions and at different scales.

## Generality — how widely does the capacity apply?

| Change | Scope | Example |
|--------|-------|---------|
| Fix a typo | One retrieval | System can now match a query it would have missed |
| Sharpen a description | One note's findability | All queries that might match this note work better |
| Add a connection | Two notes' mutual discoverability | Navigation between these ideas now exists |
| Define structured sections for a type | All future notes of that type | Every related-system note gets consistent structure |
| Discover a design principle | All future decisions in that area | "Types and directories are orthogonal" applies broadly |
| Improve methodology | All future KB operations | The verifiability gradient changes how everything constrains |

The scope axis contains a qualitative distinction, not just a quantitative one. **Accumulation** — adding knowledge to the store — is itself a learning operation, and the most basic one. But what you accumulate varies in [explanatory-reach](./first-principles-reasoning-selects-for-explanatory-reach-over.md). At the narrow end are **facts** — "the key is on the table," a specific claim, a particular observation. At the broad end are **rules and theories** — "types and directories are orthogonal," a design principle, an abstraction. Both are genuine learning through accumulation. Explanatory-reach is the property that distinguishes them: facts are adaptive knowledge (useful for the immediate context but don't transfer), while theories are explanatory knowledge (they apply in contexts they weren't designed for, because they capture structure rather than circumstance).

Fact accumulation is real and valuable — [AgeMem's](./memory-management-policy-is-learnable-but-oracle-dependent.md) 23-49% improvement on task completion comes entirely from storing and retrieving the right facts. But facts alone don't compound into deeper understanding. Positing an abstraction and recognizing particulars as instances of it is the operation that produces theories — and [recognizing what the particulars share](./recognition-not-linking-is-the-hard-problem-in-knowledge-systems.md) is its expensive step. Theories are the highest-explanatory-reach items accumulation can store.

[Argyris's single- and double-loop distinction (snapshot required)](../sources/argyris-organizational-learning-and-mis-1977.ingest.md) separates error correction that leaves underlying objectives and policies unquestioned from inquiry that questions governing values. This note interprets that distinction as rough regions on the generality axis: single-loop changes tend to be narrower because they retain the governing commitments, while double-loop changes can be wider because those commitments enter the update space.

A [task-facing methodology](./theory-and-methodology-form-a-two-layer-execution-system.md) can increase capacity by making an existing argument usable within the executor’s context budget.

## The compound — reliability, speed, cost

Capacity has a second cluster of dimensions that tend to move together: **reliability** (how consistently it works), **speed** (how fast), and **cost** (how cheaply). These form a compound because they often improve simultaneously — [codification](./definitions/codification.md) is the clearest example, where moving from LLM to deterministic code improves all three at once. The [verifiability gradient](./verifiability-gradient.md) distinguishes changes that make behavior easier to check. The compound also includes mechanisms besides codification: conventions improve reliability, caching improves speed, derived skills reduce cost.

The generality trade-off is the primary dynamic: [constraining and extraction can trade generality for reliability, speed, or cost](./constraining-and-extraction-both-trade-generality-for-reliability.md). By this note's analogy, learning can occupy either rough region: codifying one check into a script resembles single-loop change, while changing what authors are expected to justify, as in the [earlier decision to distinguish evidence from reasoning in claim notes](https://github.com/zby/commonplace/blob/a8203ab20e1be7fa02ebebcf4a449476752bf67a/kb/theory/claim-notes-should-use-toulmin-derived-sections-for-structured.md), resembles double-loop change.

When experience yields a retained change that improves later execution, [learning occurs at the deployed-system level](./deployed-systems-can-learn-from-feedback-with-fixed-model-weights.md), even with fixed model weights.

## Other dimensions

Generality and the compound don't exhaust what matters. A verified claim is more useful as a premise than an unverified one — not because it improves the system's current capacity, but because it improves its **capacity to learn further**, making the artifact load-bearing for future reasoning. Composability is a meta-capacity: the ability to build on what the system already knows.

## Sources

- Herbert Simon: "Learning is any change in a system that produces a more or less permanent change in its capacity for adapting to its environment."
- Chris Argyris: [Organizational Learning and Management Information Systems (snapshot required)](../sources/argyris-organizational-learning-and-mis-1977.ingest.md) — primary source for the single-/double-loop distinction; its mapping to generality is this note's interpretation.
- [Knowledge acquisition](https://en.wikipedia.org/wiki/Knowledge_acquisition) — extracting and structuring knowledge from sources; one region on the learning spectrum, not a separate activity.

---

Relevant Notes:

- [constraining and extraction can trade generality for reliability, speed, or cost](./constraining-and-extraction-both-trade-generality-for-reliability.md) — extends: the two mechanisms that operate on the generality trade-off defined here
- [constraining](./definitions/constraining.md) — defined-in: constrains the interpretation space, trading generality for reliability, speed, and cost
- [codification](./definitions/codification.md) — defined-in: mechanical application can improve reliability without narrowing the requirement
- [first-principles reasoning selects for explanatory-reach](./first-principles-reasoning-selects-for-explanatory-reach-over.md) — grounds: Deutsch's reach criterion (registered here as explanatory-reach) distinguishes facts (adaptive, no explanatory-reach) from rules (explanatory, with explanatory-reach)
- [recognition, not linking, is the hard problem in knowledge systems](./recognition-not-linking-is-the-hard-problem-in-knowledge-systems.md) — mechanism: converting facts into rules turns on recognizing what they share, which is where the cost falls
- [memory management policy is learnable but oracle-dependent](./memory-management-policy-is-learnable-but-oracle-dependent.md) — exemplifies: AgeMem learns a policy for managing facts (when to store, retrieve, summarize) but operates entirely on facts, never producing rules or explanatory-reach
- [A method's ceiling bounds the method, not the transfer it already made](./a-method-ceiling-bounds-the-method-not-the-transfer-already-made.md) — extends: reliability, speed, and cost gains inside a fixed automation envelope transfer no responsibility away from people
