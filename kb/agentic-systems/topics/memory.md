# Agent Memory

An agent spends an afternoon tracing a failure to a missing check. What
should it leave for the next agent? The full investigation, a short
explanation, a check that runs automatically, or some combination of the three?

The full record may let a successor reconstruct the answer. The explanation
may save it that work. A program may catch the next occurrence without a
model call. But what if the next failure looks different, or the explanation
turns out to be wrong?

Commonplace’s [research program](../../reference/commonplace-declared-frame.md#research-focus)
asks how agents can learn to represent knowledge for uses they cannot
anticipate. We compare memory systems to find out what choices agents have:
what to keep, how to bring it to the right decision and how to correct it.

Start with the [agent-memory landscape](../comparisons/memory/agent-memory-landscape.md),
a source-grounded snapshot of 243 analyses from November 2026. Use the
[comparison table](../comparisons/memory/memory-systems-table.md) to find
candidate mechanisms, then read the linked per-system records before making
an architectural claim.

## Focused comparisons

- [How memory reaches the next decision](../comparisons/memory/read-back-mechanisms.md) —
  compare whole-block loading, recency windows, internal and external consumers,
  and explicit recovery in Hermes, Nemsy, OpenKB, Hindsight and sqz.
- [How corrections propagate through retained memory](../comparisons/memory/correction-propagation.md) —
  distinguish store updates, retrieval freshness, prose repair and consumer
  copies across six systems, including OpenKB's source-list cleanup and
  Project Wiki's host-led correction.

## Research questions

### What work does memory save?

Compare [three ways to get an answer](../../theory/llm-recompute-cost-inverts-the-store-vs-recompute-default.md):
ask a model to derive it, have ordinary software compute it on demand, or
reuse an earlier result. If the agent reads an answer and repeats the whole
investigation anyway, what did storing it buy?

Look for work that shifted to someone else. A summary may spare a reader
several model calls but require another agent to review it after each change.
A standing reminder costs attention on every task, including those where it
never helps. Even when the whole history fits, [a model may overlook the
relevant passage](../../theory/soft-degradation-often-binds-before-the-hard-cap-when-evidence-fits.md).

The [design study](../../theory/designing-agent-memory-systems.md) starts
with who needs the result. The [future-work agenda](./README.md#future-work)
proposes tests of delivery and correction.

### What information is retained?

Distinguish a record of what happened from the conclusions and procedures
derived from it. Can a successor [find, load, combine and judge](../../theory/agent-memory-needs-discoverable-composable-trusted-knowledge-under.md#four-tests-for-remembered-knowledge)
what it needs within the task’s budget? The [memory accounts](../comparisons/memory/systems.md)
trace retained objects and consumers; the
[landscape's curation discussion](../comparisons/memory/agent-memory-landscape.md#curation-changing-retained-content-does-not-certify-new-knowledge)
compares the transformations identified in its frozen population.

### Who decides what enters memory?

An automatic write can still depend on model judgment, fixed rules or caller
selection. The [write-admission comparison](../comparisons/memory/agent-memory-landscape.md#admission-human-decisions-model-proposals-and-software-gates-differ)
separates code-wired routes from instructions that merely ask an agent to save
something. Follow each table row to its scope and evidence basis.

### How is retained information selected for later use?

Ask who initiates a read, which selector runs, and who receives the result.
Memory selected for a maintenance model is not necessarily delivered to an
answering agent. Read [How memory reaches the next decision](../comparisons/memory/read-back-mechanisms.md)
for concrete contrasts, or begin with the
[landscape's read-back analysis](../comparisons/memory/agent-memory-landscape.md#read-back-unsolicited-supply-need-not-infer-relevance)
and use the [per-system accounts](../comparisons/memory/systems.md) to trace
the full route.

Does a more selective read reduce distraction without missing information
needed for the task?

### What happens when information changes or becomes invalid?

Updating a source, invalidating a fact and repairing every dependent summary
are different operations. [How corrections propagate](../comparisons/memory/correction-propagation.md)
traces those boundaries and proposes multi-interface experiments.
The [curation findings](../comparisons/memory/agent-memory-landscape.md#curation-changing-retained-content-does-not-certify-new-knowledge)
provide candidates for investigation, not a guarantee of complete correction.
Check which consumer and derived representation each inspected route reaches.
Can automatic injection coexist with reliable withdrawal of stale context?

### How does experience modify future behavior?

Retaining a trace does not establish that later behavior changes.
The [trace-learning discussion](../comparisons/memory/agent-memory-landscape.md#trace-learning-one-classification-different-durable-changes)
distinguishes wired update routes and their limits. Follow the
[Workflow & Recovery topic](./workflow.md) when the experience comes from a
multi-step run, and [Knowledge & Verification](./epistemic.md) when a retained
conclusion must be checked before reliance.

### What evidence establishes that memory improves performance?

A retrieval route, an observed read and a controlled improvement are separate
findings. The frozen landscape distinguishes
[static wiring from narrow observations of experiment artifacts](../comparisons/memory/agent-memory-landscape.md#wiring-dominates-the-observation-exception-is-narrow);
neither establishes causal performance improvement.

Compare later work with and without the proposed aid. Give both groups the
original records if the question is what a summary adds. At comparable
quality, count the model calls and tokens spent producing, finding, checking
and using the summary, including retries. Track human judgment and ordinary
computation separately. At a fixed budget, what could agents accomplish
that they couldn’t afford before?

## Find systems and data

- [Current memory accounts and profiles](../comparisons/memory/systems.md) —
  generated at each build from accepted analyses.
- [Memory comparison research and datasets](../comparisons/memory/README.md) —
  landscape, table and CSV, with their snapshot boundaries.
- [Systems Directory](../../agentic-system-analyses/current-analyses.md) —
  whole-system overviews and frozen evidence boundaries.
- [Methods & Data](../methods.md) — evidence classifications, population
  selection and interpretation.

[All research topics](./README.md) · [Comparisons](../comparisons/README.md)
