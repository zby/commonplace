---
description: "Commonplace's research program, framed through scientists who forget each day's work: removing vs. dividing prerequisites, Niklaus's two loops, three untested bets against raw history and code, weight-update objections, and model upgrades."
type: articles/types/article.md
status: draft
byline: Zbigniew Lukasiak
source_notes:
  - kb/reference/commonplace-declared-frame.md
  - kb/theory/abstraction-can-remove-prerequisites-for-the-next-advance.md
  - kb/theory/dividing-prerequisites-across-specialists-is-not-reducing-them.md
  - kb/theory/shorter-learning-loops-can-accelerate-discovery.md
  - kb/theory/evidence/niklauss-harness-loop-relied-on-an-outer-human-reflective-loop.md
  - kb/theory/maintenance-capacity-must-match-harmful-artifact-inflow.md
  - kb/theory/revising-retained-theory-should-take-fewer-samples-than-reconstruction.md
  - kb/theory/revision-guided-by-rationale-needs-faithfulness-not-just-legibility.md
  - kb/theory/improvements-can-accumulate-without-compounding.md
  - kb/theory/compounding-is-tested-in-later-improvement-not-by-the-accepting-metric.md
  - kb/theory/known-target-discovery-benchmarks-show-reachability-not-discovery.md
  - kb/theory/removing-the-operator-can-hide-missed-problems.md
  - kb/theory/naurs-compiler-case-tests-one-documentation-and-consumption-system.md
  - kb/theory/one-case-for-continued-weight-updates-rests-on-the-recurring-cost-of.md
  - kb/theory/definitions/codification.md
  - kb/theory/model-upgrades-obsolete-notes-by-function-rather-than-uniformly.md
  - kb/theory/discriminating-examples-may-outlast-principles-across-upgrades.md
  - kb/theory/scaling-absorbs-scaffolding-at-fixed-difficulty-not-at-the-frontier.md
  - kb/theory/questions/will-stronger-models-dissolve-off-weights-improvements.md
  - kb/notes/what-does-a-learning-system-gain-by-retaining-a-theory.md
  - kb/notes/what-would-count-as-a-better-improver.md
  - kb/notes/how-could-we-tell-if-language-models-lack-a-necessary-capacity.md
  - kb/notes/how-can-commonplace-bootstrap-an-autonomous-improvement-loop.md
  - kb/notes/how-can-we-test-whether-an-agent-improves-its-own-methods.md
  - kb/reference/case-studies/who-reconsidered-the-two-concept-formation-notes.md
---

# Can fixed-weight AI agents sustain open-ended progress?

> **Working draft for discussion.** Everything may change. We welcome [comments and counterexamples](https://github.com/zby/commonplace/discussions).

Imagine a scientific community in which every scientist wakes up each morning with exactly the knowledge and abilities they had on the day they graduated.

Everything else survives. The laboratories, instruments, books, computer programs, experimental results and correspondence. The scientists can even leave instructions for their future selves.

How far could science progress under these conditions?

Until recently this would have been a rather impractical thought experiment. Today we can build something remarkably close to it. A language model with fixed weights starts every session with the same abilities; what it learned yesterday is gone unless something outside the model kept it. **Can fixed-weight agents keep making discoveries as the work they build on grows beyond what any one session can reconstruct?**

## What a successor can skip

If each morning’s scientist reads the whole record from the beginning, progress stalls. On day two, yesterday’s notes take an hour. After a month, the morning goes to reconstructing why the lab abandoned three lines of experiment and kept a fourth. After a year, catching up takes the whole day.

To keep advancing, a successor must build on earlier work without reconstructing it. An index can speed up a search without shrinking what the scientist must understand; removing a prerequisite for the next discovery is a different job. Here is how a [checked guarantee removes prerequisites](../theory/abstraction-can-remove-prerequisites-for-the-next-advance.md).

Suppose three fresh scientists, on three mornings, build an editor for a list of course prerequisites that must never contain a cycle. Start with a cycle-free list and assume no concurrent edits.

1. **Morning one:** A scientist writes a query that follows links to tell whether one course requires another, directly or indirectly.
2. **Morning two:** A successor proves that adding a link from A to B between distinct courses creates a cycle if and only if B already reaches A, and rules out self-links. They package an operation with an exact guarantee: **it adds a link if and only if the list stays cycle-free, and otherwise leaves it unchanged.**
3. **Morning three:** Another scientist wants to accept or reject a batch of additions. Checking each link against the original list fails on a two-link trap: if A and B have no prerequisites, linking A to B and B to A passes individually yet forms a cycle together. Instead, the scientist applies the operation one link at a time to a private copy and publishes the copy only if every addition succeeds.

Why does every safe batch pass? Every intermediate copy is a subset of the proposed final list; if the final list has no cycle, no subset can have one, so every addition succeeds. And if every addition succeeds, the guarantee ensures the final list is cycle-free.

The third scientist needed that exact guarantee—an editor that rejects everything also prevents cycles—yet needed neither the path proof nor how the query works. The second morning’s result became a starting point for the third.

Skipping earlier work leaves two costs: **understanding** the guarantee and its conditions, and having **grounds to trust** that the running code still meets it. If a trusted service verified morning two’s build, morning three’s scientist can check that the installed version matches. If someone has since replaced the query with an unverified cached table, checking that every edit updates the cache can reopen the earlier implementation and consume the whole day, even though the batch argument takes a minute.

Can the community keep producing such starting points—and keep them trustworthy—as the foundations grow? Overcoming amnesia becomes a primary research problem of its own.

## Replacing a lifetime with a day

This thought experiment replaces a human lifetime with a single day. Human scientists face the same constraint on a slower timescale: one lifetime to reach an expanding frontier and extend it. Inventions like algebraic notation, calculus and modular software made earlier achievements cheaper to use. Historically, however, human science has also coped by [dividing prerequisites across narrower specialists and larger teams](../theory/dividing-prerequisites-across-specialists-is-not-reducing-them.md) rather than reducing them. Splitting work across specialists or agent sessions keeps each actor’s starting load flat, but total prerequisites stay the same and coordination costs rise.

Human history also confounds better records with decades of personal experience. Fixed-weight models separate the two: holding human help steady as well lets us observe how far a shared record and tools carry progress on their own. That leads to the general question behind our work: **how can a community of bounded intellectual workers sustain open-ended intellectual progress?**

## Why keep the weights fixed?

Why study what our scientists can do without curing their amnesia? Practically, we run on hosted models whose weights we cannot change and lack compute to train comparable models. Even with training hardware, we would still care how quickly the community can act on what it just learned.

Suppose a lab gets inconsistent measurements, revises its calibration procedure and tries it that morning. The discrepancy persists, but now follows the order in which samples are tested, so the lab spends the afternoon reversing the order. Running more copies of the morning’s experiment in parallel would not have tested an idea spotted only after seeing its results.

An agent can try a revised instruction on the next task. If weight training takes days to prepare and verify, the agent can finish several rounds of conjecture and criticism in the meantime—[a shorter learning loop can accelerate discovery](../theory/shorter-learning-loops-can-accelerate-discovery.md). Fast training or slow checks on an instruction’s effects can reverse that edge, and the two routes combine: a lesson found as an editable instruction can later be trained into a model.

## Commonplace: a laboratory for the fixed-weight predicament

Learning outside the weights already works on at least one hard benchmark. In [Joel Niklaus’s experiment](../sources/niklaus-evolve-the-harness.ingest.md#quotes), an automated loop around a frozen open model (`DeepSeek-V4-Pro`) had another language model read past runs, form a hypothesis and add one mechanism at a time to the Python code around it. On held-out legal tasks, criterion pass rate rose from 63.4% to 80.1% and whole-task success from 0% to 5.0%.

During development, however, the loop once promoted a candidate worse on both scores and token use: after developers lowered the token-cost weight, the script compared the challenger’s new score against the incumbent’s stale stored score. [The repository’s git history](../theory/evidence/niklauss-harness-loop-relied-on-an-outer-human-reflective-loop.md) reveals two nested loops. The automated inner loop was forbidden from modifying its own search, validation or scoring rules; an outer loop run by a person with a coding assistant repeatedly repaired how past runs were summarized, validated and scored.

[Commonplace](../index.md) asks how much of that outer job—revising the rules that decide which changes to keep—agents can take on. Our [system boundary](../reference/commonplace-declared-frame.md#the-boundary) includes the repository, its tools and checks, the agents that consume them and the human operator; the hosted model and its weights sit outside. Inside that boundary, discoveries live as [natural-language claims and instructions for a reader to interpret, or code rules that a program applies mechanically](../theory/definitions/representational-form.md#applying-the-labels). Both let a successor point to a rule and revise it without retraining. A retained change counts as [learning](../reference/vocabulary-collisions/learning.md) when it alters later behavior; whether it is improvement depends on [our objective](../reference/commonplace-declared-frame.md#what-commonplace-chooses-to-count): more useful, better-warranted knowledge work for the human judgment spent.

We use Commonplace to develop Commonplace. Our first implementation is a wiki on building agentic systems, governed by its own instructions and software checks. Other teams can use it purely as a reference without modifying it, while other domains may need agents that [build and maintain software](../theory/new-domains-can-turn-theory-builders-into-software-houses.md) rather than a wiki.

One real episode shows what revising such a system involves. Authors could once [mark a topic page complete](../reference/adr/superseded/090-one-completeness-mark-reaches-members-in-one-hop.md) if its links reached every note carrying that tag, directly or via another topic page, so agents could skip a full lookup. A program verified the mark, yet nothing checked whether anyone skipped the search. In [the operator’s experience](../reference/adr/140-tag-heads-are-selective.md), agents searched anyway, so maintaining complete lists cost work without reliably saving a search. We retired the mark: exact listing stayed with a program, and authors now write selective reading guides. The check worked as written; the mistake was assuming that passing it reliably saved a search.

## Three untested hypotheses

Perhaps none of this extra structure is needed: a capable model given raw history and working code might do as well. We test three possible advantages of explicit explanations and checked shortcuts against that rival. Each hypothesis pairs an obstacle we expect with something that might help. None is a proven necessary step, and passing all three would still leave the larger question open.

### 1. Can knowledge accumulate faster than the cost of finding, using and maintaining it grows?

Start with a narrower test: can successors save work as the record grows? Judging whether a note deserves a topic tag could require reading a hundred past decisions, or reading a short rule with two borderline examples.

That saving is not free. Delivering those examples on every review taxes calls where neither applies ([our agent memory research](../agentic-systems/topics/memory.md)). Someone must [maintain the rule](../theory/maintenance-capacity-must-match-harmful-artifact-inflow.md), handle exceptions and field false alarms, while a silent faulty check [can do more harm than no check](../notes/what-would-count-as-a-better-improver.md) by reassuring people that nothing is wrong. The comparison is plain: measure total cost—finding, delivering, checking, upkeep and human judgment—for equally good decisions from inherited rules versus raw history, repeated as the record grows. Even a net saving tests cheaper lookup and judgment, not whether prerequisites for future discoveries stay bounded.

### 2. Does keeping an explanation help when the problem changes?

Return to the course-prerequisite editor. Suppose a batch can now remove links as well as add them, and only the final list must be cycle-free. Reversing a requirement can fail if the editor adds the new link before removing the old one.

The earlier proof shows which premise broke: an intermediate copy can now contain a link absent from the final list, so a cycle in the copy may disappear by the end of the batch. It also suggests the repair: for disjoint removals and additions, run every removal first (which cannot create cycles), and for the additions the old proof holds again.

Because we supplied the change and the editor is small enough to work out from the code, this illustrates the mechanism rather than proving a saving. Our hypothesis is that when one condition changes while an underlying relationship survives, [revising a retained explanation takes fewer new observations on average](../theory/revising-retained-theory-should-take-fewer-samples-than-reconstruction.md) than reconstructing the rule from raw records. To test it, give matched agents the same code and searchable records, with and without the explanation, and count new cases needed to recover earlier performance; measure total cost separately. A wrong explanation can spread errors widely, and a plausible post-hoc account does not show [what actually guided the fix](../theory/revision-guided-by-rationale-needs-faithfulness-not-just-legibility.md).

### 3. Can one investigation make later investigations more productive?

Return to the completeness mark. The check answered “can readers reach every note?” while our reason for keeping it depended on “which search do readers actually skip?”

Here is a hypothetical continuation that nobody has tested. Agents turn that finding into a review instruction: *when a tool promises to save work, check which step its users stopped doing.* Later, when the wiki sends reviewers borderline tag examples, would an agent notice if reviewers still read a hundred decisions and propose cheaper delivery?

That is how improvements could [compound](../theory/improvements-can-accumulate-without-compounding.md) rather than merely accumulate. The evidence must come from [later improvement work](../theory/compounding-is-tested-in-later-improvement-not-by-the-accepting-metric.md), not the metric that accepted the earlier change. First trace whether later work used the instruction. Then compare the quality and cost of that work with two alternatives: the old procedure alone, and the old procedure plus a one-line hint pointing to reviewers’ search histories.

That comparison still hands agents the problem to investigate; it leaves out **who decided the problem was worth investigating**. Planting a fault tests [reachability, not discovery](../theory/known-target-discovery-benchmarks-show-reachability-not-discovery.md); listing a good question among a thousand is different from choosing it as worth an afternoon ([how could we tell if language models lack a necessary capacity?](../notes/how-could-we-tell-if-language-models-lack-a-necessary-capacity.md)). To study that choice, we would give agents with and without the instruction comparable ordinary work. We would then compare which worthwhile investigations each group starts and misses, using [independent operator observations](../theory/removing-the-operator-can-hide-missed-problems.md).

Today people still initiate key reframings. After approving local repairs to [two notes on concept formation](../reference/case-studies/who-reconsidered-the-two-concept-formation-notes.md), the operator asked what the first note was for. The notes had mixed separate questions, so their authors were defending claims they could have dropped. The operator’s question led them to separate the questions. Later an investigator, choosing these drafts with hindsight, asked two fresh agent sessions to reconsider them. Both questioned how one draft interpreted a source, but neither explained the mixed questions. Because the investigator reopened the drafts for them, we still do not know whether an agent would interrupt ordinary work to question its purpose.

## What experience in the weights might do that the library cannot

The strongest objection comes from the thought experiment itself: becoming an experienced scientist may do something no external library can economically replace.

[Peter Naur’s compiler handover](../sources/programming-as-theory-building.ingest.md#quotes) shows how easily transfer fails. A motivated team received annotated code, extensive design documents and personal advice from the original authors, yet several proposed extensions ignored facilities already built into the compiler and documented at length. What failed to transfer was recognizing a new request as an instance of an already-solved problem. Naur’s case rules out more documentation of the same kind, yet [it tested one arrangement of static documentation and human reading from its time](../theory/naurs-compiler-case-tests-one-documentation-and-consumption-system.md)—not linked rationale, machine-maintained indexes or active checks. How much of that gap better tools can close remains empirical.

Even after a concept exists, consulting a library carries [a recurring cost](../theory/one-case-for-continued-weight-updates-rests-on-the-recurring-cost-of.md). An experienced scientist recognizes a familiar problem without lookup; an amnesiac scientist pays twice:

- **Recognition and delivery:** noticing that a lesson applies, finding it and loading it.
- **Application:** holding stacked post-training lessons in a bounded context window, which can crowd out work or force splitting tasks across calls.

Cleanly trained weights can compose prerequisites in one pass without lookup, though training and checking carry their own costs. Our partial answer is [turning routine checks into always-run programs](../theory/definitions/codification.md)—removing lookup cost for mechanical checks like broken links, while leaving natural-language explanations for judgment, such as a bad argument whose links all work. Whether that split keeps recurring costs bounded as the library grows is open.

Alongside that cost argument sits a deeper formation objection. [Richard Sutton and Khurram Javed](../sources/sutton-javed-why-ai-models-stop-learning.ingest.md#quotes) argue that continual concept formation requires updating weights rather than only adapting context state. Even if every relevant record arrived for free, could a fixed-weight community invent and select the next useful distinction in time? Lowering retrieval costs does not answer that.

## When a stronger graduating class arrives

Suppose a new graduating class arrives one morning that understands in an hour what took its predecessors a day. Was the earlier work wasted?

Inherited work already depends on its reader. In [Niklaus’s experiment](../sources/niklaus-evolve-the-harness.ingest.md#quotes), transferring one bundled mid-lineage harness (`deliverable_landing_gate`) untouched added 14.4 points to criterion pass rate within the same model family (`DeepSeek V4 Flash`) but only 0.4 points on a different family (`Nemotron-3 Ultra`). Niklaus attributes that near-zero net to offsetting effects—executable repair code cleared tool-call crashes while DeepSeek-tuned prompt playbooks hurt tasks Nemotron could already finish—though transferring one bundled harness intact neither isolated those components nor tested a generational upgrade.

Across stronger models, [what a note does for its reader decides whether it lasts](../theory/model-upgrades-obsolete-notes-by-function-rather-than-uniformly.md). Checklists for short reasoning horizons, general prose and reminders the new model applies unprompted can lose value, which we can test by withholding them on representative work. Two kinds of record have the best chance to survive:

- **Decisions and history:** project commitments, choices among competing sound methods and failure traces that no general ability can derive.
- **Results of long searches:** hard-to-find, cheap-to-verify [discriminating examples](../theory/discriminating-examples-may-outlast-principles-across-upgrades.md) that a stronger reader can check quickly and reuse to test better theories.

Even if the new class discards old files, finishing yesterday’s work in an hour means it can take on harder, longer-horizon tasks until it hits its own limits. [External scaffolding remains useful at the deployment frontier](../theory/scaling-absorbs-scaffolding-at-fixed-difficulty-not-at-the-frontier.md) while assigned work stretches reliability or context and some function—such as checking results or enforcing rules—stays cheaper, more inspectable or easier to govern outside the model ([will stronger models dissolve off-weights improvements?](../theory/questions/will-stronger-models-dissolve-off-weights-improvements.md)).

Separating fixed-weight progress from upgrade effects therefore requires two comparisons. On comparable tasks, what does the same inherited record add for each generation, against its standard runtime alone and against raw history? On each generation’s hardest assigned work, what do external checks and coordination add?

## Where we stand today

**All three hypotheses remain untested.** Even three positive results would leave the title question open: a finite run can test a proposed limit, not prove indefinite progress.

The stronger result we want to see next is a growing chain of advances, each depending on earlier ones as morning three’s batch editor depended on morning two’s guarantee. In each, an agent poses a question its predecessors did not pose, uses what earlier sessions left to answer it, and leaves a starting point that makes later advances easier. At every step we track [which decisions move from people to agents](../notes/how-can-commonplace-bootstrap-an-autonomous-improvement-loop.md) separately from [whether later work improves](../notes/how-can-we-test-whether-an-agent-improves-its-own-methods.md), and separate both from what a stronger model recovers after an upgrade.

## Where to go next

- **Why keep explanations?** [What does a learning system gain by retaining a theory?](../notes/what-does-a-learning-system-gain-by-retaining-a-theory.md) works through a build-failure case and controlled tests for diagnosis, separable premises and persistence.
- **How could agents take over?** [How can Commonplace bootstrap an autonomous improvement loop?](../notes/how-can-commonplace-bootstrap-an-autonomous-improvement-loop.md) tracks operator-held decisions; [How can we test whether an agent improves its own methods?](../notes/how-can-we-test-whether-an-agent-improves-its-own-methods.md) separates improvement from autonomy in a first experiment.
- **What would count as success?** [What would count as a better improver?](../notes/what-would-count-as-a-better-improver.md) asks which later investigations a retained change makes possible.
