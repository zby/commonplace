# What can an agent learn by changing its wiki?

> **Working draft.** The title, argument and three conjectures are open for discussion. Comments and counterexamples are welcome in [GitHub Discussions](https://github.com/zby/commonplace/discussions).

An agent looking for every note on a topic could once stop searching when it found a page marked complete in Commonplace. Software checked the promise. In one case the check caught a note that our own search instructions missed. The note listed its tags across several lines, and the search pattern expected them on one.

We [corrected the instructions](../../theory/evidence/tag-readme-trace-observed-causal-connection.md#what-changed-afterward). Later we [abolished the promise](../../reference/adr/140-tag-heads-are-selective.md). The operator had seen agents check membership anyway. Authors were maintaining extra links for a shortcut they could hardly count on readers taking. Today the page recommends where to start. A program lists every note carrying the tag.

The check could detect a missing entry. What would it take for an agent to discover that we should stop maintaining the list?

## What changes when a wiki learns?

[Commonplace](../../index.md) is a wiki that people and agents maintain together. Its agents use large language models (LLMs) to read sources, write notes and review changes. The wiki also contains the instructions the agents follow. A team can use it as a reference without asking it to learn from its work.

We use Commonplace to develop Commonplace. Our [research program](../../reference/commonplace-declared-frame.md#research-focus) investigates **open-ended learning in [localized forms](../../theory/definitions/representational-form.md#applying-the-labels)**. In natural language an instruction tells a reader when to stop searching. In formal-symbolic form a validator applies a rule that rejects a claim of completeness if a member is missing. In each case we can point to the part that states the rule and change it.

We count a retained change as [learning](../../reference/vocabulary-collisions/learning.md) when it alters later behavior. Whether the change helped is a further question. Our [objective](../../reference/commonplace-declared-frame.md#what-commonplace-chooses-to-count) is more useful, better supported knowledge work for the human judgment spent. An impeccable check that costs everyone extra work can leave us worse off.

The distinction between the rule and its consequences matters for open-ended work. A check written to catch omissions may later prompt a question about how much editorial work a shortcut saves. We can choose to state the rule before we anticipate that question. Answering it requires evidence about how authors maintain pages and how readers search. [Finding the rule](../../theory/rules-can-support-questions-we-have-not-yet-thought-to-ask.md) gives us a place to begin.

## How much must the participants themselves learn?

Science and technology give us a familiar case of knowledge accumulating across generations in writing, mathematics, procedures and tools. The people who use that record also change. A researcher practices a technique, learns which discrepancies deserve investigation and comes to distrust a once persuasive test. When a successor gets better results, how much did the record convey? What did someone have to learn through practice?

We propose to pursue a version of that question in the wiki. **Can agents with fixed model weights take over the decisions about what to change and sustain improvement as they work on other problems?**

We can judge a particular change against [the work we expect it to serve](../../theory/defining-improvement-for-open-ended-work.md). The harder question includes finding new problems, inventing ways to investigate them and discovering that a standard of success has become misleading. We cannot yet specify the future work or what would count as sustained progress across it. The question directs the research. We have no test that settles it.

### The case for changing the weights

Richard Sutton and Khurram Javed argue that a learner must keep adapting to the small part of a complex world it encounters. They connect the ability to keep forming new concepts to the ability to update model weights. They allow a role for context. “So context can be in the state, too. It could be both, but you still need to be able to update the weights.” ([Interview with Sutton and Javed](../../sources/sutton-javed-why-ai-models-stop-learning.ingest.md#quotes), verbatim)

Consider two difficulties for our approach. First, [recognition](../../theory/recognition-not-linking-is-the-hard-problem-in-knowledge-systems.md). A change in the weights can influence the very first decision about what to look for. A lesson in a wiki may go unread because the agent misses the clue that would prompt a search. Would an agent investigating slow reviews think to look for a promise made to readers?

Second, a new idea may depend on several earlier ones. If the agent must load their definitions and examples together before it can apply the new idea, the cost of each use grows. The model can [miss relevant information even when it all fits](../../theory/soft-degradation-often-binds-before-the-hard-cap-when-evidence-fits.md).

These are arguments about where the work falls. A change in weights could help recognition without guaranteeing it. A wiki can supply a detector that runs before the agent chooses what to read. A program can compute membership and return just the missing entries. Can the system discover when to build such tools and when to retire them?

## Three conjectures about work we can observe

We propose three smaller conjectures. They concern keeping experience usable, finding a better response to a failure, and transferring responsibility for those changes. Each can fail while the others hold.

### 1. Retention

Suppose a team keeps adding reminders about search patterns that missed notes. An agent may eventually have to read dozens of exceptions to decide which search it can trust. An alternative is to keep one explanation of the distinction between recommended reading and exact membership, and let software compute the latter.

**We conjecture that reorganizing a growing wiki and [turning repeated judgments into executable rules](../../theory/definitions/codification.md) can keep recurring tasks reliable within a fixed reading budget for longer than appending reminders.** For the comparison to matter, the savings in use must also pay for reorganization, maintenance and correcting mistakes.

That claim needs a task family, a reliability requirement and a period of growth specified before judging the outcome. It loses support if reminders alone keep working just as long, if the reorganized store exhausts the budget as quickly, or if upkeep consumes the savings. A loaded rule that agents repeatedly misapply would challenge the idea that getting the right material into context is enough.

The larger ambition is to learn how to choose representations. Recording one missed note changes what the wiki knows. Writing a check changes how it handles that omission. Changing the procedure for deciding which future promises deserve checks could affect the next problem even if it has nothing to do with tags.

### 2. Criticism

“The search missed a note” leaves many repairs open. “The pattern assumes all tags fit on one line” directs attention to an assumption and suggests other cases to check. A wrong diagnosis could just as easily distract us from the fault.

**For recurring failures in written procedures, we conjecture that giving the next investigator a reason to suspect a particular assumption lowers the total cost of finding a reliable repair compared with generating variants and selecting them by score.**

Count the work of producing the diagnosis, pursuing false leads, proposing changes, checking them and undoing damage. Compare repairs of similar quality on later work, starting from comparable observations and tools. If the diagnosis saves trials but costs as much as the trials it saves, the advantage disappears. Equal rates of rollback alone would tell us little about the cost of finding the repair.

This comparison combines the value of giving a reason with the value of [identifying a particular premise](../../theory/definitions/addressable-theory.md). A reason directed at the whole procedure could help just as much. The [case for retaining an explanation](../../articles/what-does-a-learning-system-gain-by-retaining-a-theory.md) separates those questions.

### 3. Transfer

In the [original decision about completeness](../../theory/evidence/tag-readme-trace-as-self-improving-loop.md), a maintainer saw the problem. An agent drew on an earlier argument about incomplete indexes and helped formulate the change. The maintainer judged whether the design was worth adopting. Software checked the promise once it was adopted.

**We conjecture that the kinds of decisions agents and software can take over will expand to include judgments for which the operator has yet to establish a routine.** Recognizing that a sound check serves a purpose few readers still need would be one such judgment.

The [bootstrap proposal](../../articles/bootstrapping-autonomous-selection-based-learning.md#the-bootstrap) asks what happens when the operator withholds one kind of decision. Can the system still make an adequate choice and put it into effect? Count which decisions transfer. Over a stated period with repeated opportunities, a persistent stall or gains confined to already settled routines would count against the conjecture. A period with no occasion to reconsider a check tells us little.

An agent might already have been able to make a decision nobody had delegated to it. To attribute the transfer to learning, identify the retained change that made the difference. To claim autonomy, also establish who noticed the problem, proposed alternatives, judged them and installed the change. A person supplying any of those decisions still contributes to the result.

## What we have to go on

Our [map of agent memory systems](../../agentic-systems/comparisons/memory/agent-memory-landscape.md) draws on 243 analyses. It shows ways to select, supply and revise retained information. A route by which a note can reach an agent tells us little about whether the agent uses it well. The [requirements for using memory](../../theory/agent-memory-needs-discoverable-composable-trusted-knowledge-under.md) help explain where that route can fail.

In Commonplace, ordinary work supplies problems for later investigation. The opening case records a check catching an omission and a later judgment about the cost of the shortcut. It gives us no comparative accounting of those costs. In [a separate revision of the research program](../../theory/evidence/commonplace-revision-used-theory-guided-computational-search.md), a model used retained notes to develop alternatives. The operator rejected several formulations, and later work used the revision. We cannot say how much search the reasons saved.

Under [our present boundary](../../reference/commonplace-declared-frame.md#the-boundary), that operator is part of the system and keeps learning too. All three conjectures remain untested. The strongest challenge is visible in the opening case. Even if we could teach an agent every check we use today, who would notice when passing those checks had ceased to tell us what we needed to know?
