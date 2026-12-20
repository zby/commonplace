# Where does the evidence that a procedure needs reconsideration come from when its existing checks keep passing?

A topic page links to every note carrying a tag. The check passes every time. We wanted to save readers a search. [The operator noticed agents searching anyway](../../../reference/adr/140-tag-heads-are-selective.md).

**What should we have expected to see if the shortcut worked?** A missing search, perhaps. But a reader who never needed the whole list would have skipped that search even without the shortcut. How do we tell the difference?

## Three absences in the same example

- **No missing links.** If the checker compares the page with an independent, complete list of members, a pass rules out an omission from that list. If both lists come from the same faulty search, they can agree and both miss the same note.
- **No recorded searches.** A complete record of tool calls could rule out a particular lookup. A log of failed lookups could not. Even the complete log would leave open whether the reader needed the list.
- **No complaints.** Readers might quietly redo the work. What would have brought their extra effort to our attention?

The [guard note’s zero-count argument](../../../theory/a-guard-against-a-conjectured-requirement-removes-the-experiment-that.md#when-zero-is-informative) asks whether the first event would have reached the counter and whether observing it could have prevented it. The [failed first comparison](../../decomposition-and-search/what-does-a-diagnosis-change-about-search.md#what-the-stronger-comparison-leaves-open) poses the same question about search: could an earlier near match hide an exact one? [Removing the operator](../../../theory/removing-the-operator-can-hide-missed-problems.md) can remove the person who would have left a trace in the first place.

## What might an agent infer without a new report?

Imagine two wikis with identical passing checks. In one, readers rely on the page. In the other, every reader repeats the search. Reading the rule alone is enough to see that **the check cannot distinguish the two wikis**. It isn’t enough to say which wiki we have. That first discovery could justify an investigation even before anyone sees a redundant search.

Look for evidence the procedure already produces but its verdict discards. Does the same trace show a reader opening the complete page and then listing the members? Did the reader need the list in another format, distrust the page, or have instructions to verify it independently? What would distinguish these accounts? What would show that retiring the shortcut saves more than it costs?

Try the converse. If a redundant lookup costs nothing and the page serves a separate purpose, what reason remains to change the procedure?

**Possible contribution beyond [a passing check can miss the user’s need](../../../theory/exact-implementation-does-not-validate-a-requirement.md):** distinguish grounds to question a guarantee, evidence of an actual shortcoming and grounds to choose a remedy. Can an agent derive the first from the stated purpose and the check, then seek observations that would settle the other two? [Who starts that inquiry](./when-to-reconsider.md) is a separate question.
