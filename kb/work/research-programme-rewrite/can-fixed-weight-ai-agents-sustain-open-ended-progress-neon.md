---
description: "Frames Commonplace's research program through an amnesiac scientific community: prerequisite reduction vs. division, shorter learning loops, Niklaus's two-loop contrast, three bets on external records, weight-update objections, and stronger models."
type: articles/types/article.md
status: draft
byline: Zbigniew Lukasiak
source_notes:
  - kb/reference/commonplace-declared-frame.md
  - kb/theory/abstraction-can-remove-prerequisites-for-the-next-advance.md
  - kb/theory/dividing-prerequisites-across-specialists-is-not-reducing-them.md
  - kb/theory/shorter-learning-loops-can-accelerate-discovery.md
  - kb/theory/evidence/niklauss-harness-loop-relied-on-an-outer-human-reflective-loop.md
  - kb/theory/the-practical-scheduler-is-the-host-language.md
  - kb/theory/definitions/reflective-system.md
  - kb/theory/reflection-buys-addressability.md
  - kb/theory/reflection-makes-retained-lessons-second-order.md
  - kb/theory/improvements-can-accumulate-without-compounding.md
  - kb/theory/compounding-is-tested-in-later-improvement-not-by-the-accepting-metric.md
  - kb/theory/an-optimal-long-run-learning-strategy-invests-in-its-own-machinery.md
  - kb/theory/revising-retained-theory-should-take-fewer-samples-than-reconstruction.md
  - kb/theory/naurs-compiler-case-tests-one-documentation-and-consumption-system.md
  - kb/theory/one-case-for-continued-weight-updates-rests-on-the-recurring-cost-of.md
  - kb/theory/model-upgrades-obsolete-notes-by-function-rather-than-uniformly.md
  - kb/theory/discriminating-examples-may-outlast-principles-across-upgrades.md
  - kb/theory/scaling-absorbs-scaffolding-at-fixed-difficulty-not-at-the-frontier.md
  - kb/theory/questions/will-stronger-models-dissolve-off-weights-improvements.md
  - kb/notes/what-would-count-as-a-better-improver.md
  - kb/notes/how-could-we-tell-if-language-models-lack-a-necessary-capacity.md
  - kb/reference/case-studies/who-reconsidered-the-two-concept-formation-notes.md
---

# Can fixed-weight AI agents sustain open-ended progress?

> **Working draft for discussion.** Everything may change. We welcome [comments and counterexamples](https://github.com/zby/commonplace/discussions).

Imagine a scientific community in which every scientist wakes up each morning with exactly the knowledge and abilities they had on the day they graduated.

Everything else survives. The laboratories, instruments, books, computer programs, experimental results and correspondence. The scientists can even leave instructions for their future selves.

How far could science progress under these conditions?

Until recently this would have been a rather impractical thought experiment. Today we can build something remarkably close to it.

## Why overcoming amnesia becomes a primary research program

If each morning’s scientist must read through an expanding record from the beginning, progress stalls. On day two, reading yesterday’s notes takes an hour. After a month, the morning goes to reconstructing why the lab abandoned three lines of experiment and kept a fourth. After a year, catching up takes the whole day. Eventually, understanding the current state of a problem takes longer than a single day allows. To keep advancing, the scientists must study both their subject matter and how to organize the external environment that carries yesterday’s work into today.

A checked abstraction lets a successor build on earlier work without reconstructing it, separating what the new work *depends on* from what its author *must understand* ([abstraction can remove prerequisites for the next advance](../../theory/abstraction-can-remove-prerequisites-for-the-next-advance.md)). Suppose three fresh scientists build a prerequisite-graph editor that must stay free of cycles. On morning one, a scientist writes a reachability query. On morning two, a successor proves that a proposed link from A to B creates a cycle if and only if B already reaches A, and packages a single-link operation that accepts a link exactly when the graph stays cycle-free. On morning three, a third scientist builds batch additions by applying that operation to a private copy and publishing only if every addition succeeds. The third scientist needs the second operation’s exact guarantee—not the path proof or how the query works. Other external inventions do different jobs: an index speeds up finding yesterday’s proof without shrinking it, while a unifying principle replaces several separate results with one premise that may still be expensive to apply.

Every such invention faces two distinct costs: **what the next morning’s scientist must still understand**, and **what entitles them to trust the work they skip**. In the editor, if someone later swaps in an unverified cache, checking whether the running code still meets its specification may reopen the earlier implementation—and then shortening the argument solved nothing. An index or guarantee that nobody trusts wastes effort twice—once to maintain it, and again when every scientist searches the archive anyway. Overcoming amnesia therefore becomes a primary research problem of its own.

## Replacing a lifetime with a day

This thought experiment replaces a human lifetime with a single day.

Human scientists face the same constraint on a slower timescale. Every generation starts without prior knowledge and has a bounded lifespan to reach an expanding frontier and extend it. Some intellectual inventions—algebraic notation, calculus, modular software and standardized instruments—made earlier achievements cheaper to use and build upon. Historically, however, human science has also coped with deeper frontiers by [dividing prerequisites across narrower specialists and larger teams](../../theory/dividing-prerequisites-across-specialists-is-not-reducing-them.md) rather than reducing them. Splitting a job across more specialists or more agent calls keeps each actor’s starting load flat, but the full set of prerequisites stays the same and coordination costs rise.

In human science, better books and tools also develop alongside scientists gaining decades of personal experience. Fixed-weight language models separate those two factors. Every session starts with the same weights, so when we hold human help steady, we can observe how far the shared record and tools carry progress on their own. This leads directly to the general question behind our work: **how can a community of bounded intellectual workers sustain open-ended intellectual progress?**

## Why keep the weights fixed?

One of the first things our scientists might try to invent is a cure for amnesia. Why study what they can do without one?

Our immediate reason is practical: we can run experiments with a hosted model whose weights we cannot change, and we lack the computing resources to train a comparable model ourselves. Even with training hardware, we would still want to know how quickly the scientists can test a conjecture, find out what they got wrong and try again.

Fast sequential feedback lets a community test ideas that only appear after seeing the last result. Suppose a laboratory gets inconsistent measurements, revises the calibration procedure and tries it that morning. The discrepancy persists, but now the scientists notice that it follows the order in which they test the samples, so they spend the afternoon reversing the order. Running more copies of the morning’s experiment in parallel would not have tested an idea they only got from seeing its results.

An agent can try a revised instruction on the next task. If changing its behavior through training would take days to prepare and check, the agent might finish several rounds of conjecture and criticism in the meantime. That is how [a shorter learning loop could accelerate discovery](../../theory/shorter-learning-loops-can-accelerate-discovery.md). The comparison could go the other way if weight updates are fast or instruction effects are hard to check, and editable external records are compatible with later training. What matters is how soon the next experiment can use what the last one taught us.

## Commonplace: a laboratory for the fixed-weight predicament

Learning outside the weights already works on hard benchmarks. In [Joel Niklaus’s Meta-Harness experiment](../../sources/niklaus-evolve-the-harness.ingest.md#quotes), an automated loop around a frozen open model (`DeepSeek-V4-Pro`) used a separate proposer (`Claude Opus 4.8`) to read run history, form hypotheses and write one new mechanism at a time into the surrounding Python harness. On a held-out Legal Agent Benchmark test set, that loop raised criterion pass rate from 63.4% to 80.1% and whole-task success from 0% to 5.0%. Transferring one bundled mid-lineage harness untouched to another model family (`Nemotron-3 Ultra`) netted only +0.4 points, because executable repair code cleared tool-call crashes while DeepSeek-tuned prompt playbooks hurt tasks the model could already finish. Yet [a git-history audit of that repository](../../theory/evidence/niklauss-harness-loop-relied-on-an-outer-human-reflective-loop.md) shows two nested loops. The automated inner loop was forbidden from modifying its own search, validation or scoring machinery; an outer human-and-assistant loop in git commits repeatedly repaired how the inner loop composed wins, digested history, validated candidates and scored promotions.

[Commonplace](../../index.md) investigates what happens when we bring that outer loop inside the system’s own revisable boundary. Commonplace draws its [system boundary](../../reference/commonplace-declared-frame.md#the-boundary) around the repository, its tools and checks, the agent harnesses and prompts that consume them, and the human operator; the hosted language model and its weights sit outside as a fixed external dependency. Inside that boundary, rules, checks and explanations live in [natural language and code](../../theory/definitions/representational-form.md#applying-the-labels) that can be inspected, criticized and edited without retraining a model. A retained change counts as [learning](../../reference/vocabulary-collisions/learning.md) when it alters later behavior; whether it counts as improvement depends on our [objective](../../reference/commonplace-declared-frame.md#what-commonplace-chooses-to-count): more useful, better-warranted knowledge work for the human judgment spent.

We use Commonplace to develop Commonplace. Our first implementation is a wiki maintained by people and agents together, along with the contracts, instructions and software checks that govern it. Because this wiki accumulates knowledge about agentic system engineering—how to organize context, memory, checks and workflows—other teams can also use it purely as a reference without modifying it. Other domains may require agents to [build and maintain substantial software](../../theory/new-domains-can-turn-theory-builders-into-software-houses.md) rather than a wiki.

One episode shows how the system revises its own rules in practice. Under [an earlier rule](../../reference/adr/superseded/090-one-completeness-mark-reaches-members-in-one-hop.md), authors could mark a topic page complete if its links reached every note carrying that tag, directly or through a linked topic page, so agents could skip a full membership lookup. Nothing checked whether anyone skipped it. In our human maintainer’s experience, [agents checked membership anyway](../../reference/adr/140-tag-heads-are-selective.md), so maintaining those links imposed work without reliably saving a search. We retired the mark: exact listing stayed with the existing membership collector, while we revised the topic-page contract, validator and agent instructions so authors write selective reading guides instead.

Our central wager against raw harness search is narrow and falsifiable: raw history and working code might already do the job, or retaining explicit explanations and checked abstractions might help successors handle *different* future problems and criticize their own evaluation rules at lower total cost.

## Three bets about what a shared record and tools can buy

We organize that wager into three linked questions—each naming a mechanism, its main limit and what would test it.

### 1. Can knowledge accumulate faster than the cost of finding, using and maintaining it grows?

As cases accumulate, can successors make decisions of equal quality more cheaply with inherited rules, examples and checks than by reconstructing them from raw history? A validator can reject unregistered tags mechanically, whereas judging whether a note *deserves* a tag is softer: two borderline examples may spare a reviewer a hundred prior decisions, yet [delivering them](../../agentic-systems/topics/memory.md) on every review taxes calls where neither applies. Any saving must survive [upkeep](../../theory/maintenance-capacity-must-match-harmful-artifact-inflow.md), exceptions, false alarms and human judgment. A silent report from a flawed check can also reassure the community that a bad practice works, making a fault harder to notice than with no tool at all.

### 2. Can retained explanations guide diagnosis and adaptation across different problems?

A second bet asks why the community should retain *explanations* rather than only raw logs or working patches. Under a structured shift—where a dependency, parameter or applicability condition changes while an underlying relationship survives—[revising a retained theory should take fewer new observations on average than reconstructing the rule from raw records](../../theory/revising-retained-theory-should-take-fewer-samples-than-reconstruction.md). Because a theory with broad [explanatory reach](../../theory/first-principles-reasoning-selects-for-explanatory-reach-over.md) names shared premises, repairing one premise updates many unseen predictions at once.

One Commonplace episode illustrates the cross-problem reach we are betting on. In May 2026, a general orchestration note argued that [the practical scheduler is the host language](../../theory/the-practical-scheduler-is-the-host-language.md), predicting that external state is justified only when a run must outlive its process or outgrow memory. Five to six months later, that premise guided two different subsystems: moving headless analysis workflows onto a standalone worker-launch runtime (Workjig, [ADR 119](../../reference/adr/119-analysis-workers-launch-through-workjig.md)) and retiring our 50 MB SQLite review store in favor of Python workflows over hashed result files ([ADR 127](../../reference/adr/127-review-runs-as-workflows-over-result-files.md)). Both changes kept external state only where a run must resume after interruption or preserve freshness across runs—the lifetime boundary the May note predicted.

That episode was **human-guided**, not autonomous. Testing whether retained explanations help agents reuse or repair premises without human steering requires controlled comparisons. We must withhold the explanation to check whether [a readable rationale faithfully guided the repair](../../theory/revision-guided-by-rationale-needs-faithfulness-not-just-legibility.md), measure outcomes and total cost against reconstruction from raw history ([what a learning system gains by retaining a theory](../../notes/what-does-a-learning-system-gain-by-retaining-a-theory.md)), and account for broad errors when a theory is wrong.

### 3. Can reflective inquiry into the community’s own methods compound?

A system is [reflective](../../theory/definitions/reflective-system.md) with respect to selected aspects when an internal process uses a causally connected representation of how the system operates. In Commonplace, readable contracts, type specs, instructions and decision records serve as that working self-representation: revising the tag-head contract directly changed both what the validator checks and how later sessions author topic pages. Unlike weight updates in self-play, reflection makes each retained commitment a [named, editable object](../../theory/reflection-buys-addressability.md) that a later revision can [reject, rewrite or rescope](../../theory/reflection-makes-retained-lessons-second-order.md) in one step.

A local patch may help only when the same failure recurs, whereas a unifying explanation, notation or checked interface—whether about a domain or about the community’s own methods—can transform later inquiry. Accumulating knowledge in the community’s own theory and methods of learning is specifically **expected to compound**, because improvements to search, criticism or testing feed back into *later improvement work*, either directly or through time and compute freed for later work ([investing in the learning machinery](../../theory/an-optimal-long-run-learning-strategy-invests-in-its-own-machinery.md)). Yet reflection supplies a structural path, not a guarantee ([improvements can accumulate without compounding](../../theory/improvements-can-accumulate-without-compounding.md)). Testing compounding requires measuring productivity in *later improvement episodes*, not the metric that accepted the earlier tool. We must trace whether later work used the change, then compare its productivity with a frozen snapshot and with an unchanged improver given a one-line pointer to the relevant evidence ([compounding is tested in later improvement](../../theory/compounding-is-tested-in-later-improvement-not-by-the-accepting-metric.md)), and check whether agents spot blind spots in their own instruments ([what would count as a better improver](../../notes/what-would-count-as-a-better-improver.md)).

## What experience in the weights might do that the library cannot

The strongest objection arises directly from the thought experiment: *perhaps there is something about becoming an experienced scientist that cannot economically be replaced by preparing the external environment.*

First, [Peter Naur’s compiler handover](../../sources/programming-as-theory-building.ingest.md#quotes): a motivated successor group received full annotated code, extensive written design discussion and personal advice, yet the original authors judged that their proposed extensions ignored facilities already built into the compiler and described in its documentation. What failed to transfer was recognizing a new request as an instance of a problem the system already solved. Naur’s case rules out "more prose of the same kind," yet [it tested one arrangement of static documentation and human reading from its time](../../theory/naurs-compiler-case-tests-one-documentation-and-consumption-system.md)—not linked rationale, machine-maintained indexes, dependency-aware context assembly or active checks. How much of that gap a better-organized record and tools can close remains empirical.

Second, [Richard Sutton and Khurram Javed](../../sources/sutton-javed-why-ai-models-stop-learning.ingest.md#quotes) argue that continual concept formation requires updating model weights rather than only adapting context state. Even after a concept exists, there is also [the recurring cost of using retained experience](../../theory/one-case-for-continued-weight-updates-rests-on-the-recurring-cost-of.md). When weight updates internalize a concept so that it activates reliably unprompted, an experienced scientist recognizes a familiar problem without lookup. An amnesiac scientist consulting a library pays two recurring costs:

- **Recognition and delivery:** noticing when a lookup is needed, finding the right record, loading instructions or running routers.
- **Application:** holding stacked post-training concepts in a bounded context window, which can degrade performance or force splitting work across multiple calls. Cleanly internalized weights compose prerequisites in a single forward pass.

Our working strategy is to separate routine checks from occasional judgment. [Turning routine checks into always-run programs](../../theory/definitions/codification.md) removes lookup and prompt-token costs for running the check itself—for example, checking every edit for broken links, although repair diagnostics can still enter context. Natural-language explanations stay available when an agent must judge a broken argument whose links all resolve. Whether this division keeps recognition and application costs bounded as the library grows is one open question. Sutton and Javed’s formation objection remains alongside it: even if every relevant record arrived for free, could a fixed-weight community originate and select the next useful distinction in time?

## When a stronger graduating class arrives

Now add one complication to the thought experiment. After years of building notations, indexes, theories and checks for daily amnesia, a new graduating class arrives one morning that can understand in an hour what took their predecessors a day.

Was the earlier work wasted? Some of it loses value immediately, because [obsolescence hits notes unevenly depending on their function](../../theory/model-upgrades-obsolete-notes-by-function-rather-than-uniformly.md): checklists for short reasoning horizons, familiar general prose, and reminders whose principles the new model activates reliably unprompted (confirmed by withholding them on representative work). Two parts of the inherited record are the strongest candidates to survive:

- **Local commitments and history:** project decisions, choices among incompatible competent methods, empirical failure traces and local constraints that no general prior can derive.
- **Preserved search work:** hard-to-discover, cheap-to-verify [discriminating examples](../../theory/discriminating-examples-may-outlast-principles-across-upgrades.md) that a stronger reader can check quickly and reuse in new ways, such as testing a replacement theory against recorded boundary failures.

A separate question is whether the stronger class still needs external structure even if it discards yesterday’s files and writes new ones afresh. Because it finishes old work in an hour, deployments can assign harder, longer-horizon tasks until it reaches its own limits. [Scaling absorbs scaffolding at fixed task difficulty, not at the deployment frontier](../../theory/scaling-absorbs-scaffolding-at-fixed-difficulty-not-at-the-frontier.md)—provided assigned work continues to stretch reliability or usable context, and at least one function remains cheaper, more inspectable or more governable outside the model ([will stronger models dissolve off-weights improvements?](../../theory/questions/will-stronger-models-dissolve-off-weights-improvements.md)).

Fixed-weight progress and cross-upgrade transfer are therefore independent. Separating them requires two comparisons: test what the same inherited record adds for *each* generation on comparable tasks (against raw history and no record), and test separately on each generation’s hardest assigned work what external checks or coordination add over the model and its standard runtime.

## Where we stand today

**All three bets remain untested.** We are still doing conceptual groundwork to establish fair baselines before running full experiments, and two methodological traps require explicit controls. First, planting a known defect tests reachability rather than [discovery](../../theory/known-target-discovery-benchmarks-show-reachability-not-discovery.md); generating a good question among a thousand is different from choosing to spend one afternoon investigating it ([how could we tell if language models lack a necessary capacity?](../../notes/how-could-we-tell-if-language-models-lack-a-necessary-capacity.md)). Second, in Commonplace today the human operator still initiates key reframings. When [reconsidering two notes on concept formation](../../reference/case-studies/who-reconsidered-the-two-concept-formation-notes.md), two fresh agent sessions questioned source treatment but missed that tangling distinct questions across the two drafts forced each note to qualify claims belonging in the other. For this reason, we track [which decisions move from people to agents](../../notes/how-can-commonplace-bootstrap-an-autonomous-improvement-loop.md) separately from [whether later work improves](../../notes/how-can-we-test-whether-an-agent-improves-its-own-methods.md), and rely on [independent operator observations](../../theory/removing-the-operator-can-hide-missed-problems.md) to expose problems agents overlook.

## Where to go next

- **Theory retention vs. fixes:** [What Does a Learning System Gain by Retaining a Theory Rather Than Just the Fix?](../../notes/what-does-a-learning-system-gain-by-retaining-a-theory.md) works through the build-failure case and counterfactual tests for diagnosis, separable premises and persistence.
- **Autonomy and experiments:** [How can Commonplace bootstrap an autonomous improvement loop?](../../notes/how-can-commonplace-bootstrap-an-autonomous-improvement-loop.md) tracks operator-held decisions; [How can we test whether an agent improves its own methods?](../../notes/how-can-we-test-whether-an-agent-improves-its-own-methods.md) separates improvement from autonomy in a first experiment.
- **Underlying theory:** Start with [abstraction removing prerequisites](../../theory/abstraction-can-remove-prerequisites-for-the-next-advance.md), [reflective system](../../theory/definitions/reflective-system.md), [revising a retained theory under structured shifts](../../theory/revising-retained-theory-should-take-fewer-samples-than-reconstruction.md), [compounding in later improvement](../../theory/compounding-is-tested-in-later-improvement-not-by-the-accepting-metric.md) and [will stronger models dissolve off-weights improvements?](../../theory/questions/will-stronger-models-dissolve-off-weights-improvements.md).
