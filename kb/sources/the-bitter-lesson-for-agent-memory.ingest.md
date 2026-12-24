---
description: "Hatchery tests searchable event logs as a baseline for agent memory: selective reads beat loading full history on DolphinBench, while the benefit of adding a wiki varies by model on SQL tasks."
source: https://hatchery.build/blog/the-bitter-lesson-for-agent-memory
captured: "2026-12-02"
capture: static-article-html
capture_scope: partial-source
genre: practitioner-report
snapshot_sha256: 8db4831922fff110b54b559b897a48ca6c4e2ed681b38fac71f84ed6758aa7fb
ingested: "2026-12-02"
type: types/ingest-report.md
tags: [learning-theory, agent-memory, context-engineering, continual-learning, evaluation, trace-learning]
domains: [agentic log search, DolphinBench, sleep-time wiki, cross-session transfer]
learning_claims: true
---

# Ingest: The bitter lesson for agent memory

## Classification

Arjun Kumar reports [Hatchery's benchmark runs](https://hatchery.build/blog/the-bitter-lesson-for-agent-memory) with the Tardigrade agent. He describes the tools, costs, and task traces from the team's own setup; the concluding memory design is a proposal, not a tested system.

## Summary

Rather than predict at write time which facts a future task will need, Tardigrade retains verbatim events and lets the agent choose what to read using full-text search and read-only SQL. On DolphinBench it reports 85.7% at $4.73 versus Graphon's self-reported 84.0% at $11.84 with the leaderboard model. In a separate three-model comparison, selective search beat loading the entire 500K-token history at each tier, at roughly one eighth to one tenth the cost. The article also reports strong long-history recall on BEAM and LongMemEval; on LongMemEval V2 a system using grep over transcripts scored slightly higher. For transfer across 40 related SQL tasks, adding an after-task reflection wiki to searchable history helped some models but made little difference for others. Kumar proposes caching frequent answers and indexing less frequent ones while keeping the log searchable; the benchmarks do not test that hierarchy.

## Quotes

> CL-Bench database_exploration mean reward. Opus 5.5: stateless 0.422, raw logs 0.768, raw logs plus wiki 0.757.
> --- `kb/sources/.snapshots/the-bitter-lesson-for-agent-memory.md` @ `sha256:8db4831922fff110b54b559b897a48ca6c4e2ed681b38fac71f84ed6758aa7fb` — figure accessible description

> Sonnet 5.5: stateless 0.350, raw logs 0.407, raw logs plus wiki 0.634.
> --- `kb/sources/.snapshots/the-bitter-lesson-for-agent-memory.md` @ `sha256:8db4831922fff110b54b559b897a48ca6c4e2ed681b38fac71f84ed6758aa7fb` — same figure, Sonnet

> In this direction, we tested a memory system without any encoding or consolidation step. For retrieval, we let the agent run SQL queries and FTS5 search on its own event logs.
> --- `kb/sources/.snapshots/the-bitter-lesson-for-agent-memory.md` @ `sha256:8db4831922fff110b54b559b897a48ca6c4e2ed681b38fac71f84ed6758aa7fb` — Memory system

> Encoding and consolidation in memory systems compress raw events into a store, aiming to reduce uncertainty in future queries during retrieval. However, this approach loses valuable information by trying to guess future queries.
> --- `kb/sources/.snapshots/the-bitter-lesson-for-agent-memory.md` @ `sha256:8db4831922fff110b54b559b897a48ca6c4e2ed681b38fac71f84ed6758aa7fb` — Deferring compression until query time

> On DolphinBench, using the leaderboard&#x27;s GPT-5.6 Luna model, the raw-log approach scores 85.7% at $4.73, beating Graphon (84.0% at $11.84) at less than half the cost and outperforming memory stores like Mem0 (70.7% at $96.21) at a twentieth of the cost.
> --- `kb/sources/.snapshots/the-bitter-lesson-for-agent-memory.md` @ `sha256:8db4831922fff110b54b559b897a48ca6c4e2ed681b38fac71f84ed6758aa7fb` — Results, agentic search beats specialised systems

> Drawing from cognitive science, we classify memory tests into recall and transfer. Recall tests whether an agent can retrieve information from past events verbatim, while transfer tests whether it can apply general rules or concepts learned from those events to a new situation.
> --- `kb/sources/.snapshots/the-bitter-lesson-for-agent-memory.md` @ `sha256:8db4831922fff110b54b559b897a48ca6c4e2ed681b38fac71f84ed6758aa7fb` — Benchmarks

> An example of a task from DolphinBench, which tests recall and transfer of preference
> --- `kb/sources/.snapshots/the-bitter-lesson-for-agent-memory.md` @ `sha256:8db4831922fff110b54b559b897a48ca6c4e2ed681b38fac71f84ed6758aa7fb` — Benchmarks, DolphinBench example

> Episodic recall
> --- `kb/sources/.snapshots/the-bitter-lesson-for-agent-memory.md` @ `sha256:8db4831922fff110b54b559b897a48ca6c4e2ed681b38fac71f84ed6758aa7fb` — benchmark table, LongMemEval V1 row, Tests column

> Semantic &amp; procedural recall
> --- `kb/sources/.snapshots/the-bitter-lesson-for-agent-memory.md` @ `sha256:8db4831922fff110b54b559b897a48ca6c4e2ed681b38fac71f84ed6758aa7fb` — benchmark table, LongMemEval V2 row, Tests column

> Long-horizon recall
> --- `kb/sources/.snapshots/the-bitter-lesson-for-agent-memory.md` @ `sha256:8db4831922fff110b54b559b897a48ca6c4e2ed681b38fac71f84ed6758aa7fb` — benchmark table, BEAM row, Tests column

> An example of a task from Continual Learning Bench, which tests transfer of knowledge across sessions
> --- `kb/sources/.snapshots/the-bitter-lesson-for-agent-memory.md` @ `sha256:8db4831922fff110b54b559b897a48ca6c4e2ed681b38fac71f84ed6758aa7fb` — Benchmarks, Continual Learning Bench example

> CL-Bench database_exploration (40 SQL episodes, mid-run schema migration, medium effort).
> --- `kb/sources/.snapshots/the-bitter-lesson-for-agent-memory.md` @ `sha256:8db4831922fff110b54b559b897a48ca6c4e2ed681b38fac71f84ed6758aa7fb` — CL-Bench results figure caption

> Adding sleep-time wiki consolidation helps smaller and mid-tier models (+0.227 on Sonnet 5.5, +0.134 on Haiku 5.5, and +0.118 on GPT-6 Luna), reduces to +0.039 within run-to-run spread on GPT-6.1 Sol, and disappears on the strongest models (-0.004 on GPT-6.1 Terra and -0.011 on Opus 5.5). Wikis act as a scaffold for weaker models, while stronger models reconstruct what they need better from the raw event log.
> --- `kb/sources/.snapshots/the-bitter-lesson-for-agent-memory.md` @ `sha256:8db4831922fff110b54b559b897a48ca6c4e2ed681b38fac71f84ed6758aa7fb` — Dreaming adds no gain over logs on strong models

> While letting a model search the event log for every query might in principle lead to better performance, it might not be practical for all tasks.
> --- `kb/sources/.snapshots/the-bitter-lesson-for-agent-memory.md` @ `sha256:8db4831922fff110b54b559b897a48ca6c4e2ed681b38fac71f84ed6758aa7fb` — Maximising the epistemic value of search

> Information scent also prevents the class of problem where an agent gives up search too early.
> --- `kb/sources/.snapshots/the-bitter-lesson-for-agent-memory.md` @ `sha256:8db4831922fff110b54b559b897a48ca6c4e2ed681b38fac71f84ed6758aa7fb` — Memory as an index over past events

> In addition to these, summaries of logical episodes in the event logs could also act as an index.
> --- `kb/sources/.snapshots/the-bitter-lesson-for-agent-memory.md` @ `sha256:8db4831922fff110b54b559b897a48ca6c4e2ed681b38fac71f84ed6758aa7fb` — Memory as an index over past events

> We propose a design for a memory system that&#x27;s built as a hierarchy of derived views over an immutable event log.
> --- `kb/sources/.snapshots/the-bitter-lesson-for-agent-memory.md` @ `sha256:8db4831922fff110b54b559b897a48ca6c4e2ed681b38fac71f84ed6758aa7fb` — A bitter-lesson friendly memory system

> This essay doesn&#x27;t go deeper into an implementation of this approach and how it performs.
> --- `kb/sources/.snapshots/the-bitter-lesson-for-agent-memory.md` @ `sha256:8db4831922fff110b54b559b897a48ca6c4e2ed681b38fac71f84ed6758aa7fb` — A bitter-lesson friendly memory system, closing paragraph

> Run read-only SQL queries directly against the event log.
> --- `kb/sources/.snapshots/the-bitter-lesson-for-agent-memory.md` @ `sha256:8db4831922fff110b54b559b897a48ca6c4e2ed681b38fac71f84ed6758aa7fb` — single-session log, query

> Run SQLite FTS5 full-text search across events in the log, returning ranked snippets.
> --- `kb/sources/.snapshots/the-bitter-lesson-for-agent-memory.md` @ `sha256:8db4831922fff110b54b559b897a48ca6c4e2ed681b38fac71f84ed6758aa7fb` — single-session log, search

> It searches for &quot;electronics price&quot; in the event log, spots <code>items_g2</code> and <code>prc_v2</code> around event positions 67-68. Then it runs a query (<code>&quot;SELECT ... FROM events WHERE position &gt;= 76 OR record LIKE &#x27;%prc_v2%&#x27;&quot;</code>) to read the exact post-migration tail.
> --- `kb/sources/.snapshots/the-bitter-lesson-for-agent-memory.md` @ `sha256:8db4831922fff110b54b559b897a48ca6c4e2ed681b38fac71f84ed6758aa7fb` — CL-Bench, Opus 5.5 with raw logs

> Log plus wiki setup: each task enters the agent, which appends to and searches the event log and produces feedback. After each task, a reflection step reads the event log and the task feedback and writes notes into a wiki, which the agent reads on the next task. The log only setup is the same loop without the reflection step and the wiki.
> --- `kb/sources/.snapshots/the-bitter-lesson-for-agent-memory.md` @ `sha256:8db4831922fff110b54b559b897a48ca6c4e2ed681b38fac71f84ed6758aa7fb` — Log + wiki setup, figure accessible description

## Connections Found

DolphinBench supports the distinction in [Preserve evidence without making history the next context](../notes/checklist-for-agentic-memory-systems.md#preserve-evidence-without-loading-history) but qualifies its advice about when to read traces. Finding a user's coffee preference to place an order is ordinary execution, not audit. The agent can read the relevant turn without loading thousands of unrelated ones. The comparison with [Anthropic's memory experiments](./components-of-agent-memory.ingest.md) turns on the baseline: a gain over stateless sessions can reflect access to prior work. Only the comparison with logs already searchable measures the added value of Hatchery's reflection-and-wiki step on its SQL suite.

## Learning Claims (our opinion)

The raw-log agent uses earlier experience without changing its model: after a database migration, a search for electronics prices led Opus to past events naming the new price column, which it used in a successful query. Against the [theory-builder criteria](../theory/definitions/theory-builder.md), the column choice is identifiable in written SQL, and its consumption is visible in the later query. That supports reuse of stated content. It does not show the agent criticizing a particular schema claim or carrying that criticism into another round. The wiki arm gives a second agent task grades and logs to revise named pages between episodes. Those pages persist into later sessions within the run, but neither a grade nor a revision alone shows which claim was challenged or whether later work used the correction.

Improvement has separate evidence here: agents with searchable history earned higher mean rewards than stateless agents on later work in the same database suite. The reported traces make reuse a plausible explanation; the transfer test does not establish a general improvement in database reasoning. Replacing the model behind the same search tools tests which models can exploit that history, not whether an individual model learned to search better over time.

The post's Bitter Lesson framing narrows [the Bitter Lesson's shift of compute from execution to design](../theory/the-bitter-lesson-applies-compute-to-design-not-execution.md). Dropping write-time extractors avoids premature human compression, but Tardigrade's raw-log setup only appends events and runs FTS5 and read-only SQL lookup at query time; it does not search over or select new methods, representations, or checks from experience. Querying an archive for already-recorded text is retrieval lookup rather than Sutton's search over candidate designs. A sharper reading of the post's Bitter Lesson claim is that learning should stay in model-weight training while the memory store serves as a minimal read interface — a weights-centered stance contrasted with learned external artifacts in [the Bitter Lesson selects production methods, not representational forms](../theory/the-bitter-lesson-selects-production-methods-not-representational.md). The benchmarks do not test that hypothesis either: they swap frozen models behind fixed search tools rather than comparing weight-side learning against a [deployed system](../theory/the-deployed-system-not-the-model-is-the-unit-of-learning.md) that searches and revises its own memory structures or procedures from feedback.

## Extractable Value

1. **Use searchable history as the baseline for consolidation.** On the SQL suite the wiki added 0.227 mean reward for Sonnet but changed Opus by −0.011 relative to logs alone. Both arms retained the same access to history. This tests that reflection pass and its wiki together, not the value of all prepared notes. [experiment]
2. **Distinguish access to a trace from automatic loading.** When a question turns on an unanticipated detail, a ranked snippet can locate a turn and a verbatim read can recover its context. This gives a concrete test for a KB memory interface: can an agent answer a routine question whose evidence was not selected for a summary? [quick-win]

## Limitations (our opinion)

The partial static capture contains both default DolphinBench panels but not the alternate LongMemEval and BEAM panels; the prose and separate model-gain chart do not permit checking every cost and comparator behind the headline. Leaderboard entries compare whole systems, not identical agents with only the stored representation changed. Search control, tool interfaces, and what gets retained can all differ, so a lower competitor score does not isolate information loss at write time. The SQL wiki comparison is narrower and better matched, but uses one suite with repeated schema-dependent tasks. It does not measure the latency saved by precomputing a frequent answer, or test whether reconstructing an explanation from logs can replace maintaining one across unrelated problems. Four of the five benchmarks test recall of facts already present in past turns rather than tasks requiring newly discovered procedures or abstractions, and the concluding L0/L1/L2 cache-index-log hierarchy is itself a hand-designed proposal with no selection loop for creating or revising its derived views.

## Recommended Next Action

Add an evaluation question to [Preserve evidence without making history the next context](../notes/checklist-for-agentic-memory-systems.md#preserve-evidence-without-loading-history): can the acting agent recover an omitted detail for an ordinary task without loading the full trace?
