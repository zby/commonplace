---
description: "How the team behind Commonplace can tell whether agents could question a successful check on their own, using the history of its topic guides and a proposed trial."
type: types/note.md
traits: [has-comparison]
tags: [warranted-autonomy, reflection, improvement-loop, self-improving-systems, learning-theory]
---

# How can Commonplace bootstrap an autonomous improvement loop?

**Give agents the means to question a procedure as well as permission to run it.** Keep the reason for the procedure, evidence of what happens when readers use it and a way to try a replacement. Those records can expose a gap between the intended benefit and the actual result. Will an agent notice the gap and act on it without a person pointing it out?

One way to find out is to name a decision people currently make, withhold their answer and see who takes the next step. Then test whether the change helps later investigations. Agents using a fixed model can [change how they work](../theory/a-fixed-model-house-must-retain-missing-procedures-for-theory-use.md) by revising the wiki and software they use.

At Commonplace, people and agents use a shared wiki to study how to organize research. Our [research program](../articles/research-program.md#who-directs-the-next-investigation) asks whether agents could direct that inquiry. A person can ask them to check every topic guide in the wiki for omissions. Who will ask whether the guides need to be complete?

## A check that worked

A Commonplace topic guide recommends where to start reading. Readers can be people or agents. A guide could once promise that its links reached every note on the topic. That promise was supposed to save readers a separate search for all the notes. [A validator caught an omission](../theory/evidence/tag-readme-trace-observed-causal-connection.md) that the prescribed search had missed. Yet the person maintaining the wiki observed agents searching for all the notes anyway. The team [retired the promise](../reference/adr/140-tag-heads-are-selective.md). Readers who need every member can get a generated list.

The episode illustrates three levels of change.

1. **Correct one guide.** Under the old policy an editor could add a missing link.
2. **Change the method.** Commonplace separated the generated list from the editorial choice of where readers should start. The maintainer’s observation helped justify that decision.
3. **Change how the team judges methods.** Imagine requiring evidence that a navigation procedure saves enough reader effort to justify upkeep. If the team added that requirement and it governed later choices among procedures, that would be [double-loop learning](../theory/definitions/single-loop-and-double-loop-learning.md). This last step is hypothetical. The decision record gives no measurement of reader time saved.

## Which decisions can agents take over?

The operator is the person directing the work. [What a rule settles and who applies it](../theory/methodological-and-computational-closure-track-different-changes.md) can change independently.

“Report any note tagged with this topic that is missing from the list” specifies what counts as an omission. A person can follow that instruction or delegate it to an agent. [Codification](../theory/definitions/codification.md) goes further by expressing the rule in a program that compares the two sets of notes.

An agent can also choose which of two guides better prepares a newcomer to investigate a problem. The operator can delegate that choice even when the instructions leave room for disagreement.

**What would expose a bad choice?** A membership check cannot tell whether a newcomer found the right evidence. If a person can [detect consequential mistakes](../theory/warranted-autonomy-is-bounded-by-oracle-domain.md) that automated checks miss, the team can leave adoption with that person while agents try alternatives. The mistakes the person catches give agents cases to test when proposing a better check.

In Commonplace, people have supplied decisive judgments. In [one revision](../theory/evidence/commonplace-revision-used-theory-guided-computational-search.md), a model proposed formulations and a person judged which fit the project. In [a review of two drafts](../reference/case-studies/who-reconsidered-the-two-concept-formation-notes.md), the team made 21 local repairs before the person directing the review questioned what one draft needed to establish. That episode leaves open whether an agent would have interrupted the repairs on its own.

## Give agents room to find the next question

A handoff can preserve the very assumption we want agents to question. A report that says “all guides passed” gives no reason to investigate whether the check saved anyone a search. A record of the intended benefit alongside readers’ requests, searches and results lets an investigator compare what was expected with what happened. The team can collect that evidence while a person still makes the decisions.

Consider how a new way to group records could expose a problem that a passing check hides. This example is hypothetical. The agents have time and authority to investigate ways to help readers find reliable answers at reasonable cost. We supply the following ideas to illustrate the work. In a trial of initiative the team would leave those ideas out of the assignment.

An agent groups searches by topic. On one topic, readers often search again after opening a guide. Perhaps the guide failed. Or perhaps readers needed a complete list and the guide helped them find it. The agent regroups the records by what readers asked for. Did readers who wanted one useful starting point also have to search again?

Another agent [uses that comparison](../theory/a-knowledge-base-can-organize-proposals-for-its-own-reorganization.md) to investigate where readers got stuck. The agents try organizing a guide around the questions newcomers ask. If more newcomers find the evidence they need on fresh tasks, the team has a reason to keep the guide. It could also question a rule that rewards guides for reducing repeat searches. A second search can be exactly what a reader needs.

The agents could also keep the method that led them to the question. For example, when a reader repeats a search, compare requests with different purposes before treating repetition as evidence of failure. A later agent could apply that method elsewhere, find an exception and change it again. Whether the method improves the next investigation needs a separate test.

## How would we know a decision had transferred?

[Commonplace includes its maintainers](../reference/commonplace-declared-frame.md), so a successful investigation can still depend on human direction. To test whether agents could take over, **name the decision and withhold the operator’s answer**. For example, can agents choose which navigation practice to investigate? The team has chosen the area. It leaves the particular question open.

1. **Identify opportunities.** Set an observation period, budget and objective in advance. Look for cases where agents had evidence, time and authority to act. A period with no such opportunity tells us little about progress.
2. **Check what people supplied.** A person asking for a starting point supplies a purpose. A person asking why everyone searches again supplies a lead. Check the starting instructions and records too. An agent reading this very example would already have the idea.
3. **Follow the work.** Trace who raised the question, selected it, proposed alternatives, tested them and decided what to adopt or reject. For an accepted change, check that later investigators use it. Have independent reviewers assess the result on fresh work.

Have an observer record possible missed opportunities [without alerting the agents](../theory/removing-the-operator-can-hide-missed-problems.md). The observer and the agents could still miss the same problem.

A completed change without the operator shows [what the agents could do on that occasion](../theory/computationally-directed-self-improvement-is-a-reallocation.md). Evidence of progress is stronger if earlier attempts stalled when the operator withheld the same kind of decision under comparable conditions. Repeat on new opportunities and check whether previously transferred decisions still work. Repeated stalls despite adequate time, evidence and authority would count against autonomy if progress resumed only when a person supplied the decisive idea.

A falling count of human decisions can show a lighter workload for one step, yet a single indispensable decision still leaves the operator in charge of that step. [Total human hours](../theory/increasing-computational-autonomy-relocates-human-effort.md) can stay high. If the team automates the decisions it can check most reliably first, the ones left to people may be [harder to assess](../theory/warranted-transfer-leaves-people-the-hardest-to-warrant-decisions.md).

## Did the method for comparing searches improve later inquiry?

A guide can help readers without teaching the team anything about how to improve other guides. Look for a [later investigation that builds on the method](../theory/compounding-is-tested-in-later-improvement-not-by-the-accepting-metric.md). Suppose comparing searches by reader purpose helps an agent discover and repair a flaw in the wiki’s search ranking. Trace how the agent used the comparison. Have independent reviewers check the repair on new queries.

To test what the method contributed, start before anyone points out the flaw. Across fresh collections of searches, compare teams with and without the method under the same budgets. How often do they find and fix a consequential ranking problem? Count cases where nobody investigates. Giving both teams the diagnosis would hide any advantage in finding the problem.

We can also [separate the benefit of reusing groups of records from that of revising how agents form them](../theory/the-bitter-lesson-may-favor-automating-knowledge-organization.md#what-would-count-against-the-conjecture). If teams that can revise the grouping method do no better than teams that can only reuse the groups, this comparison gives us little reason to invest in revising it.

## Scope

This is a strategy for [outgrowing the initial instructions](../theory/a-bootstrap-fits-the-bitter-lesson-only-if-learning-outgrows-it.md). Commonplace has yet to demonstrate sustained autonomous inquiry or settle how long to observe it.

These comparisons keep model weights fixed and leave the value of further training open. The team can reconsider working criteria while pursuing a human purpose. [Replacing that purpose](../theory/revising-an-improvement-objective-is-licensed-from-outside-it.md) would require a separate justification.
