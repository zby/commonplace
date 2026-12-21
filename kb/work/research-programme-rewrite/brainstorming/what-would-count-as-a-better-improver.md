# What would count as a better improver?

[Recursive application](./recursive-application.md) explains how agents could investigate their own methods. What does the [third conjecture](../draft-research-article.md#3-method-change-can-agents-discover-what-to-investigate-next) predict beyond that? Neon’s review of the draft at `9a3871389` challenges the example below. The challenge turns on what we want to establish.

## Is reusing a tool enough?

Suppose an agent builds a tool that flags edits authors later undo. A successor sees reviewers qualifying claims that authors eventually delete. It changes the review instructions: ask whether the argument needs the claim before adding qualifications.

The tool now flags authors *restoring* claims. Reviewers have been removing claims that other arguments depend on. A successor revises the instructions again, this time to check dependencies.

Neon’s objection: perhaps we’ve shown only that the tool helps debug a regression introduced by the first revision. The counterargument: [a reusable instrument can make later improvement cheaper](../../../theory/improvements-can-accumulate-without-compounding.md#feedback-into-later-improvement-is-the-distinction). Why should its reuse disqualify it?

## Which comparison answers which question?

- **Did the tool help with the second repair?** Hold the first revision fixed. Would successors without the tool find and correct the dependency problem as cheaply? Would a reminder to inspect reversals recover the benefit?
- **Was the whole sequence worthwhile?** Compare with keeping the original procedure. Include damage from mistaken deletions, tool upkeep and the cost of the repairs. A cheaper repair can coexist with a net loss.
- **Did agents get better at deciding what to investigate?** If we hand both groups the disputed deletions, [the replay starts too late](../../../theory/compounding-is-tested-in-later-improvement-not-by-the-accepting-metric.md#paired-replay-cannot-test-changes-to-noticing). Who noticed the pattern in ordinary work? Who proposed looking at reversals in the first place? What problems went unnoticed because authors worked around an edit instead of undoing it?

A fault that predates the new procedure would make the regression explanation less plausible. Treat independence as an evidential gradient rather than a binary definition: catching a regression is real operational reuse, but discovering an independent, pre-existing fault in ordinary work is what tests whether agents got better at deciding what to investigate. Decide which claim belongs in the article before asking one example to establish all three.

## Why reflection alone does not guarantee compounding

It is tempting to think [reflection](../../../theory/definitions/reflective-system.md) settles this: if the subject of learning is learning itself, and changes to the method causally govern later learning, then working learning should compound by construction.

Reflection supplies the causal path, not the outcome. Three gaps remain even when a system is reflective about its own methods:

- **Shallow fixes vs. a better improver.** A loop can repeatedly fix real, observable bugs without improving how it discovers deeper ones. In [Niklaus’s Meta-Harness run](../../../sources/niklaus-evolve-the-harness.ingest.md), automated search cleared shallow I/O and tool-call plumbing bugs for large benchmark gains, then plateaued while leaving the selection rule and deeper reasoning limits untouched. Catching a regression from our own last edit is the same kind of local repair: useful, but not yet evidence that the improver itself got stronger.
- **Aspect-relative blind spots.** Reflection only reaches what the self-representation and signals expose. A reversal-flagging tool cannot notice faults that authors quietly work around, and a loop cannot improve an evaluation or selection rule that sits outside its update space.
- **Net cost and diminishing returns.** Even genuine improvements to the learning method can accumulate locally without compounding if upkeep, false alarms, or newly introduced regressions consume the savings.

So reflection explains *how* learning about learning can compound, not *that* it will. The article still needs to distinguish weak compounding (an instrument makes a local repair or regression catch cheaper) from strong compounding (changes to the method help successors notice and diagnose independent, pre-existing faults—including faults in the selection rules themselves—at net positive value).
