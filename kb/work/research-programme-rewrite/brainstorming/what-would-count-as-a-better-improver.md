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

A fault that predates the new procedure would make the regression explanation less plausible. But must the later fault be independent of the first change, or is independence useful evidence for a stronger claim? Decide which claim belongs in the article before asking one example to establish all three.
