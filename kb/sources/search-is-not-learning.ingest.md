---
description: "AmpUp reports that notes distilled from graded practice runs beat BM25 over the same runs on ALFWorld. The comparison tests reuse of guidance, but does not isolate the value of grades."
source: https://www.ampup.ai/blog/search-is-not-learning
captured: "2027-01-01"
capture: htmlparser-with-figure-alt-text
capture_scope: full-source
genre: practitioner-report
snapshot_sha256: f667e96c005c3ae69a218b67c38d8886240185d1e6a84aa680ab65294431435b
ingested: "2027-01-01"
type: types/ingest-report.md
domains: [AmpUp Memory, graded trajectories, ALFWorld, ORCA-bench]
tags: [agent-memory, learning-theory, continual-learning, context-engineering, trace-learning]
learning_claims: true
---

# Ingest: Search Is Not Learning: A Reply to the Bitter Lesson for Agent Memory

## Classification

Rahul Goel [reports AmpUp’s own benchmarks](https://www.ampup.ai/blog/search-is-not-learning) and incidents from his team’s work. He writes as a builder arguing for the company’s memory system, not an independent evaluator.

## Summary

Goel agrees that generic fact extraction can discard details a later query needs. For recurring work he proposes keeping the log but using graded attempts to decide which procedures and warnings to prepare in advance. On 134 unseen ALFWorld household tasks, AmpUp reports that Claude Haiku 5.5 solved 79.1% without memory, 82.8% with BM25 keyword search over 60 practice runs and 97.8% with a note derived from those same runs. The note arm averaged 12.8 decisions per game versus 18.5 with search. The comparison tests the whole change from retrieving examples to reading prepared advice. Separate incident diagnosis and CRM benchmarks illustrate the kind of local knowledge at stake, from misleading feature-flag names to which date counts as closing a deal.

## Quotes

> ALFWorld, Claude Haiku 5.5, 134 unseen games. Games solved: no memory 79.1%, BM25 search over the 60 practice runs 82.8%, note learned from the same runs 97.8%.
> --- `kb/sources/.snapshots/search-is-not-learning.md` @ `sha256:f667e96c005c3ae69a218b67c38d8886240185d1e6a84aa680ab65294431435b` — ALFWorld figure, alt text

## Connections Found

AmpUp offers a concrete answer to [Hatchery’s question about what to precompute](./the-bitter-lesson-for-agent-memory.ingest.md): use recurring tasks to choose the subject and contrasting outcomes to choose the advice. Hatchery already tested a wiki written from logs and task feedback, with gains that varied by model. AmpUp’s ALFWorld comparison against BM25 does not retest that SQL workflow. It adds a case for distinguishing [what an episode’s grade warrants](../theory/checked-outcome-licenses-episode-retention-not-abstraction.md) from what a subsequent test establishes: unseen games test the usefulness of the resulting guidance, not the writer’s explanation of each failure.

## Learning Claims (our opinion)

AmpUp groups past runs by kind of work. A stronger model compares passes and failures within each group and writes when to apply a procedure, which steps worked and what to avoid. A separate model decides before each step which note to supply given the trajectory so far. That lets a call receive a warning even when the acting agent would not know to search for it. The ALFWorld account describes a pre-game read, so it does not establish a benefit from repeating selection at every step.

Against the [theory-builder conditions](../theory/definitions/theory-builder.md), the described notes localize advice in text. Delivery is reported directly; fewer moves provide indirect evidence of consumption, without tracing a decision to a particular instruction. The writer diagnoses mistakes in past attempts, but the article shows no attempt to refute a particular note’s advice. Nor does it show a later round using the result of such criticism. Guidance persists across runs into new problems even though iterative revision remains unestablished.

Goel reserves learning for deriving guidance rather than searching. In Commonplace, a retained episode can also count if it changes later behavior. The reported decision counts support behavioral change for both memory arms relative to no memory. Higher solve rates separately support improvement on this task family, especially with notes. The system can vary the advice it writes; the results do not tell us whether it can [revise the criteria it works within](../theory/learning-inside-a-fixed-decomposition-inherits-its-mistakes.md), such as what earns a pass.

## Extractable Value

1. **Test what grades add to a note.** Using the same practice history rules out access to more episodes as the explanation for the ALFWorld advantage. Comparing notes written with and without explicit grades, with the same writer and delivery rules, would test whether supplying grades helps beyond what the writer can infer from traces. [experiment]
2. **Count misleading answers separately from missed answers.** On 253 ORCA-bench incidents, retrieving prior runs raised root causes found from 6.3% without memory to 7.9%, yet reports naming only wrong causes rose from 28.5% to 33.2%. Notes from 454 graded practice runs scored 35.2% and 7.1% respectively. For KB diagnosis tasks, a success count alone could hide an increase in wholly misleading reports. [quick-win]

## Limitations (our opinion)

The vendor does not specify whether BM25 exposed the grades to the agent. Logs can store outcomes, and a stronger writer could help simply by removing irrelevant steps. Neither the effect of explicit grades nor the need for a separate selector follows from these results. The CRM baseline gives the agent SQL over business data, not search over practice runs. Reported per-game costs ($0.0029 with notes versus $0.0080 with BM25) do not establish how many repeat tasks would repay the cost of grading, writing and maintaining notes.

## Recommended Next Action

Add a worked example to [A checked outcome licenses retaining an episode, not abstracting its explanation](../theory/checked-outcome-licenses-episode-retention-not-abstraction.md) showing why the ALFWorld held-out results support using the note as a whole without validating its diagnoses of individual mistakes.
