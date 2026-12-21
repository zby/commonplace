---
description: "Frames Commonplace's research program through an amnesiac scientific community: reflectivity and addressability, sample-efficient theory revision under shift, weight-update objections, and stronger model generations."
type: articles/types/article.md
status: draft
byline: Zbigniew Lukasiak
source_notes:
  - kb/reference/commonplace-declared-frame.md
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

# What should one generation of AI agents leave for the next?

> **Working draft for discussion.** Everything may change. We welcome [comments and counterexamples](https://github.com/zby/commonplace/discussions).

Imagine a scientific community in which every scientist wakes up each morning with exactly the knowledge and abilities they had on the day they graduated.

Everything else survives. The laboratories, instruments, books, computer programs, experimental results and correspondence. The scientists can even leave instructions for their future selves.

How far could science progress under these conditions?

Until recently this would have been a rather impractical thought experiment. Today we can build something remarkably close to it.

## Why overcoming amnesia becomes a primary research programme

Trace what happens to this community over its first few years.

On day two, reading yesterday’s notes takes an hour. If each morning’s scientist has to replay an ever-growing history from scratch, after a month the morning goes to reconstructing why the lab abandoned three lines of experiment and kept a fourth. After a year, catching up takes the whole day. Eventually, merely understanding the problem exceeds the time available before the next morning wipes the slate clean.

If the community only piles up experimental logs and lab reports, progress stalls under the weight of its own record. To keep moving, the scientists cannot study only their external subject. They must devote serious effort to the external environment that carries yesterday’s work into today: better abstractions and notation, problem decomposition, instruments that automate routine measurement and reasoning, programming languages, specialist libraries, indexes and rules for deciding what to read.

And they must investigate which of those inventions actually pay off. An index that nobody trusts wastes effort twice: once to maintain it, and again when every morning’s scientist searches the archive anyway. Overcoming amnesia stops being housekeeping and becomes a primary research programme in its own right.

## Replacing a lifetime with a day

This predicament is less exotic than it first appears. We have simply replaced a human lifetime with a single day.

Human scientists face the same bottleneck on a slower clock. Every generation is born knowing nothing of the discipline it will enter, and each scientist has a bounded lifespan in which to reach an expanding frontier and push it further. Some of the most consequential inventions in intellectual history—algebraic notation, calculus, modular software, standardized instruments, peer-reviewed syntheses—are the ones that made prior achievements cheaper to acquire, manipulate and build upon.

The broader question, then, is not specific to any one software architecture: **how can a community of bounded intellectual workers sustain open-ended intellectual progress?**

Fixed-weight language models give us an unusually well-controlled setting for investigating an extreme version of this question. Each fresh session starts with the same trained weights—the same graduation-day capabilities. Holding the weights fixed removes one major confound that human history cannot easily separate: when human science advances, both the shared record and the living practitioners change together. Fixing the agents’ weights rules out a smarter graduate as the explanation for progress, leaving comparisons to hold human guidance steady—or record who supplied it—so we can isolate what changes to the shared knowledge, methods and tools contribute.

## Commonplace: a laboratory for the fixed-weight predicament

[Commonplace](../index.md) is a first attempt to study this predicament directly. It investigates open-ended learning in [localized forms](../theory/definitions/representational-form.md#applying-the-labels)—natural language and formal symbols—because an explanation, a procedure or a program can be inspected, criticized and edited without retraining a model. A retained change counts as [learning](../reference/vocabulary-collisions/learning.md) when it alters later behavior; whether it counts as improvement depends on our [objective](../reference/commonplace-declared-frame.md#what-commonplace-chooses-to-count): more useful, better-warranted knowledge work for the human judgment spent.

We use Commonplace to develop Commonplace. Our first realization is a wiki that people and agents maintain together, including the instructions and software tools for maintaining it. Other teams can use a wiki simply as a reference without asking agents to revise its methods, and other domains may require agents to [build and maintain substantial software](../theory/new-domains-can-turn-theory-builders-into-software-houses.md).

One concrete episode shows how the arrangement works—and where the hard questions begin. Under [an earlier rule](../reference/adr/superseded/090-one-completeness-mark-reaches-members-in-one-hop.md) (building on [ADR 026](../reference/adr/superseded/026-tag-readme-type-with-completeness-and-coverage-marks.md)), authors could mark a topic page complete if its links reached every note carrying that tag, directly or through a linked topic page, so agents reading the page could skip a membership lookup.

Nothing checked whether anyone actually skipped the lookup. In our human maintainer’s experience, [agents checked membership anyway](../reference/adr/140-tag-heads-are-selective.md). Maintaining those links therefore imposed work without reliably saving a search. We retired the mark: today the validator rejects it, a collector generates the exact member list, and authors write selective guidance on what to read first.

In Commonplace’s [declared frame](../reference/commonplace-declared-frame.md#the-boundary), the operator, the agents, the wiki and its tools sit inside one system; the model provider and model weights sit outside. The episode above is a small case of how practice can revise the instructions that govern later practice—and it immediately raises the central puzzle: could an amnesiac community of agents have noticed and repaired that flaw without the operator?

## Two conjectures about what external organization can buy

Even with fixed weights, there are two distinct reasons to think an organized external record could support more than passive storage. Both are conjectures with sharp limits, not established facts.

### 1. Reflectivity, addressability and compounding

A system is [reflective](../theory/definitions/reflective-system.md) with respect to selected aspects when an internal process uses a causally connected representation of how the system operates: changes in practice can update the representation, and operations mediated through it shape later practice. The topic-page episode shows both directions inside Commonplace’s boundary: the operator’s observation of repeated searches led to revising the coverage rule, and the revised validator and collector now govern every later tag check and lookup. Direct editing of those rules (*intercession*) is a further feature of this implementation, not a requirement of every reflective architecture.

It is tempting to equate reflection with accumulation, but that claims too much. A neural network trained by self-play accumulates improvements in its weights without any self-representation. What reflection distinctively buys is [addressability](../theory/reflection-buys-addressability.md): retained commitments become readable objects that later work can inspect, criticize and target directly.

Addressability enables [second-order operations](../theory/reflection-makes-retained-lessons-second-order.md) on prior commitments. Instead of only training over an old behavior or rolling back a whole system, a later lesson can operate on a specific commitment in one step: **reject** a rule outright, **revise** its content while keeping its identity and history, or—when its applicability conditions are represented—**rescope** its boundary. Because the community’s own methods of inquiry are represented in the same forms, those operations apply recursively: the same intellectual moves used to criticize a claim about a compiler or a dataset can be turned on the procedures used to acquire, check and pass on knowledge.

Accumulating knowledge in the community’s own theory and methods of learning is specifically **expected to compound**. An improvement to how the community searches, criticizes or tests is paid for once and reused across every later episode that runs through the improved machinery, which is why [investing in the learning machinery](../theory/an-optimal-long-run-learning-strategy-invests-in-its-own-machinery.md) can outperform spending every morning on immediate domain work.

Yet we cannot be sure in advance that it compounds, or for how long—settling that would answer some of the deepest open questions about science and technology themselves. Reflection supplies a structural path, not a guarantee: [improvements can accumulate without compounding](../theory/improvements-can-accumulate-without-compounding.md), leaving each new fix as expensive as the last. Compounding therefore remains an empirical conjecture: an earlier improvement to the learning machinery must counterfactually make *later* improvements cheaper, more reliable or less dependent on human judgment—either directly or by freeing capacity that is actually reinvested into further improvement—and must keep its upkeep below what it saves.

### 2. Sample efficiency under structured shifts

A second, distinct conjecture concerns why the community should retain *explanations* rather than only raw logs or working patches. Suppose a task changes in a **structured** way: a parameter, dependency or applicability condition shifts while an underlying causal or compositional relation survives. The statistical conjecture is that across prespecified task families, [revising a retained addressable theory should take fewer new observations on average than reconstructing the rule from raw input-outcome records](../theory/revising-retained-theory-should-take-fewer-samples-than-reconstruction.md).

The leverage comes from [explanatory-reach](../theory/first-principles-reasoning-selects-for-explanatory-reach-over.md) combined with addressable premises. Consider a build system whose retained theory states two things: files read by the build behave as code, and the configured input list names every file the build reads. Later, the build system gains support for included snippets—a structured shift in which the link between reading a file and needing a check survives, while the configured list now names only entry points. When an edit to an unlisted snippet breaks the build, criticism has a specific premise to suspect: that the list is exhaustive. Repairing that single premise predicts that a second, unseen included snippet also needs checking before another failure has to teach the same lesson.

The real competitor is not a static lookup table, which has no cross-case leverage, but a reconstructor given the same searchable history, base model and inference budget, allowed to rebuild a rule before its first target prediction. Comparing both arms on how many new outcomes each needs to regain a specified performance level tests reuse and revision of an already derived theory; how the community discovered or selected that theory in the first place is a separate question.

Three limits sit directly beside this conjecture:

- **Negative transfer.** A broad theory that is wrong fails just as widely as a right one generalizes, and [stating where a lesson stops](../theory/abstract-an-experience-only-when-you-can-state-the-boundary.md) is a judgment that the evidence does not hand over.
- **Observations versus total cost.** Needing fewer new experimental observations is a separate claim from lower total cost once retrieval, applicability checking and maintenance are counted. Under tight per-step budgets, cheaper forgetting and tracking can beat persistent reuse.
- **The reconstruction baseline.** Retaining a theory saves new observations—not merely compute—only when raw historical records underdetermine which relation held or omit the testing record that localized which premise failed, or when a budget-limited reconstructor recovers the surviving relation less reliably.

The two conjectures reinforce each other. Reflection makes a specific premise an addressable target for rejection, rescoping or revision, while reuse of that premise across cases gives a single repair its cross-case reach. Turned back onto the community’s *own* methods, sample-efficient theory revision is how a community could repair a flawed review or search assumption without re-running months of failed work.

## What experience in the weights might do that the library cannot

The strongest objection to this entire programme already lives inside the thought experiment: *perhaps there is something about becoming an experienced scientist that cannot economically be replaced by any amount of preparation of the external environment.*

Two distinct lines of argument press this objection.

The first is [Peter Naur’s account of a compiler handover](../sources/programming-as-theory-building.ingest.md#quotes). A motivated successor group received the full program text, annotated sources, extensive written design discussion and personal advice from the original authors. Yet in several major cases, the original group judged that the successors’ proposed extensions ignored facilities already built into the compiler and described at length in its documentation, adding patches that damaged its structure. What failed to transfer was the ability to recognize a new demand as an instance of a problem the compiler already solved.

Naur’s case rules out a naive answer in which more prose of the same kind transfers understanding. At the same time, [it tested one historically bounded documentation-and-consumption arrangement](../theory/naurs-compiler-case-tests-one-documentation-and-consumption-system.md)—not rationale linked to the decisions it governs, machine-maintained indexes, dependency-aware context assembly or active checks. It leaves open whether better external organization can transfer more of that capacity, and where the remaining gap sits.

The second objection comes from [Richard Sutton and Khurram Javed](../sources/sutton-javed-why-ai-models-stop-learning.ingest.md#quotes), who argue that continual concept formation requires updating model weights rather than only adapting context state. Even setting concept formation aside, there is a separate pressure once a concept already exists: [the recurring cost of using retained experience](../theory/one-case-for-continued-weight-updates-rests-on-the-recurring-cost-of.md). When weight updates internalize a concept so that it activates reliably unprompted, an experienced scientist recognizes a familiar problem without looking anything up. An amnesiac scientist consulting a library must recognize the problem before knowing what to retrieve, or pay the cost of loading instructions and running routers on every morning’s work.

Our working bet is to split what must happen every time from what needs occasional reconsideration. [Codification](../theory/definitions/codification.md) into always-run programs removes lookup and prompt-token costs for running the check itself where a rule can be formalized—checking every edit for broken links, for instance, though repair diagnostics can still enter context—while natural-language explanations remain available when an agent needs to recognize a broken argument whose links all resolve. Whether that split can keep recognition and application costs bounded as the library grows is one open empirical question. The formation objection remains alongside it: even if every relevant record arrived for free, could a fixed-weight community originate and select the next useful distinction in time?

## Three questions that structure the research programme

We do not know whether open-ended progress can continue indefinitely with fixed participants. We can, however, test particular limits of external organization through three linked questions—asking whether the record pays for its upkeep, saves experiments after change, and makes later improvements easier.

### 1. Can knowledge accumulate faster than the cost of finding, using and maintaining it grows?

As cases accumulate, can successors make decisions of equal quality more cheaply with inherited rules, examples and checks than by reconstructing the rules from raw history?

A validator can reject unregistered tags mechanically. Judging whether a note *deserves* a tag is softer: two borderline examples might spare a reviewer a hundred earlier decisions, yet [delivering those examples](../agentic-systems/topics/memory.md) on every review taxes calls where neither applies. Any claimed saving must survive [upkeep](../theory/maintenance-capacity-must-match-harmful-artifact-inflow.md), exceptions and human judgment—saving model calls by demanding more human oversight counts against the conjecture.

### 2. Can accumulated theories enable discoveries and adaptations that would otherwise require far more experience?

When a problem shifts or a new failure appears, do inherited explanations and addressable premises help successors diagnose faults and adapt on fewer new observations than raw cases or bare fixes alone?

In the completeness-mark episode, an agent reminded of why the mark failed might ask of a later review tool whether it actually saves reviewers work. Yet [citing an explanation does not show it guided the repair](../theory/revision-guided-by-rationale-needs-faithfulness-not-just-legibility.md), and withholding a rationale tests causal guidance rather than observation savings. Measuring both requires separate counterfactual comparisons—withholding the explanation to check guidance, and comparing against reconstruction from raw history on new outcomes—the designs developed in [what a learning system gains by retaining a theory](./what-does-a-learning-system-gain-by-retaining-a-theory.md).

### 3. Can the community improve its own ability to make further discoveries?

When the community turns retention and criticism onto its own methods—its search recipes, review criteria and diagnostic tools—do earlier improvements counterfactually make *later* improvements more productive?

Answering this requires more than checking that each new tool passes its own acceptance test. [Compounding is tested in later improvement episodes, not by the accepting metric](../theory/compounding-is-tested-in-later-improvement-not-by-the-accepting-metric.md). Suppose a tool that flags reversed edits passes its initial check because it catches reversals. Testing compounding asks whether, in a later review, that tool cuts human minutes to a verified repair compared with a frozen snapshot or a one-line reminder, with a trace showing which flagged reversal led to the diagnosis. One such episode is local evidence; sustained compounding requires a sequence of them. It also asks whether agents can notice blind spots in the very instruments they built—for example, realizing that a reversal tool misses bad edits that authors quietly work around instead of undoing ([what would count as a better improver](../notes/what-would-count-as-a-better-improver.md)).

## Puzzles we have to solve before claiming results

**All three questions remain untested.** We are still doing conceptual groundwork to establish the right baselines and controls before running full experiments.

- **Upkeep and false alarms.** Every rule, check or diagnostic tool adds maintenance cost and can fail quietly. A silent report from a flawed check can reassure the community that a bad practice is working, making a fault *harder* to notice than it was with no tool at all.
- **What the test itself supplies.** Any finite demonstration we construct can be met by a system engineered to pass it. Planting a known defect tests reachability, not [discovery](../theory/known-target-discovery-benchmarks-show-reachability-not-discovery.md). Even in ordinary work, generating a good question among a thousand candidates is different from choosing to spend one afternoon investigating it ([how could we tell if language models lack a necessary capacity?](../notes/how-could-we-tell-if-language-models-lack-a-necessary-capacity.md)).
- **Hidden human steering and attribution.** In Commonplace today, the operator still supplies key reframings. While drafting this programme, review revisions accumulated 21 local repairs across [two notes on concept formation](../reference/case-studies/who-reconsidered-the-two-concept-formation-notes.md); the operator stepped back and asked what job the first note should do, allowing whole arguments and their qualifications to be dropped. In a replay, two fresh sessions of the same model questioned how one draft treated its source, yet neither explained how the demands on the two drafts interfered with one another—and even the neutral invitation to look again supplied the occasion to reconsider.

Even writing this article illustrates the attribution puzzle. The operator’s questions shaped the framing, and when a drafting agent proposed the point about finite demonstrations, the operator selected it and asked to examine that exchange in the article itself. Keeping only the finished text and the agent’s name would hide who proposed an idea and who decided what mattered. That is why we track [which decisions move from people to agents](./bootstrapping-autonomous-selection-based-learning.md#the-bootstrap) separately from [whether later work improves](./testing-autonomous-selection-based-learning.md), and rely on [independent observations by the operator](../theory/removing-the-operator-can-hide-missed-problems.md) to expose problems the agents overlooked.

## When a stronger graduating class arrives

Now add one complication to the thought experiment.

Suppose the community has spent years building notations, indexes, theories, checks and tools to work around its daily amnesia. Then one morning a new graduating class arrives that can understand in an hour what took their predecessors a day.

Was the earlier work wasted?

Some of it becomes obsolete immediately—but [obsolescence tracks function, not uniformity](../theory/model-upgrades-obsolete-notes-by-function-rather-than-uniformly.md). Checklists that compensated for short reliable step-horizons, prose restating familiar general knowledge, and reminder notes whose principles the new model now activates reliably unprompted lose value on yesterday’s tasks—though confirming that a reminder is obsolete requires withholding it on representative work, because a model can recite a principle on request and still miss the occasion to use it. Keeping absorbed rules around can even hold the stronger class back, if an old checklist forbids rewrites that only the weaker class could not perform safely.

Two parts of the inherited record are the strongest candidates to survive:

- **Authoritative local commitments and unrecoverable history**—project decisions, empirical failure traces and constraints that no general prior can derive.
- **Preserved search work**—hard-to-discover, cheap-to-verify [discriminating examples](../theory/discriminating-examples-may-outlast-principles-across-upgrades.md) and counterexamples. Even a stronger class works in bounded sessions over large search spaces; once a crisp boundary case is written down, a stronger reader can verify it quickly and exploit it more reliably—sometimes finding uses its predecessors could not afford, such as turning a dozen recorded cases of broken arguments into a dependency checker.

A separate question is whether the stronger class still needs external structure at all, even if it discards yesterday’s files and writes new ones afresh. Because it can solve old problems in an hour, deployments can assign larger, longer-horizon work until the new class hits its own capacity limits. [Scaling absorbs scaffolding at fixed task difficulty, not at the deployment frontier](../theory/scaling-absorbs-scaffolding-at-fixed-difficulty-not-at-the-frontier.md)—provided assigned work continues to stretch reliability or usable context, and at least one function remains cheaper, more inspectable or more governable outside the model. Fixed-offset tricks shrink as a share of capacity, whereas multiplicative ways of organizing intellectual work—decomposition, abstraction, indexing and shared vocabulary—may continue to amplify stronger classes unless the new class internalizes them or maintenance becomes the bottleneck ([will stronger models dissolve off-weights improvements?](../theory/questions/will-stronger-models-dissolve-off-weights-improvements.md)).

The two halves of the research programme can therefore come apart. Years of fixed-weight progress might leave little that a stronger graduating class still needs. Conversely, today’s community might leave behind a record it can barely exploit, from which a stronger successor makes a discovery its predecessors could never afford to pursue. Separating these outcomes takes two comparisons: test what the same inherited record adds for *each* generation on comparable tasks (against raw history and no record), and test separately on each generation’s hardest assigned work what external checks or coordination add over the model and its standard runtime.

## Where to go next

- **Theory retention vs. fixes:** [What Does a Learning System Gain by Retaining a Theory Rather Than Just the Fix?](./what-does-a-learning-system-gain-by-retaining-a-theory.md) works through the build-failure example and the counterfactual tests for diagnosis, separable premises and persistence.
- **Autonomy and experimental design:** [Bootstrapping an Autonomous Improvement Loop in Commonplace](./bootstrapping-autonomous-selection-based-learning.md) tracks which decisions remain with the human operator; [Testing Whether an Agent Can Improve Its Own Methods](./testing-autonomous-selection-based-learning.md) separates improvement from autonomy in a concrete first experiment.
- **Underlying theory:** Start with [reflective system](../theory/definitions/reflective-system.md), [revising a retained theory under structured shifts](../theory/revising-retained-theory-should-take-fewer-samples-than-reconstruction.md), [compounding in later improvement](../theory/compounding-is-tested-in-later-improvement-not-by-the-accepting-metric.md) and [will stronger models dissolve off-weights improvements?](../theory/questions/will-stronger-models-dissolve-off-weights-improvements.md).
