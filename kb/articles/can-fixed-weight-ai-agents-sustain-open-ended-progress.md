---
description: "Commonplace's research program, framed through scientists who forget each day's work: removing vs. dividing prerequisites, tighter learning loops, three untested bets against raw history and code, weight-update objections, and model upgrades."
type: articles/types/article.md
status: draft
byline: Zbigniew Lukasiak
source_notes:
  - kb/reference/commonplace-declared-frame.md
  - kb/theory/abstraction-can-remove-prerequisites-for-the-next-advance.md
  - kb/theory/dividing-prerequisites-across-specialists-is-not-reducing-them.md
  - kb/theory/shorter-learning-loops-can-accelerate-discovery.md
  - kb/theory/raw-accumulation-does-not-create-usable-memory.md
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
  - kb/theory/why-a-harness-function-is-external-predicts-its-fate-across-upgrades.md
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

To keep advancing, a successor must build on earlier work without reconstructing it. An index helps by speeding up search, yet it still leaves the scientist with the same body of work to understand. To shrink what tomorrow’s scientist must understand, the community needs [checked abstractions](../theory/abstraction-can-remove-prerequisites-for-the-next-advance.md)—proved theorems, verified numerical libraries or calibrated instruments—that let a successor rely on an exact guarantee and its conditions of use without re-deriving the proof or reading the internals. What the new work *depends on* separates from what its author *must understand*, turning yesterday’s result into a starting point for today’s.

Skipping earlier work still leaves two costs: **understanding** the guarantee and its conditions, and having **grounds to trust** that it still holds. A scientist can rely on a proved theorem, a calibrated instrument or a verified program only if they have reason to trust the proof, calibration or verification behind it. If someone later alters an instrument or rewrites a program for speed without re-checking it, verifying that the guarantee still holds can reopen yesterday’s work and consume the whole day, even though the new step itself takes an hour.

Can the community keep producing such starting points—and keep them trustworthy—as the foundations grow? Overcoming amnesia becomes a primary research problem of its own.

## Replacing a lifetime with a day

Our amnesiac scientists face the same constraint as human scientists, only compressed from a lifetime into a single day. Every human generation starts without prior knowledge and has one lifetime to reach an expanding frontier and extend it. Inventions like algebraic notation, calculus and modular software made earlier achievements cheaper to use. Historically, however, human science has also coped by [dividing prerequisites across narrower specialists and larger teams](../theory/dividing-prerequisites-across-specialists-is-not-reducing-them.md). When one person cannot know everything a problem requires, a team splits the work—just as an agent system splits a job across separate sessions when it outgrows one context window. That keeps each participant’s starting load flat, but total prerequisites stay the same and coordination costs rise.

In human science, better books and tools always develop alongside scientists gaining decades of personal experience, so it is hard to tell how much each contributed. Fixed-weight models separate the two: every session starts with the same weights, so when we also hold human help steady, we can observe how far a shared record and tools carry progress on their own. That leads to the general question behind our work: **how can a community of bounded intellectual workers sustain open-ended intellectual progress?**

## Why keep the weights fixed?

Why study what agents can do without updating their weights? There are two immediate reasons—one about having a tight, continual loop today, and one practical—alongside two further potential advantages.

First, editable external records already allow a **tight continual loop**. Continual-learning research aims to make weight updates fast and reliable, but today an agent can already try a revised instruction on the very next task (even though our loop is not yet autonomous and still involves human judgment). That speed matters when ideas only emerge sequentially: if a lab revises a calibration procedure in the morning and only then notices that the remaining error follows sample order, running more morning copies in parallel would never have tested reversing the order in the afternoon. When sequential feedback matters, [a shorter learning loop can accelerate discovery](../theory/shorter-learning-loops-can-accelerate-discovery.md). Fast continual weight updates or slow checks on an instruction’s effects could change that balance, and the two routes combine: a lesson found as an editable instruction can later be trained into a model.

Second, the practical reason: editing external records is much cheaper, and because we work on hosted frontier models whose weights we cannot change—without the compute to train comparable models ourselves—it is the only route available to us for improving performance at the frontier.

Finally, keeping learned knowledge outside the weights offers two additional potential benefits: **easier interpretability**, because lessons written in natural language and code can be inspected, audited and edited directly rather than inferred from distributed parameters, and **sample efficiency**, because revising a stated explanation after conditions change may take far fewer new observations than retraining or starting over (the second hypothesis below).

## Commonplace: a laboratory for the fixed-weight predicament

[Commonplace](../index.md) is our testbed for investigating how much of this work fixed-weight agents can take on: building and maintaining a shared record and tools, and revising the rules that decide which changes to keep. Our [system boundary](../reference/commonplace-declared-frame.md#the-boundary) includes the repository, its tools and checks, the agents that use them, and the human operator; the hosted model and its weights sit outside as a fixed external dependency. Inside that boundary, discoveries live as [natural-language claims and instructions for a reader to interpret, or code rules that a program applies mechanically](../theory/definitions/representational-form.md#applying-the-labels). Both let a successor point to a rule and revise it without retraining. We judge progress by [our objective](../reference/commonplace-declared-frame.md#what-commonplace-chooses-to-count): more useful, better-warranted knowledge work for the human judgment spent.

We use Commonplace to develop Commonplace. Our first implementation is a wiki on building agentic systems, along with the instructions, workflows and software tools that operate and check it. Other teams can also use the wiki purely as a reference without modifying it.

One real episode shows what revising such a system involves. Authors could once [mark a topic page complete](../reference/adr/superseded/090-one-completeness-mark-reaches-members-in-one-hop.md) if its links reached every note tagged with that topic, directly or via another topic page, so agents could skip a full lookup. A program verified the mark, yet nothing checked whether anyone skipped the search. In [the operator’s experience](../reference/adr/140-tag-heads-are-selective.md), agents searched anyway, so maintaining complete lists cost work without reliably saving a search. We retired the mark: exact listing stayed with a program, and authors now write selective reading guides. The check worked as written; the mistake was assuming that passing it reliably saved a search.

## Three untested hypotheses

Perhaps none of this extra structure is needed: a capable model given well-searchable history and working code might do as well. We test three possible advantages of explicit explanations and checked shortcuts against that rival. Each hypothesis pairs an obstacle we expect with something that might help. None is a proven necessary step, and passing all three would still leave the larger question open.

### 1. Can knowledge accumulate faster than the cost of finding, using and maintaining it grows?

Raw history is never searched without some structure, and someone must still work out what the records mean. The question is whether [doing that work once](../theory/raw-accumulation-does-not-create-usable-memory.md) costs less than repeating it at each lookup.

For example, a short rule with two borderline tag examples can spare a reviewer from working through a hundred past decisions, but only if the savings beat the cost of delivering those examples when neither applies ([our agent memory research](../agentic-systems/topics/memory.md)), [maintaining the rule](../theory/maintenance-capacity-must-match-harmful-artifact-inflow.md), and catching silent failures. We compare the total cost of equally good decisions from inherited rules versus well-searchable history as the record grows—noting that a net saving here tests cheaper reuse, not whether prerequisites for future discoveries stay bounded.

### 2. Does keeping an explanation help when the problem changes?

Suppose an agent [skips build tests](../notes/what-does-a-learning-system-gain-by-retaining-a-theory.md) when only documentation changes, until an edit to the README breaks the build because the packaging step reads that file. The agent can keep only a fix—check whether an edited file is on the build’s input list—or also keep the explanation: any file the build reads behaves like code, and the list is supposed to name every such file. When a documentation snippet outside the list later breaks the build, the explanation points straight to the broken premise (the list is incomplete), and updating that premise covers every other included snippet at once.

An agent with only the fix could still investigate and find the same cause, so the example illustrates the mechanism rather than proving a saving. Our hypothesis is that when one condition changes while an underlying relationship survives, [revising a retained explanation takes fewer new observations on average](../theory/revising-retained-theory-should-take-fewer-samples-than-reconstruction.md) than reconstructing the rule from raw records. To test it, give matched agents the same code and searchable records, with and without the explanation, and count new cases needed to recover earlier performance; measure total cost separately. A wrong explanation can spread errors widely, and a plausible post-hoc account does not show [what actually guided the fix](../theory/revision-guided-by-rationale-needs-faithfulness-not-just-legibility.md).

### 3. Can one investigation make later investigations more productive?

Return to the completeness mark. The check answered “can readers reach every note?” while our reason for keeping it depended on “which search do readers actually skip?”

Here is a hypothetical continuation that nobody has tested. Agents turn that finding into a review instruction: *when a tool promises to save work, check which step its users stopped doing.* Later, when the wiki sends reviewers borderline tag examples, would an agent notice if reviewers still read a hundred decisions and propose cheaper delivery?

That is how improvements could [compound](../theory/improvements-can-accumulate-without-compounding.md) rather than merely accumulate. The evidence must come from [later improvement work](../theory/compounding-is-tested-in-later-improvement-not-by-the-accepting-metric.md), not the metric that accepted the earlier change—tracing whether later work used the instruction and comparing its quality and cost against both the old procedure and a simple one-line hint.

Even that comparison still hands agents the problem to investigate, leaving out **who decided it was worth investigating**—the gap between [finding a planted fault and noticing one on your own](../theory/known-target-discovery-benchmarks-show-reachability-not-discovery.md) ([how could we tell if language models lack a necessary capacity?](../notes/how-could-we-tell-if-language-models-lack-a-necessary-capacity.md)). Testing that choice requires comparing which investigations agents start and miss during ordinary work, checked against [independent operator observations](../theory/removing-the-operator-can-hide-missed-problems.md). Today people still initiate key reframings: in [one Commonplace case](../reference/case-studies/who-reconsidered-the-two-concept-formation-notes.md), the operator noticed that two drafts had tangled separate questions, whereas two fresh agent sessions later asked to reconsider those drafts missed that structural problem—and because an investigator reopened the drafts for them, we still do not know whether an agent would interrupt ordinary work to question its purpose.

## What experience in the weights might do that the library cannot

The strongest objection comes from the thought experiment itself: becoming an experienced scientist may do something no external library can economically replace.

[Peter Naur’s compiler handover](../sources/programming-as-theory-building.ingest.md#quotes) shows how easily transfer fails: a motivated team with annotated code, extensive design documents and personal advice still proposed extensions that ignored documented facilities, failing to recognize new requests as instances of already-solved problems. Naur’s case rules out more documentation of the same kind, yet [it tested one arrangement of static documentation and human reading from its time](../theory/naurs-compiler-case-tests-one-documentation-and-consumption-system.md)—not linked rationale, machine-maintained indexes or active checks.

Even after a concept exists, consulting a library carries [a recurring cost](../theory/one-case-for-continued-weight-updates-rests-on-the-recurring-cost-of.md). An experienced scientist recognizes a familiar problem without lookup; an amnesiac scientist pays twice—first to notice a lesson applies, find it and load it, and again to hold stacked lessons inside a bounded context window. Cleanly trained weights can compose prerequisites in one pass without lookup, though training and checking carry their own costs. Our partial answer is [turning routine checks into always-run programs](../theory/definitions/codification.md)—removing lookup cost for mechanical checks like broken links, while leaving natural-language explanations for judgment, such as a bad argument whose links all work. Whether that split keeps recurring costs bounded as the library grows is open.

Alongside that cost argument sits a deeper formation objection. [Richard Sutton and Khurram Javed](../sources/sutton-javed-why-ai-models-stop-learning.ingest.md#quotes) argue that continual concept formation requires updating weights rather than only adapting context state. Even if every relevant record arrived for free, could a fixed-weight community invent and select the next useful distinction in time? Lowering retrieval costs does not answer that.

## When a stronger graduating class arrives

Suppose a new graduating class arrives one morning that understands in an hour what took its predecessors a day. Was the earlier work wasted?

Inherited work already depends on its reader: in [cross-model harness transfers](../theory/why-a-harness-function-is-external-predicts-its-fate-across-upgrades.md#evidence-that-qualifies-the-claim), interface and repair code can carry over while prompts tuned to one model backfire on another. Across stronger models, [what a note does for its reader decides whether it lasts](../theory/model-upgrades-obsolete-notes-by-function-rather-than-uniformly.md). Checklists for short reasoning horizons, general prose and reminders the new model applies unprompted can lose value, which we can test by withholding them on representative work. Two kinds of record have the best chance to survive:

- **Decisions and history:** project commitments, choices among competing sound methods and failure traces that no general ability can derive.
- **Results of long searches:** hard-to-find, cheap-to-verify [discriminating examples](../theory/discriminating-examples-may-outlast-principles-across-upgrades.md) that a stronger reader can check quickly and reuse to test better theories.

Even if the new class discards old files, finishing yesterday’s work in an hour means it can take on harder, longer-horizon tasks until it hits its own limits. [External scaffolding remains useful at the deployment frontier](../theory/scaling-absorbs-scaffolding-at-fixed-difficulty-not-at-the-frontier.md) while assigned work stretches reliability or context and some function—such as checking results or enforcing rules—stays cheaper, more inspectable or easier to govern outside the model ([will stronger models dissolve off-weights improvements?](../theory/questions/will-stronger-models-dissolve-off-weights-improvements.md)).

Separating fixed-weight progress from upgrade effects therefore requires two comparisons: what the same inherited record adds for each generation on comparable tasks (against standard runtime alone and raw history), and what external checks and coordination add on each generation’s hardest assigned work.

## Where we stand today

**All three hypotheses remain untested.** Even three positive results would leave the title question open: a finite run can test a proposed limit, not prove indefinite progress.

The stronger result we want to see next is a growing chain of advances, each building on earlier post-graduation work. In each step, an agent poses a question its predecessors did not pose, uses what earlier sessions left to answer it, and leaves a starting point that makes later advances easier. At every step we track [which decisions move from people to agents](../notes/how-can-commonplace-bootstrap-an-autonomous-improvement-loop.md) separately from [whether later work improves](../notes/how-can-we-test-whether-an-agent-improves-its-own-methods.md), and separate both from what a stronger model recovers after an upgrade.

## Where to go next

- **Why keep explanations?** [What does a learning system gain by retaining a theory?](../notes/what-does-a-learning-system-gain-by-retaining-a-theory.md) works through a build-failure case and controlled tests for diagnosis, separable premises and persistence.
- **How could agents take over?** [How can Commonplace bootstrap an autonomous improvement loop?](../notes/how-can-commonplace-bootstrap-an-autonomous-improvement-loop.md) tracks operator-held decisions; [How can we test whether an agent improves its own methods?](../notes/how-can-we-test-whether-an-agent-improves-its-own-methods.md) separates improvement from autonomy in a first experiment.
- **What would count as success?** [What would count as a better improver?](../notes/what-would-count-as-a-better-improver.md) asks which later investigations a retained change makes possible.
