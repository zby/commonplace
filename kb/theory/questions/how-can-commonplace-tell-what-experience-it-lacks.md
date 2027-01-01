---
type: types/note.md
description: "How the work we do can narrow the explanations we consider, and how to choose studies for the experience missing from our own projects."
traits: [has-external-sources, has-comparison]
tags: [discovery, learning-theory, improvement-loop, self-improving-systems, goal-prioritization]
---

# How can Commonplace tell what experience it lacks?

Suppose agents keep repeating mistakes we've written about in Commonplace, our knowledge base. We suspect they can't find the right note before changing code. We try better titles, better indexes and better search. Each time, we check whether the agent found the note. We could get very good at this and never notice that the same mistake keeps shipping.

Our guess is that the work we undertake and the outcomes we notice shape which problems and explanations occur to us. The influence runs both ways. Our explanation gives us a reason to study searches. If we stop watching at the first successful lookup, we lose a chance to see something that would make us question that explanation.

Once we have two explanations, we can [look for a test on which they disagree](./how-can-we-design-experiments-to-accumulate-explanatory-knowledge.md). **What experience might suggest the second explanation in the first place?**

## Where does our experience end?

One clue is to ask **where we stop observing and who still has to live with the result**. If our record ends when the agent opens a note, we might still recover the patch, the tests and the next maintainer's account of what broke.

A different gap appears when we compare the work we do with the work we hope our advice will help others do. [Operating Commonplace](../../reference/case-studies/commonplace-as-an-instrument.md) gives us sustained experience of revising our own tools and instructions together. What if one team writes the instructions and another has to maintain the software through several releases without ever speaking to the authors? Following our own edits longer won't give us that experience while we keep doing both jobs.

We could work alongside such a team. We could also choose some empirical studies for the **conditions they cover that our work leaves out**, even when they answer none of our current questions. For example, we'd look for a study that follows a handover through later changes and shows what maintainers had to reconstruct from the records they inherited. Suppose they found every instruction but couldn't tell which ones a later release had superseded. Instead of asking how to make instructions easier to find, we might ask how a maintainer can tell when to stop following one.

## What can a paper change about a successful search?

In [*Agents Explore but Agents Ignore*](../../sources/agents-explore-but-agents-ignore-llms-lack-environmental.ingest.md), researchers put complete solutions in the agent's environment. On the AppWorld benchmark, the researchers report a large gap between how often an agent brought the solution into context by running a command and how often any command referred to it. An agent could act on what it saw without naming the solution in a later command, or name it without using it.

The distinction suggests a question about our successful searches: **What visible action follows a lookup?** [Whether the note changed the action](../knowledge-storage-does-not-imply-contextual-activation.md) is a further question.

Imagine an agent changing the format of saved review reports. It opens a note warning that older reports lack an author field and must remain readable. The agent writes a report with the new software, reads it back and declares success. The next day a maintainer opens last year's review. The reader stops at the missing field.

The warning alone might suggest asking whether the agent tested an old report. Following the change through to the maintainer gives us a failure to explain. Did the tests use only reports from the new software? Or did they start with old reports but fill in the missing field before the reader ever saw them? In the second case, even a list of tests labelled “old reports” could hide the problem.

## Scope

A thought experiment gives us a possible failure. To judge how likely it is here, we need experience of comparable changes. Among changes where the software still had to read old reports and the warning reached the agent before it chose tests, how often did the new reader fail on an old report? We might have to run those versions on saved inputs to find out. [Investigated incidents alone](../removing-the-operator-can-hide-missed-problems.md) leave out uneventful changes and unreported failures. The AppWorld results can't supply that estimate: referring to an injected solution and preserving access to old reports are different outcomes on different tasks.

## Which gap deserves our attention?

[Commonplace's epistemic stance](../../reference/epistemic-stance.md#judgment-under-uncertainty) gives us a reason to investigate an uncertainty when an answer could change a decision. If we're deciding whether to require compatibility tests, we can say how finding frequent failures would affect that choice.

Comparing our work with a handover gives us a reason to read about handovers before we know which decision the study might change. But we could spot that gap because we already knew to ask who maintains the software. **How do we choose among unfamiliar kinds of work when the very thing we hope to discover is which differences matter?** How much of the time we could spend measuring a known risk should we reserve for [finding problems we haven't yet thought to investigate](../open-ended-improvement-allocates-search-before-evaluation.md)?
