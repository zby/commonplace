# Why the research program needs memory research

Even a complete record of yesterday’s work leaves a question for today: **which parts of the thinking will we have to do again?**

Suppose we keep every decision about which notes belong under a topic. An agent judging a new note could read the history and work out where earlier reviewers drew the line. After a thousand decisions that may take more model calls than the task is worth. A short rule and two borderline examples might let the agent make as good a decision in one pass. The history still matters when a new case calls the rule into question.

Now ask which notes *already carry* the tag. A program can list them. There’s no need to have a model reconstruct the list or an author keep a second list up to date. Commonplace once let authors certify that a topic page covered every member. [Agents still searched](../../reference/adr/140-tag-heads-are-selective.md). Making a search unnecessary didn’t reliably save it.

## What the comparisons are for

The [memory research](../../agentic-systems/topics/memory.md) gives us alternatives to compare. Who should see a correction? An agent answering a question might need a warning about an obsolete rule. An editor who receives the correction could instead repair the instructions that repeat it. The [comparison of correction mechanisms](../../agentic-systems/comparisons/memory/correction-propagation.md#repairing-standing-prose) shows why updating a source list alone can leave old advice in circulation. It doesn’t tell us which repair costs less.

Where [LLM inference is expensive](../../theory/llm-recompute-cost-inverts-the-store-vs-recompute-default.md), ask what reasoning the next agent can skip. Count the inference spent deciding what to save, preparing it, checking whether it applies and correcting it. Compare with asking a model to work from the records and with [having software do the parts it can](../../theory/frontloading-spares-execution-context.md). Check what readers miss as well as what they save. Some tasks may become affordable for the first time.

## What would the agents themselves learn?

Keeping a difficult case preserves **what happened**. Turning it into a useful example changes **how successors encounter that lesson**. The harder question is whether experience with those choices changes **how agents handle the next discovery**.

In the [article replacement](./brainstorming/memory-map.md), one link identified a document with three uses of the old source. Reading the whole document was an option. Would agents recognize when that approach stops working because advice has been copied into independently used checklists? Would they change what authors record for those copies without imposing the extra work on every author?

That is one way to explore [the third hypothesis](../../articles/what-should-one-generation-of-ai-agents-leave-for-the-next.md#3-method-change-can-agents-discover-what-to-investigate-next). The comparison suggests what to look for. It does not show that agents have learned to make the choice.
