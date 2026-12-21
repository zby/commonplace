---
description: "Frames Commonplace's research program through an amnesiac scientific community: reflectivity and expected compounding, structured-shift sample efficiency, weight-update objections, and stronger model generations."
type: articles/types/article.md
status: draft
byline: Zbigniew Lukasiak
source_notes:
  - kb/reference/commonplace-declared-frame.md
  - kb/theory/shorter-learning-loops-can-accelerate-discovery.md
  - kb/theory/treat-continual-learning-as-representational-form-coevolution.md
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

## Why overcoming amnesia becomes a primary research programme

Consider what happens to this community over time if each morning’s scientist must read through an expanding record from the beginning. On day two, reading yesterday’s notes takes an hour. After a month, the morning goes to reconstructing why the lab abandoned three lines of experiment and kept a fourth. After a year, catching up takes the whole day. Eventually, understanding the current state of a problem takes longer than a single day allows.

If the community only accumulates raw experimental logs, progress stalls. To keep advancing, the scientists must study not only their subject matter, but also how to organize the external environment that carries yesterday’s work into today. That includes abstractions, notation, problem decomposition, instruments, programming languages, specialist libraries, indexes and rules for deciding what to read.

They must also test which of those inventions actually help. An index that nobody trusts wastes effort twice: once to maintain it, and again when each scientist searches the archive anyway. Overcoming amnesia therefore becomes a primary research problem of its own.

## Replacing a lifetime with a day

This thought experiment replaces a human lifetime with a single day.

Human scientists face the same constraint on a slower clock. Every generation begins without prior knowledge and has a bounded lifespan to reach an expanding frontier and extend it. Many major intellectual inventions—algebraic notation, calculus, modular software, standardized instruments and structured syntheses—made earlier achievements cheaper to learn, manipulate and build upon.

In human science, however, better books and tools always develop alongside scientists gaining decades of personal experience. Fixed-weight language models separate those two factors. Every session starts with the same weights, so when we hold human help steady, we can observe how far the shared record and tools carry progress on their own. This leads directly to the general question behind our work: **how can a community of bounded intellectual workers sustain open-ended intellectual progress?**

## Why keep the weights fixed?

One of the first things our scientists might try to invent is a cure for amnesia. Why study what they can do without one?

Our immediate reason is practical. We can run experiments with a hosted model whose weights we cannot change, and we lack the computing resources to train a comparable model ourselves. But even with the hardware, we would want to know how quickly the scientists can put a conjecture to the test, find out what they got wrong and try again.

Suppose a laboratory gets inconsistent measurements. The scientists revise the calibration procedure and try it that morning. The discrepancy persists, but now they notice that it follows the order in which they test the samples. They spend the afternoon reversing the order. Running more copies of the morning’s experiment in parallel would not have tested an idea they only got from seeing its results.

An agent might try several revisions of a written procedure in the time it would take to prepare and check one round of training. When each result suggests the next experiment, [a shorter learning loop could accelerate discovery](../theory/shorter-learning-loops-can-accelerate-discovery.md). We might want both: rapid experiments with written procedures, followed by occasional training so the model can apply well-tested lessons without consulting the instructions every time.

We start with fixed weights because the experiment is simpler. We can compare the old and new procedures on the same model. If we change both at once, we also have to find out how much of the gain depends on the new model and procedure working together. We leave [that coevolution](../theory/treat-continual-learning-as-representational-form-coevolution.md) for future work. After a round of training, for example, which instructions should the scientists keep, revise or retire?

## Commonplace: a laboratory for the fixed-weight predicament

[Commonplace](../index.md) studies open-ended learning in [localized forms](../theory/definitions/representational-form.md#applying-the-labels). By localized forms, we mean natural language and formal symbols—text and code—rather than neural network weights. An explanation, a procedure or a program can be inspected, criticized and edited without retraining a model. In this programme, a retained change counts as [learning](../reference/vocabulary-collisions/learning.md) when it alters later behavior. Whether it counts as improvement depends on our [objective](../reference/commonplace-declared-frame.md#what-commonplace-chooses-to-count): more useful, better-warranted knowledge work for the human judgment spent.

We use Commonplace to develop Commonplace. Our first implementation is a wiki maintained by people and agents together, along with the contracts, instructions and software checks that govern it. Because this wiki accumulates knowledge about agentic system engineering—how to organize context, memory, checks and agent workflows—other teams can also use it purely as a reference when designing new agentic systems, without modifying it. Other domains may require agents to [build and maintain substantial software](../theory/new-domains-can-turn-theory-builders-into-software-houses.md) rather than a wiki.

One real episode shows how this works in practice. Under [an earlier rule](../reference/adr/superseded/090-one-completeness-mark-reaches-members-in-one-hop.md), authors could mark a topic page as complete if its links reached every note carrying that tag, directly or through a linked topic page. The goal was to let agents skip a full membership lookup. Nothing checked whether anyone actually skipped it. In our human maintainer’s experience, [agents checked membership anyway](../reference/adr/140-tag-heads-are-selective.md), so keeping the links complete required maintenance without reliably saving a search. We retired the mark. Exact listing stayed with the existing membership collector, while we revised the topic-page contract, validator and agent instructions so authors write selective reading guides instead.

In Commonplace’s [declared frame](../reference/commonplace-declared-frame.md#the-boundary), the system consists of the repository, its tools and checks, the agent harnesses and prompts that consume them, and the human operator. The hosted language model and its weights sit outside that boundary as a fixed external dependency. The topic-page episode raises our central question: could fixed-weight agents have noticed and repaired that flaw without the operator?

## Two conjectures about what a shared record and tools can buy

Even with fixed weights, two conjectures suggest that a shared record and tools can do more than store past results.

### 1. Reflectivity, addressability and compounding

A system is [reflective](../theory/definitions/reflective-system.md) with respect to selected aspects when an internal process uses a causally connected representation of how the system operates. Changes in practice can update that representation, and using the representation shapes later practice. In Commonplace, the readable contracts, type specs, instructions and decision records serve as this operative self-representation. In the topic-page episode, observed search practice led to revising the tag-head contract and instructions. That revision directly changed both what the validator checks and how later sessions read and edit topic pages. Commonplace also allows direct editing of its own rules (*intercession*), which is a feature of this implementation rather than a requirement of every reflective system.

Reflection is different from accumulation. A neural network trained by self-play accumulates improvements in its weights without representing its own rules. What reflection adds is [addressability](../theory/reflection-buys-addressability.md): a retained commitment becomes a readable object that later work can inspect, criticize and target directly. Addressability supports three [second-order operations](../theory/reflection-makes-retained-lessons-second-order.md) in a single step: **reject** a rule, **revise** its content in place, or—when its applicability conditions are written down—**rescope** where it applies. Because the community’s own methods of inquiry are stored in the same forms, agents can apply these same operations to how they search, check and pass on knowledge.

Accumulating knowledge in the community’s own theory and methods of learning is specifically **expected to compound**. An ordinary domain fix only pays off when similar domain tasks recur. An improvement to search, criticism or testing can also improve *later improvement work*, either directly or by freeing capacity that is reinvested into further improvement. For that reason, [investing in the learning machinery](../theory/an-optimal-long-run-learning-strategy-invests-in-its-own-machinery.md) can yield more over a long horizon than spending every day on immediate domain work.

We cannot be certain in advance that this compounding will occur or how long it will last; that is one of the open questions about science and technology themselves. Reflection provides a structural path, not a guarantee. [Improvements can accumulate without compounding](../theory/improvements-can-accumulate-without-compounding.md), leaving each new fix as difficult as the last. Compounding therefore remains an empirical conjecture, and any gain must exceed its maintenance cost.

### 2. Sample efficiency under structured shifts

A second conjecture asks why the community should keep *explanations* rather than only raw logs or working patches. A **structured shift** occurs when a parameter, dependency or applicability condition changes while an underlying causal or compositional relationship stays the same. Under such shifts, [revising a retained addressable theory should take fewer new observations on average than reconstructing the rule from raw input-outcome records](../theory/revising-retained-theory-should-take-fewer-samples-than-reconstruction.md).

The mechanism is [explanatory-reach](../theory/first-principles-reasoning-selects-for-explanatory-reach-over.md): a theory that states shared premises lets one targeted repair update many unseen predictions at once. This conjecture has clear limits. A broad theory that is wrong causes equally broad negative transfer, and needing fewer new observations is separate from lowering total retrieval and maintenance cost. The full argument and its reconstruction baseline are developed in [that theory note](../theory/revising-retained-theory-should-take-fewer-samples-than-reconstruction.md) and worked through in [what a learning system gains by retaining a theory](../notes/what-does-a-learning-system-gain-by-retaining-a-theory.md).

The two conjectures reinforce each other. Reflection makes a premise an addressable target for rejection, rescoping or revision. Reuse of that premise across cases gives a single repair its cross-case reach. Applied to the community’s own methods, sample-efficient revision is how flawed inquiry assumptions could be repaired without repeating months of failed work.

## What experience in the weights might do that the library cannot

The strongest objection arises directly from the thought experiment: *perhaps there is something about becoming an experienced scientist that cannot economically be replaced by preparing the external environment.*

The first line of objection is [Peter Naur’s compiler handover](../sources/programming-as-theory-building.ingest.md#quotes). A motivated successor group received full annotated code, extensive written design discussion and personal advice. Even so, the original authors judged that the successors’ proposed extensions ignored facilities already built into the compiler and described in its documentation. What failed to transfer was the ability to recognize a new request as an instance of a problem the system already solved. Naur’s case rules out "more prose of the same kind." However, [it tested one historically bounded documentation-and-consumption arrangement](../theory/naurs-compiler-case-tests-one-documentation-and-consumption-system.md), not linked rationale, machine-maintained indexes, dependency-aware context assembly or active checks. How much of that gap a better-organized record and tools can close remains an empirical question.

The second line of objection comes from [Richard Sutton and Khurram Javed](../sources/sutton-javed-why-ai-models-stop-learning.ingest.md#quotes), who argue that continual concept formation requires updating model weights rather than only adapting context state. Even after a concept already exists, there is also [the recurring cost of using retained experience](../theory/one-case-for-continued-weight-updates-rests-on-the-recurring-cost-of.md). When weight updates internalize a concept so that it activates reliably unprompted, an experienced scientist recognizes a familiar problem without looking anything up. An amnesiac scientist consulting a library pays two recurring costs:

- **Recognition and delivery costs:** noticing when a problem requires a lookup, finding the right record, loading instructions or running routers.
- **Application costs:** holding stacked post-training concepts in a bounded context window, which can degrade performance or force splitting work across multiple calls. Cleanly internalized weights compose prerequisites in a single forward pass.

Our working strategy is to separate routine checks from occasional judgment. [Codification](../theory/definitions/codification.md) into always-run programs removes lookup and prompt-token costs for running the check itself—for example, checking every edit for broken links, although repair diagnostics can still enter context. Natural-language explanations remain available when an agent must judge a broken argument whose links all resolve. Whether this division keeps recognition and application costs bounded as the library grows is one open question. Sutton and Javed’s formation objection remains alongside it: even if every relevant record arrived for free, could a fixed-weight community originate and select the next useful distinction in time?

## Three questions that structure the research programme

We can test these limits through three linked questions: whether the record pays for its upkeep, whether retained theories save observations after change, and whether method changes make later improvements easier.

### 1. Can knowledge accumulate faster than the cost of finding, using and maintaining it grows?

As cases accumulate, can successors make decisions of equal quality more cheaply with inherited rules, examples and checks than by reconstructing them from raw history? A validator can reject unregistered tags mechanically. Judging whether a note *deserves* a tag is harder: two borderline examples may spare a reviewer a hundred prior decisions, but [delivering them](../agentic-systems/topics/memory.md) on every review taxes calls where neither applies. Any claimed saving must survive [upkeep](../theory/maintenance-capacity-must-match-harmful-artifact-inflow.md), exceptions and human judgment.

### 2. Can accumulated theories enable diagnosis and adaptation that would otherwise require far more experience?

When a system shifts, do retained explanations and addressable premises guide diagnosis and reduce the new observations needed to adapt, compared with raw history or bare patches alone? Because [a readable rationale need not be the faithful basis guiding a repair](../theory/revision-guided-by-rationale-needs-faithfulness-not-just-legibility.md), testing this requires two separate comparisons: withholding the explanation to check causal guidance, and measuring new outcomes against reconstruction from raw history. These comparisons are worked through on a build-failure case in [what a learning system gains by retaining a theory](../notes/what-does-a-learning-system-gain-by-retaining-a-theory.md).

### 3. Can the community improve its own ability to make further discoveries?

When the community revises its own search recipes, review criteria and diagnostic tools, do earlier improvements counterfactually make *later* improvements more productive? [Compounding is tested in later improvement episodes, not by the accepting metric](../theory/compounding-is-tested-in-later-improvement-not-by-the-accepting-metric.md).

Suppose a tool that flags reversed edits passes its initial check because it catches reversals. Testing compounding asks what happens later, when diagnosing and repairing a flaw in the review procedure itself. Does the tool cut human minutes to a verified repair compared with a frozen snapshot (which tests *whether* the tool helped) and compared with a one-line reminder (which tests *whether* tooling beat a simple cue)? Establishing this requires a causal trace linking a flagged reversal to the diagnosis, and a sequence of such episodes for sustained compounding. It also asks whether agents can spot blind spots in their own tools—such as bad edits that authors quietly work around instead of undoing ([what would count as a better improver](../notes/what-would-count-as-a-better-improver.md)).

## Puzzles we have to solve before claiming results

**All three questions remain untested.** We are still doing conceptual groundwork to establish the right baselines and controls before running full experiments.

- **Upkeep and false alarms.** Every rule or diagnostic tool adds maintenance cost and can fail quietly. A silent report from a flawed check can reassure the community that a bad practice works, making a fault harder to notice than with no tool at all.
- **What the test itself supplies.** Any finite demonstration can be met by a system engineered to pass it. Planting a known defect tests reachability, not [discovery](../theory/known-target-discovery-benchmarks-show-reachability-not-discovery.md). Even in ordinary work, generating a good question among a thousand is different from choosing to spend one afternoon investigating it ([how could we tell if language models lack a necessary capacity?](../notes/how-could-we-tell-if-language-models-lack-a-necessary-capacity.md)).
- **Hidden human steering and attribution.** In Commonplace today, the operator still initiates key reframings. While drafting this programme, review revisions accumulated 21 local repairs across [two notes on concept formation](../reference/case-studies/who-reconsidered-the-two-concept-formation-notes.md). The operator stepped back and asked what job the first note should do, allowing whole arguments and their qualifications to be dropped. In a replay, two fresh sessions of the same model questioned how one draft treated its source, but neither noticed that tangling distinct questions across the two drafts forced each note to qualify claims belonging in the other. Even the neutral invitation to look again supplied the occasion to reconsider.

For this reason, we track [which decisions move from people to agents](../notes/how-can-commonplace-bootstrap-an-autonomous-improvement-loop.md#the-bootstrap) separately from [whether later work improves](../notes/how-can-we-test-whether-an-agent-improves-its-own-methods.md), and we rely on [independent observations by the operator](../theory/removing-the-operator-can-hide-missed-problems.md) to expose problems the agents overlooked.

## When a stronger graduating class arrives

Now add one complication to the thought experiment. After years of building notations, indexes, theories and checks for daily amnesia, a new graduating class arrives one morning that can understand in an hour what took their predecessors a day.

Was the earlier work wasted?

Some of it loses value immediately, because [obsolescence tracks a note’s function rather than hitting the archive uniformly](../theory/model-upgrades-obsolete-notes-by-function-rather-than-uniformly.md). Checklists that compensated for short step-horizons, prose restating familiar general knowledge, and reminders whose principles the new model activates reliably unprompted all erode on yesterday’s tasks. Confirming that a reminder is obsolete still requires withholding it on representative work, because a model can recite a principle on request and still miss the occasion to use it.

Two parts of the inherited record are the strongest candidates to survive:

- **Authoritative local commitments, choices among incompatible competent methods, and unrecoverable history:** project decisions, empirical failure traces and local constraints that no general prior can derive.
- **Preserved search work:** hard-to-discover, cheap-to-verify [discriminating examples](../theory/discriminating-examples-may-outlast-principles-across-upgrades.md) that a stronger reader can check quickly and reuse in new ways, such as testing a replacement theory against recorded boundary failures.

A separate question is whether the stronger class still needs external structure even if it discards yesterday’s files and writes new ones afresh. Because it finishes old work in an hour, deployments can assign harder, longer-horizon tasks until it reaches its own limits. [Scaling absorbs scaffolding at fixed task difficulty, not at the deployment frontier](../theory/scaling-absorbs-scaffolding-at-fixed-difficulty-not-at-the-frontier.md). That recurrence holds only if assigned work continues to stretch reliability or usable context, and at least one function remains cheaper, more inspectable or more governable outside the model ([will stronger models dissolve off-weights improvements?](../theory/questions/will-stronger-models-dissolve-off-weights-improvements.md)).

Fixed-weight progress and cross-upgrade transfer are therefore independent. Separating them requires two comparisons: test what the same inherited record adds for *each* generation on comparable tasks (against raw history and no record), and test separately on each generation’s hardest assigned work what external checks or coordination add over the model and its standard runtime.

## Where to go next

- **Theory retention vs. fixes:** [What Does a Learning System Gain by Retaining a Theory Rather Than Just the Fix?](../notes/what-does-a-learning-system-gain-by-retaining-a-theory.md) works through the build-failure case and counterfactual tests for diagnosis, separable premises and persistence.
- **Autonomy and experiments:** [How can Commonplace bootstrap an autonomous improvement loop?](../notes/how-can-commonplace-bootstrap-an-autonomous-improvement-loop.md) tracks operator-held decisions; [How can we test whether an agent improves its own methods?](../notes/how-can-we-test-whether-an-agent-improves-its-own-methods.md) separates improvement from autonomy in a first experiment.
- **Underlying theory:** Start with [reflective system](../theory/definitions/reflective-system.md), [revising a retained theory under structured shifts](../theory/revising-retained-theory-should-take-fewer-samples-than-reconstruction.md), [compounding in later improvement](../theory/compounding-is-tested-in-later-improvement-not-by-the-accepting-metric.md) and [will stronger models dissolve off-weights improvements?](../theory/questions/will-stronger-models-dissolve-off-weights-improvements.md).
