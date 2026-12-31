# What can fit in the next context?

[Workshop](./README.md) · [Argument in §2](./outline.md#2-how-can-researchers-build-on-one-anothers-discoveries)

**Use:** explain why one investigation can continue across contexts. The argument does not establish that agents choose worthwhile problems or get better at solving them.

## What the library already supplies

- [Can a fixed model create and use concepts stated outside its weights?](../../theory/questions/can-a-fixed-model-create-and-use-concepts-stated-outside-its-weights.md) distinguishes inheriting a definition, a judgment about a case and a consequence. In the [studio study](./examples/silent-question-shift.md) a successor can inherit the distinction, a checked verdict and a way to test another checklist.
- [Abstraction can remove prerequisites for the next advance](../../theory/abstraction-can-remove-prerequisites-for-the-next-advance.md) explains when a successor may skip an earlier construction. A reviewer can reuse the test without repeating the search for examples. A dispute about which verdict the requester intended can still require reopening the original brief.
- [Dividing prerequisites across specialists is not reducing them](../../theory/dividing-prerequisites-across-specialists-is-not-reducing-them.md) rules out an easy inference. Using more sessions may distribute the same work. Only a result that lets the successor dispense with earlier work reduces what it needs to reconstruct.
- [Can an LLM recognize a useful new concept?](../../theory/questions/can-an-llm-recognize-a-useful-new-concept.md) states the problem the passage hands to the next section: successful use today need not reveal which distinction will matter tomorrow.

## How far the context argument goes

Let C be the token capacity. The first investigation leaves a transcript of length T, including a handoff of length H. The next step, given that handoff, needs W more tokens, including checks and writing the next result. Suppose T ≤ C and H + W ≤ C < T + W.

Then this continuation fits with the handoff but not with the whole transcript. We have assumed the handoff suffices and the first agent can record it before running out of space. We have not excluded a shorter route to the result.

The argument repeats for any finite chain if all the prerequisites needed together at each step fit alongside the new work. Total work and storage can grow. A long chain could repeat a trivial operation. Nothing in the inequalities explains how to select a fruitful next question.

The [resource-limits proposal](../../theory/proposals/retained-theories-compared-with-retained-traces-under-resource-limits.md) separates needing intermediate results from preferring a retained theory to reconstruction. Its terminology remains unadopted. If a reader needs the inequality, the fixed-model concept question is the first place to consider adding it. No separate note proposed.
