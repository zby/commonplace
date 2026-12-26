---
description: "An editor can preserve acyclicity after the date check that established it stops working. What should a KB retain about the rule and the edition it covered?"
type: types/note.md
traits: [title-as-claim]
tags: [learning-theory, continual-learning]
---

# A shared concept lets investigators combine independently discovered results

One investigator discovers a sufficient condition for a case to fall under a concept. Another discovers what follows once a case qualifies. If they use the same definition, **neither needs to anticipate the other’s problem**. One proof of the consequence works across all ways of establishing membership, provided it uses no special feature of any one method. Any further premises still need checking.

This is one way to [build expertise around a settled definition](./learning-to-use-a-concept-can-continue-after-its-definition-is-settled.md). A new sufficient condition can bring several old deductions to bear on new cases. A new consequence gives us another reason to use each existing sufficient condition. It can also let us answer a new question about a case checked long ago.

## From reading lists to an editor

A team wants to know whether a reader who keeps following prerequisite links between notes must eventually stop. Its collection is finite. Call a collection *acyclic* if no nonempty sequence of prerequisite links leads back to its starting note.

A reviewer checks the spring edition and records that it is acyclic. That settles the team's question. A reader who kept going would eventually revisit a note, completing a cycle.

Later, an editor proposes adding one prerequisite link from A to B to the spring edition. **Will the edited collection be acyclic?** The team derives a rule for adding one link. Any new cycle must use the proposed link. The rest of that cycle must be a path from B back to A. Conversely, any such path completes a cycle with the new link. A note counts as reaching itself, so the rule catches self-links too.

If B cannot reach A, the editor has ruled out new cycles. What rules out an old cycle elsewhere in the collection? The spring review. Provided the editor is working from the reviewed edition and counts the same links as prerequisites, the two checks together settle the question.

Another investigator works on a different finite collection. Every note there has a date, and every prerequisite link points to a strictly earlier date. The investigator notices that this suffices for acyclicity: dates cannot keep decreasing and return to the starting date. Since the collection is also finite, readers must eventually stop.

An editor of this collection can safely add any link to an earlier note. That shortcut relies on *all* existing links pointing back in time. Acyclicity alone would not justify it: an earlier note might already point to the later one.

Now suppose the proposed link points to a note of the same or a later date. The shortcut gives no answer, but the single-link rule still applies. If there is no return path, the editor can record that the new edition is acyclic. **The property survives an edit that defeats the check that first established it.** The next editor can start from this new judgment.

## What the next investigator can reuse

**General rules.** A KB guide that says only “follow links to earlier notes and you will eventually stop” answers the reading question. It leaves the editor to discover that the date check establishes acyclicity. Stating that intermediate result separately lets the editor use the same rule for a collection checked by dates and one checked by inspecting paths. A third way to establish acyclicity would need no new proof of either the reading or the editing rule.

**A judgment about one case.** Even before anyone proposes an edit, the spring reviewer can weigh the cost of recording the judgment against the work of repeating the review if the edition comes up again. Retention is especially attractive when a small check can carry the judgment forward across likely edits. The record needs to identify the edition and the links covered. How the reviewer established acyclicity gives the next editor [grounds for relying on the judgment](./abstraction-can-remove-prerequisites-for-the-next-advance.md#what-entitles-the-third-agent-to-rely-on-the-operation). The proof of the single-link rule does not need that history.

## Scope

A shared name does not guarantee a shared definition. If the reviewer ignores self-links but the editor counts them as cycles, the review does not supply the premise the editor needs.

A new sufficient condition may offer a cheaper check even if it covers only familiar cases. Conversely, a new deduction need not save work. An agent must find both the rule and the judgment it needs. The editor could check the entire edited collection for cycles directly. Searching for a return path might itself require visiting every note.

The example shows how results can [accumulate without demonstrating compounding](./improvements-can-accumulate-without-compounding.md). The editor uses the spring review. Whether it makes a later improvement cheaper or more fruitful than it would otherwise have been is a further question. The [standing question about expertise with written concepts](./questions/can-a-fixed-model-create-and-use-concepts-stated-outside-its-weights.md) asks how far agents can take this process.
