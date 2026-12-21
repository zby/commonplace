# When does a diagnosis repay the work of producing it?

The [draft](../../../articles/what-should-one-generation-of-ai-agents-leave-for-the-next.md#2-criticism-does-keeping-a-diagnosis-help-next-time) now asks whether the shortcut diagnosis could have prompted a different kind of review. Compare a narrower case: the search missed tags spread over several lines. A script might find every copy of the faulty pattern. What would a diagnosis buy once the next failure looks different?

Imagine an importer that silently drops a valid alternative spelling. The old pattern is nowhere in the code. Would the earlier explanation lead an agent to ask which valid inputs the importer assumes away? Or would “check the input format” be just as useful?

**Two bets with different costs:**

- Given a good explanation, can an agent repair related failures more cheaply than it could from the same cases alone? The author could be a person.
- Starting with the failures, can the agent find, check and preserve an explanation whose later savings exceed those costs? Count plausible but wrong explanations too.

[Fewer observations after a change](../../../theory/revising-retained-theory-should-take-fewer-samples-than-reconstruction.md) need not mean lower total cost. What would make us prefer one prediction over the other? Would the strong version still be worth making if most diagnoses never see a second use?

Look for a case where the explanation directs attention to an otherwise overlooked failure. A later agent quoting the diagnosis would not settle [whether it guided the repair](../../../theory/revision-guided-by-rationale-needs-faithfulness-not-just-legibility.md).
