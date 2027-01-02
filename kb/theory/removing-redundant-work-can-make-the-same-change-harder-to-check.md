---
description: "One guarantee about a shared input can justify many speedups. When the guarantee lapses, why might a KB agent have to check every desk program to save just one scan per query?"
type: types/note.md
traits: [title-as-claim, has-comparison]
tags: [learning-theory, continual-learning, self-improving-systems, improvement-loop, evaluation, architecture]
---

# Removing redundant work can make the same change harder to check

A learner can use one guarantee about a source to eliminate work in many places. If a search never returns duplicates, the learner can prove it safe to stop removing them without finding out which programs would mind a repeat.

Replace the search with one that does return duplicates. **The check can shift from what one source sends to how each program responds.** The same replacement can work with all the original scans for duplicates, with some or with none. But the more scans the learner has removed, the more programs it may have to check to justify leaving those scans out.

## One fewer scan per query

Imagine a KB agent that builds a reading page for each query. Its search returns an ordered list of article IDs, each appearing once. Several editorial desks get the same list. Each has an independently written program for filling two slots on the page. Its choices depend only on the list and fixed facts about the articles. History looks for articles with archive photographs. Travel looks for articles with maps.

Before calling each desk's program, the agent makes a separate scan of the whole list, keeping only the first occurrence of each ID, in order. To serve more queries, it tries dropping one scan at a time. Suppose each deletion speeds up the page. The agent [keeps a speedup for future queries](./generate-and-test-learning-requires-search-evaluation-and-retention.md) only if it can prove that every recommendation stays the same.

The agent can keep every speedup on the strength of the same proof. Since the search reports each article once, the scan returns exactly the list it received. **Whatever the desk does next, it gets the same input.**

## Two hits or two articles?

Readers now want links to every matching passage. The proposed search visits the same matches in the same order as the old one. Instead of reporting an article only on its first match, it reports every matching passage. The agent keeps all the passage links for the page and makes a separate list of article IDs for the desks, one ID per match.

Where the old list was `A, B`, the new one might be `A, A, B`. Assume that for each desk there's a query like this with both articles eligible for its slots.

Consider the same change to the search with all the scans in place, then separately after each deletion. In each case the agent has all the old proofs and knows which scans remain. Can it establish that every desk will recommend the same articles in the same order for every query?

With all the scans in place, the agent needn't open a single desk program. Keeping first occurrences restores the old list exactly.

Now suppose the agent has dropped History's scan. Both A and B have archive photographs. A desk that takes the first two eligible hits and then suppresses duplicate links would show only A. A desk that keeps looking until it fills both slots with different articles would show A and B. The two rules agree on every list the old search could send. So [the old proofs leave the choice open](./abstraction-can-remove-prerequisites-for-the-next-advance.md).

On inspection, History skips articles already in its own slots and keeps looking until both slots are full or the list runs out. Travel finds the first article with a map and then looks for the first *different* article with a map. Each desk, in its own way, takes the first two distinct qualifying articles or as many as it can find. Repeating an ID changes neither eligibility nor the order in which different articles first qualify. So the replacement succeeds even after the last deletion.

Suppose each desk's program is the only evidence for its stopping rule. With the scans for History and Travel gone, could the agent check History and skip Travel? If Travel alone stopped after two eligible hits, it could lose B from its part of the page. Every old proof and everything the agent found in the other programs would still hold.

Each deletion adds one more desk program the agent must consult to verify this replacement, even if it checks the programs in parallel. “All desks ignore repeats” stays short. [Establishing it](./an-inspector-reading-less-than-an-artifact-needs-non-reading-warrant.md) takes evidence from every desk.

## Why check every desk to save one scan?

After removing all the scans, the agent could restore Travel's local scan and leave Travel's stopping rule unsettled. Move that scan to just before the agent distributes the ID list, and it restores the old input for *every* desk. All the passage links stay on the page, and the agent can guarantee the old recommendations without inspecting any desk program.

That leaves one scan per query instead of one per desk. With even one desk unchecked, the agent cannot rule out losing B there if it drops the shared scan. **The entire investigation can be the price of skipping that last scan.** The agent need only check each unchanged program once for this replacement. The scan costs work on every query.

## Scope

Two facts were true all along: the old search never sent repeats, and the desks would have ignored them. The agent proved only the first. Had it justified each deletion by proving the second for that desk, it could reuse those proofs now.

If the desks supplied only eligibility tests to a single routine that filled the slots, checking that routine once could settle the question for every desk. The extra work comes from independent choices that the earlier proofs left open and the replacement can expose.

---

Relevant Notes:

- [How can a learner afford to check which skills still work?](./questions/how-can-a-learner-afford-to-check-which-skills-still-work.md) — extends: asks how the cost of checking old skills changes as a learner puts them to new uses.
- [Recurring interference can favour changing how parts combine](./recurring-interference-can-favour-changing-how-parts-combine.md) — contrasts: a repair that prevents repeated failures can spare a later check. Here each speedup leaves a question for the next change.
