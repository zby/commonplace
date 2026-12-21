# The utility problem of agent memory

**Parked question, 21 December 2026.** When is preserving the results of LLM inference a better investment than repeating the inference? This came out of the [research program](../../articles/what-should-one-generation-of-ai-agents-leave-for-the-next.md). No experiment or change to the memory system is proposed here.

## What keeping everything would settle

Suppose we kept every input, decision and intermediate result we were allowed to keep. We could still spend more on finding and understanding the relevant parts than on solving the next problem afresh. Even when [replaying a complete history can reproduce the computation](../../theory/proposals/retained-theories-compared-with-retained-traces-under-resource-limits.md#unlimited-replay-can-substitute-for-retained-computation), the time or context needed may be out of reach.

A useful starting distinction from [Larkin and Simon](../../sources/larkin-simon-why-a-diagram.ingest.md): two descriptions can support the same inferences without making them equally cheap. Keeping the record preserves options. Preparing an index, explanation or program spends resources now to make some of those options cheaper later.

## The cost that recurs even on a miss

Suppose a reviewer once spent an hour qualifying a claim that the author eventually deleted. We could tell every reviewer to ask who needs a claim before trying to repair it. The question might save an hour next time. What does it cost across the reviews where it changes nothing?

[Minton’s utility problem](../../sources/minton-utility-of-ebl-aaai88.ingest.md) is a close precedent. A learned rule can spare a solver part of its search. Testing whether the rule applies also takes time. PRODIGY estimated the savings per application, weighted them by how often the rule applied and subtracted the average cost of matching it. Experience could overturn the initial estimate.

The [April discussion of promotion costs](./2026-04-23-experiment-split.md#experiment-6-promotion-economics) asked which observations deserve a permanent home. Ask separately which ones deserve to occupy a model’s attention. Removing a reminder from every review needn’t mean deleting the case that suggested it.

## What changes when inference is expensive?

Take LLM inference as the main computational expense in the work we care about. It can be worth doing more ordinary computation to avoid a model call. But a program can list documents carrying a tag much more easily than it can judge whether they deserve it. For each decision, compare:

- **Reason again.** Give the model access to the original records. Sometimes the new question is easier than finding and checking an old answer.
- **Compute on demand.** Let software do the part with a clear rule. Count the model work left to request, interpret and check the result.
- **Prepare for reuse.** Keep an answer, explanation, skill or executable check. Count the work of producing it, deciding when it applies, correcting it and recovering from mistaken use.

Compare later work of similar quality. Count input and output tokens, repeated calls and retries across the whole process. Moving a judgment to another model call may [free space without reducing total inference](../../theory/semantic-work-can-be-relocated-but-not-eliminated.md). Track human judgment separately. Also ask what becomes possible under a fixed budget that was previously unaffordable.

Two leads for later reading: [distilling repeated reasoning into a written skill](../../sources/reason-wide-not-deep-distilled-skills.ingest.md) and [using a reasoning model to train a smaller retriever](../../sources/amortized-reasoning-index.ingest.md). They preserve different results in different forms. Their reported measures are not a common estimate of total cost.

## What remains open

A diagnosis may suggest an investigation nobody anticipated. Past use counts cannot price that possibility. And an agent that estimates the future value of every observation could spend more on those estimates than it ever saves. [Russell and Wefald](../../sources/russell-wefald-principles-of-metareasoning.ingest.md) ask when further computation is itself worth doing. The [open-ended work economics workshop](../open-ended-work-economics/README.md#what-remains-unsettled) asks how to make that choice when the possible returns are hard to specify.

If we return to this, look for a decision made **before** its consequences were known. Did agents change how they handled a different discovery after seeing a reminder ignored, a shortcut checked again or a useful case lost? Who noticed the problem? What cheaper alternative did they consider? A good choice about one reminder is different from a better way of choosing what to pass on.
