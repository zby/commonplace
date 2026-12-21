# What would count as a better improver?

## What would our method miss?

Suppose someone objects: “Agents can follow a method of investigation. But who will invent the next one? And who will notice when the method itself has become the obstacle?”

Can we keep improving how we acquire useful knowledge indefinitely? To answer that we would have to settle some of the hardest questions about the limits of science and technology. We can ask a smaller question about our method now.

**What can investigators using another approach accomplish that agents working through a shared wiki, with the model held fixed, cannot?**

Start with something the other approach does well. Perhaps an experienced editor notices that an apparently successful review made a note harder to use. Can agents discover the same kind of problem, explain it and change the practice that produced it? Let them find their own way. If the editor has to point out the difficulty, we still have a gap to explain.

The most we could say after a series of successful comparisons is that we haven’t found a missing capability in the work we compared. Say which approaches we tried, what each accomplished and where each needed human judgment. Then ask a separate question: does our way of doing the work offer enough of an advantage to adopt it?

## Three hypotheses about what successors can do

Try framing the [draft’s three conjectures](../../../articles/what-should-one-generation-of-ai-agents-leave-for-the-next.md#three-hypotheses-about-learning-from-ordinary-work) as hypotheses about where our method might offer an advantage. All three are untested.

1. **Economical inheritance.** Can agents leave a rule and two borderline examples that let successors decide which notes deserve a tag as well as they could by reconstructing a hundred decisions, at lower total cost? A person might still have supplied the decisive distinction.
2. **Productive criticism.** Can an inherited explanation help successors discover a fault their predecessors didn’t anticipate? Suppose an earlier diagnosis explains why a completeness mark misled us: we checked that information was present, not whether anyone could use it. A successor might ask *when* reviewers see the objections a retrieval tool finds, and discover they arrive after the assessment is written. Would the cases alone or a reminder to question assumptions have worked as well?
3. **Improving inquiry.** Can agents devise a way of investigating their own methods that helps successors discover and correct further faults in those methods? Even if an inherited diagnosis suggests a new question, someone still has to work out how to bring evidence of future problems to investigators’ attention.

## Who thought to look at reversals?

While [revising two notes about concept formation](../automated-vs-role-first-revision-episode.md), reviewers suggested qualifications and the operator approved patches. The notes became harder to read. The operator asked what job each note should do. Whole arguments could go, along with their qualifications. **The operator supplied the occasion to reconsider.** Everything that follows is hypothetical.

An agent notices authors undoing edits that reviewers approved. It builds a tool that flags reversals. Successors see reviewers qualifying claims that authors eventually delete. They change the instructions: ask whether the argument needs a claim before adding qualifications.

Now the tool flags authors *restoring* claims. Reviewers have been removing premises that other arguments depend on. A successor adds a dependency check.

Neon’s review of the draft at `9a3871389` raises an objection: perhaps the tool only helped us debug our last revision. But a debugger can earn its keep catching our own mistakes. And an agent that notices an unexpected consequence of its own change may have done more investigative work than one handed a long-standing fault to diagnose.

Try the example another way. Suppose an existing rule rewards brevity. Authors repeatedly restore qualifications that reviewers cut. The tool has exposed a fault it didn’t help create. That answers Neon’s objection about the origin of the fault. It still matters who thought to investigate reversals.

## Who notices what the tool misses?

A successor using a reviewed note to answer a reader’s question struggles through three paragraphs explaining an exception. The history shows that a reviewer removed a short qualification. Instead of restoring it, the author kept the new wording and added the three paragraphs to make it true.

**As far as the reversal tool is concerned, the edit was a success.** How often do authors work around a bad edit rather than undo it?

Suppose the agent asks that question, compares later additions with the edits they accommodate and leaves a way to investigate such cases. A successor discovers that reviewers routinely simplify definitions by moving the burden of explaining exceptions into every note that uses them. Would checking the cost across the affected notes change which simplifications reviewers accept?

Ordinary work matters twice here. It produces edits we can investigate. It also puts an investigator in the position of a reader who encounters a cost the investigation misses. [Recursive application](./recursive-application.md) explains how agents could criticize their own methods. The reader’s difficulty suggests what might prompt them to do it.

But did the reversal tool help anyone make that discovery? Perhaps seeing a costly edit absent from the report prompted the question. Perhaps the reader would have asked it anyway. The second discovery could demonstrate initiative without showing that the first invention made it easier.

## Which comparison answers which question?

- **Did the tool help with the second repair?** Hold the first revision fixed. Would successors without the tool find and correct the dependency problem as cheaply? Would a reminder to inspect reversals recover the benefit?
- **Was the whole sequence worthwhile?** Compare with keeping the original procedure. Include damage from mistaken deletions, tool upkeep and the cost of the repairs. A cheaper repair can coexist with a net loss.
- **Did agents get better at deciding what to investigate?** If we hand both groups the disputed deletions, [the replay starts too late](../../../theory/compounding-is-tested-in-later-improvement-not-by-the-accepting-metric.md#paired-replay-cannot-test-changes-to-noticing). Who noticed the pattern in ordinary work? Who proposed looking at reversals in the first place? What problems went unnoticed because authors worked around an edit instead of undoing it?

Give experienced editors and agents comparable writing and reading assignments without naming the suspected fault. What does each notice that the other misses? Then compare agents doing ordinary work with and without the tool at equal cost to isolate what the instrument added. Have the operator [independently record missed problems](../../../theory/removing-the-operator-can-hide-missed-problems.md) without tipping off the agents. If we suggest looking for workarounds, we can test the investigation but have [supplied its question](./what-the-test-supplies.md). If we publish this example, future agents who read it inherit that suggestion too.

## Why reflection alone does not guarantee compounding

It is tempting to think [reflection](../../../theory/definitions/reflective-system.md) settles this: if the subject of learning is learning itself, and changes to the method causally govern later learning, then working learning should compound by construction.

Reflection supplies the causal path, not the outcome. Three gaps remain even when a system is reflective about its own methods:

- **Shallow fixes vs. a better improver.** A loop can repeatedly fix real, observable bugs without improving how it discovers deeper ones. In [Niklaus’s Meta-Harness run](../../../sources/niklaus-evolve-the-harness.ingest.md), automated search cleared shallow I/O and tool-call plumbing bugs for large benchmark gains, then plateaued while leaving the selection rule and deeper reasoning limits untouched. Catching a regression from our own last edit is the same kind of local repair: useful, but not yet evidence that the improver itself got stronger.
- **Aspect-relative blind spots.** Reflection only reaches what the self-representation and signals expose. A reversal-flagging tool cannot notice faults that authors quietly work around, and a loop cannot improve an evaluation or selection rule that sits outside its update space.
- **Net cost and diminishing returns.** Even genuine improvements to the learning method can accumulate locally without compounding if upkeep, false alarms, or newly introduced regressions consume the savings.

A [reusable instrument can make later improvement cheaper](../../../theory/improvements-can-accumulate-without-compounding.md#feedback-into-later-improvement-is-the-distinction) even if the whole venture loses money. Keep the comparisons separate rather than calling one result weak compounding and another strong.

For the article, end on a difference the comparison might reveal. Suppose agents and editors both discover the workarounds. The editors abandon the brevity rule because of the cost to readers. The agents keep it until the operator asks them to count that cost. We now have a more precise candidate for what our method lacks: how did the editors recognize whose costs mattered?
