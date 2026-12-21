---
description: "A batch editor shows why a successor can skip an earlier construction in a new proof yet still face the cost of checking that the running code meets its specification."
type: types/note.md
traits: [title-as-claim, has-comparison]
tags: [learning-theory, continual-learning, context-engineering, agent-memory]
---

# Abstraction can remove prerequisites for the next advance

A successor can build something new on top of an achievement they could not reconstruct in the time available. The crucial distinction is between what the new work **depends on** and what its author **has to understand**.

An index can make a proof easier to find. A good exposition can make it easier to follow. A lemma can let the successor skip the proof altogether. If the successor has grounds to accept the lemma and can establish that its hypotheses hold, they can use its conclusion in a new proof. The earlier reasoning still supports the result, but following that reasoning has ceased to be a prerequisite for extending it.

## Three mornings of work

Imagine a fresh agent session each morning. The agents are building an editor for a knowledge base in which one note can declare another a prerequisite. The editor must keep this directed graph free of cycles.

**On the first morning**, an agent builds a query that answers whether one note can reach another by following prerequisite links in the current graph. The answer is exact. A note reaches itself by a path of length zero.

**On the second morning**, a successor works out how to check a proposed link from A to B. Reject it exactly when B already reaches A. Since the graph starts free of cycles, any new cycle must use the proposed link. Removing that link from the cycle leaves a path from B to A. Conversely, any such path completes a cycle with the new link.

The successor can now offer an operation: given a graph free of cycles, add a requested link if the result would remain free of cycles, otherwise refuse and leave the graph unchanged. The argument works whether the query searches the graph on demand or consults a table kept up to date after each edit.

**On the third morning**, another successor wants to accept or reject a whole batch of additions. Checking each link against the original graph would miss a cycle formed by two new links, A to B and B to A. Instead, apply the operation successively to a private copy and publish the copy only if every addition succeeds. Assume no concurrent edits.

Why does this accept every safe batch? Every intermediate graph is a subgraph of the proposed final graph. If the final graph has no cycle, no intermediate graph can have one. And if every addition succeeds, the operation's guarantee establishes that the final graph has no cycle.

The third agent has solved a problem the second agent did not solve. Its argument needs the exact conditions for accepting a link. It needs neither the path argument nor even the fact that the editor uses a reachability query. **The second advance supplied a new starting point for the third.**

## What to leave for a successor

For a fixed-weight agent with limited usable context, the design question is which parts of today's reasoning tomorrow's agent can safely omit. In the editor, retaining only “the operation prevents cycles” would lose something essential. An operation that refuses every link also prevents cycles. The third agent could prove that accepted batches are safe, but not that every safe batch will be accepted.

This gives a [test for what an abstraction leaves out](./sound-abstractions-withhold-answers-while-idealizations-accept-errors.md): could two implementations satisfy the stated guarantee yet give different answers to the successor's question? If so, the successor needs a stronger guarantee or further evidence. An author can run this test in advance only for questions they can already specify.

A useful handoff preserves the conditions of use, what the operation promises under those conditions, and [grounds for relying on that promise](./an-insufficient-summary-precedes-the-source-rather-than-replacing.md). Keep the construction available for other questions. A later agent investigating why batch edits are slow may need precisely the distinction between searching on demand and maintaining a table.

## What entitles the third agent to rely on the operation?

The batch argument establishes what follows **if** the single-link operation meets its specification. It says nothing about whether the code installed on the third morning does so. Skipping the implementation leaves the agent needing [another basis for that judgment](./an-inspector-reading-less-than-an-artifact-needs-non-reading-warrant.md).

Suppose a trusted proof checker verified on the second morning that the operation meets its specification, including the correctness of the reachability query it calls. A trusted build service records which code and dependencies the proof covers. The third agent can check that the installed build matches that record and that the proof's assumptions hold in the batch editor. It need not replay the proof.

Now suppose someone replaced the query with a cached version after verification. The specification still suffices for the batch argument, but the old check no longer covers the running code. The agent may have to establish that every edit updates the cache before the next query. If each such check requires reopening the layer below, [checking the retained result](./checking-retained-results-trades-cost-against-reliance-risk.md) can consume the whole morning even though the batch argument stays short.

## Scope

Sustained progress therefore poses two questions. Can successors keep finding abstractions that let them understand enough to make the next advance? Can they also afford to establish that the guarantees they rely on still hold? The example separates those costs. It does not show that either stays bounded as dependencies accumulate, or that the system stays cheap to run and maintain.
