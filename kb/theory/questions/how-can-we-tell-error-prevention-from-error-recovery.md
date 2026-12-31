---
description: "Score citations before and after review to locate a workflow gain. Give two reviewers the same mistakes to find out which one to reuse."
type: types/note.md
tags: [evaluation, llm-reliability]
---

# How can we tell error prevention from error recovery?

## Stakes

A team replaces both the agent that selects evidence and the agent that reviews it. More claims now reach readers with correct citations. Did the first agent make fewer mistakes, did the reviewer repair more of them, or did both improve?

That question is about the work the team has already done. If we want to pair the new reviewer with a less reliable first agent, we also need to know how it handles mistakes it may rarely have seen.

## Where did the gain occur?

Run the old and new workflows on the same claims and sources. In each, check the citation twice: when the first agent hands it over and when the reviewer finishes. Use the same standard both times: [does the passage support the claim?](../exact-implementation-does-not-validate-a-requirement.md)

**Start with the errors at handoff. Subtract the ones the reviewer fixed and add any it introduced.** Compare those counts across workflows. If the new first agent supplies perfect citations, the final result can improve without the new reviewer ever making a repair.

## Which reviewer would we reuse?

Even when both reviewers make repairs, their success rates can mislead. Suppose the new first agent prevents the easiest mistakes. Its reviewer now faces a harder set and might fix a smaller share even if it is more capable.

Give both reviewers the same mix of correct and incorrect citations drawn from the work we want them to do.

To isolate one kind of error, [vary just the link](../../sources/sergey-levine-general-purpose-robotics-2027.ingest.md#recommended-next-action). Give each reviewer the same claim twice in separate runs. One link opens the supporting passage. The other opens an unrelated passage in the same source. Across claims and repeated runs, compare how often each reviewer fixes a bad citation and how often it spoils a good one.

## Unsettled

- Which clues give away a planted mistake that would be hard to spot in ordinary work?
- Does the reviewer search again only [when it detects a mismatch](../a-goal-holding-interpreter-fails-soft-workarounds-tax-a-bounded-budget.md), or does it discard every supplied link and start over? Both can produce the right citation. What does each strategy cost when the first agent was right?
