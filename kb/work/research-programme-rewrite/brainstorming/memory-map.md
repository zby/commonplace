# Which choice could the memory map change?

The [draft](../../../articles/what-should-one-generation-of-ai-agents-leave-for-the-next.md#2-criticism-does-keeping-a-diagnosis-help-next-time) asks why a reviewer would look up the history of a topic page. What alternatives to a standing review question does the survey suggest? Which would change [how agents pass on the next discovery](./passing-on-questions.md)?

Start with a correction: a reviewer discovers that an earlier explanation was wrong. How does the next agent avoid repeating it?

- Replace the explanation at its source. What if later instructions copied it?
- Keep the original and a correction. What if retrieval brings back only the original?
- Check for dependence on the old explanation when someone proposes a change. What if that dependence was never recorded?

These are design possibilities, not findings about surveyed systems. Look in the [memory landscape](../../../agentic-systems/comparisons/memory/agent-memory-landscape.md) for a documented contrast that changes which possibility we would consider. Where does each design spend effort: deciding what to keep, finding it later or propagating revisions?

What observation from ordinary work would help choose between them? Counts of mechanisms cannot tell us which choice saves work. If the contrast clarifies [retention](./retention.md) or [criticism](./criticism.md), use it there. Otherwise consider leaving the survey to [step 2](../plan.md#2-connect-memory-research-to-learning-how-to-represent-knowledge).
