---
type: types/note.md
description: "Use as a public reply when someone cites Hatchery's bitter-lesson article, or its one-SQLite-database summary, as the solution for agent long-term memory."
traits: [has-comparison, has-external-sources]
tags: [agent-memory, context-engineering, learning-theory]
---

# Are searchable raw logs enough for agent memory?

Raw logs are a good source, and full-text search over them is a strong baseline. But logs plus search are not a complete solution. They let the agent look things up by wording, time and session, but not by the kind of thing it needs, and they make it repeat work it has already done. In our own project the logs are temporary: we take out what must last, with enough evidence for it to stand alone, and [accept losing the rest](../reference/adr/149-session-logs-expire-and-lasting-content-is-extracted.md).

The case for logs comes from Hatchery's article [The bitter lesson for agent memory](../sources/the-bitter-lesson-for-agent-memory.ingest.md). Its agent queried its own event logs with SQL and full-text search. On DolphinBench it scored 85.7% for $4.73, against 70.7% for $96.21 with Mem0, a dedicated memory store. The article is more careful than the summary "one SQLite database is enough". It says that searching the log for every query "might not be practical for all tasks", and it proposes a cache and an index on top of the log.

## Raw logs plus search is already a structure

Logs with search are not the unstructured option. They let an agent look things up by wording, time and session. So the question is not whether to have structure, but which routes to provide. We expect an added route to help when it [matches what the agent knows](../theory/what-an-agent-knows-should-predict-which-indexes-improve-recall.md) as it starts looking.

Often it does not know the wording. An agent about to change a design knows that it should check for an earlier decision, but not how that decision was phrased. Suppose decisions are marked as such, by a directory, a file name or a field. The agent can then search among decisions only. In December 2026 a search for "transcript" matched nearly 1,400 Markdown files in our knowledge base. Only five of them were accepted design decisions.

We don't expect the same marking to help an agent asked what a colleague said yesterday. Speaker and time, which the logs already record, often narrow that search to a handful of turns. For questions like that one, we expect logs plus search to be enough.

The article objects that preparing memory in advance "loses valuable information by trying to guess future queries". That is a good objection to extracting a few facts and discarding the rest. Choosing which kinds to mark is also a decision about the future. But it predicts what agents will know when they look, not their particular queries. We think that is easier, because [one procedure prompts the same kind of lookup in many different cases](../theory/what-an-agent-knows-should-predict-which-indexes-improve-recall.md#why-tasks-may-be-easier-to-anticipate-than-questions). It is made once and reused, and a poor choice can be corrected while the records still exist. This is our reasoning, not a tested result.

Marking what kind of thing a record is does not settle whether to keep it. Because we let the logs expire, the objection does apply to us there. Suppose an agent tracks down a memory leak and records the cause and the fix. A month later someone wants the exact command that reproduced it. Unless that command was saved, it is gone. We accept such losses because we do not want to keep and search everything forever. A system whose main job is recalling past conversations may reasonably choose the opposite.

The article does address agents that give up too early: its index would hold strong cues pointing into the log. But its example is an index of episode summaries, organized by what happened rather than by kind of knowledge. An agent looking for a decision must still guess which episode contains it.

## Injecting memories does not avoid the problem

Another answer is to have the system put the right memories into the context automatically. Sometimes a simple signal, such as a file path or a tool name, is enough to choose them. Without one, [something has to judge what is relevant](../theory/rule-based-context-selection-needs-a-pre-existing-signal.md) to the current task. A separate model can do that and spare the main agent's context, but this [moves the judgment rather than removing it](../theory/semantic-work-can-be-relocated-but-not-eliminated.md). It may work well alongside structure, which gives either model a smaller place to look.

## Logs alone make the agent repeat its work

Suppose an agent is investigating why a service keeps failing. A full-text index can help it find the incident reports. It cannot tell the agent what the incidents have in common.

What if even the relevant evidence is too much to consider in one context window? The agent can [work through the reports in stages](./can-an-agent-read-an-archive-larger-than-its-context-window.md). It might build a table with one row per incident: which version was running, what changed just before the failure and what restored service. It can then compare those rows to see whether the same change preceded several failures.

**Why discard that table at the end of the investigation?** The agent already did the work of assembling it to answer the first question. A later investigator asking which fixes lasted could start with those same rows. Without it, someone may have to assemble the incident histories again. Even if the rows survive somewhere in the log, the next agent must find them and work out which later corrections apply.

Perhaps nobody will need the table again. Perhaps only its author can tell which service each version number refers to. The cost of keeping it for others is [the extra work needed for reuse](../theory/llm-recompute-cost-inverts-the-store-vs-recompute-default.md#what-does-it-cost-to-keep-work-already-done): explaining the entries, linking them to evidence, keeping them current and making them easy to find and check. How much work would that save the next investigator?

## What the evidence shows, and what it does not

Hatchery's benchmarks mostly test recall: finding something already stated in the history. Raw logs do well there, as one would expect. One suite, 40 SQL episodes, tests transfer from earlier sessions to later ones. On it, Hatchery compared logs alone with logs plus a wiki written by an agent after each task. The wiki raised Sonnet 5.5's mean reward from 0.407 to 0.634 and also helped two smaller models. It added nothing for Opus 5.5 (0.768 with logs alone, 0.757 with the wiki) and little or nothing for the two strongest GPT models tested.

That counts against assuming that prepared notes always help. It does not settle the matter, because it is one suite and one way of writing a wiki. The cache, index and log hierarchy that the article proposes is also untested: the article leaves its implementation and performance for later.

Structure has its own failures. Things get misfiled, and no category is guaranteed to be complete. The worst case is a category that looks complete, because the agent then [stops before a search that would have found more](../theory/indexes-lower-recall-when-they-suppress-retrieval-that-would-find-more.md). So broad search should stay available as a fallback, over all the notes and whatever logs still exist, especially when a miss would be costly.

## What would show us wrong

Give the same agent the same history in two arrangements: searchable logs alone, and the same logs plus filed, maintained notes. Let both use temporary notes during each investigation. Vary how many records an answer must combine and how often later questions need the same intermediate results. A third arrangement, the notes without the logs, would show what letting the logs expire costs. Then compare:

- the total cost at equal quality, including writing, filing and maintaining the notes;
- how often the agent misses a relevant item;
- how often it wrongly concludes that nothing exists.

We expect the notes to cost less and miss fewer relevant items as investigations combine more records and reuse more of the same intermediate results. If searchable logs alone match the notes on both counts even there, we are wrong about those benefits.

We are more cautious about false "nothing exists" conclusions. With ordinary filing, we expect only that the notes will not make them more common, since a missing entry can mislead the agent. We expect a reduction where the filing has been checked for completeness. More of them in the first case, or no fewer in the second, would also count against us.

These comparisons ask what maintaining notes adds to searchable logs. In Commonplace we chose a shared wiki for that work. Even a clear advantage for maintained notes wouldn’t tell us whether a wiki was the best way to organize them.

---

Relevant Notes:

- [Ingest: The bitter lesson for agent memory](../sources/the-bitter-lesson-for-agent-memory.ingest.md) — evidenced-by: retained quotations for the benchmark results, the objection to guessing queries and the proposed hierarchy
- [Retaining episode evidence keeps a distilled rule open to re-examination](../theory/retaining-episode-evidence-keeps-a-distilled-rule-open-to.md) — see-also: why a saved conclusion should carry the evidence behind it
- [Retained theories compared with retained traces under resource limits](../theory/proposals/retained-theories-compared-with-retained-traces-under-resource-limits.md) — see-also: a proposal working through when repeated reconstruction becomes too costly
- [What does a learning system gain by retaining a theory?](./what-does-a-learning-system-gain-by-retaining-a-theory.md) — see-also: the wider, still untested case for saving explanations
