---
description: "Frames Commonplace's research program through an amnesiac scientific community: reflectivity and expected compounding, structured-shift sample efficiency, weight-update objections, and stronger model generations."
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

# Can fixed-weight AI agents sustain open-ended progress?

> **Working draft for discussion.** Everything may change. We welcome [comments and counterexamples](https://github.com/zby/commonplace/discussions).

Imagine a scientific community in which every scientist wakes up each morning with exactly the knowledge and abilities they had on the day they graduated.

Everything else survives. The laboratories, instruments, books, computer programs, experimental results and correspondence. The scientists can even leave instructions for their future selves.

How far could science progress under these conditions?

Until recently this would have been a rather impractical thought experiment. Today we can build something remarkably close to it.

## Why overcoming amnesia becomes a primary research programme

Trace what happens to this community over its first few years.

On day two, reading yesterday’s notes takes an hour. If each morning’s scientist must replay an ever-growing history from scratch, after a month the morning goes to reconstructing why the lab abandoned three lines of experiment and kept a fourth. After a year, catching up takes the whole day. Eventually, merely understanding the problem exceeds the time available before the next morning wipes the slate clean.

If the community only piles up experimental logs, progress stalls under the weight of its own record. To keep moving, the scientists cannot study only their external subject. They must invest in the external environment that carries yesterday’s work into today: abstractions, notation, problem decomposition, instruments automating routine measurement and reasoning, programming languages, specialist libraries, indexes and rules for deciding what to read.

And they must investigate which of those inventions actually pay off. An index that nobody trusts wastes effort twice: once to maintain it, and again when every morning’s scientist searches the archive anyway. Overcoming amnesia stops being housekeeping and becomes a primary research programme in its own right.

## Replacing a lifetime with a day

We have simply replaced a human lifetime with a single day.

Human scientists face the same bottleneck on a slower clock: every generation starts from zero and has a bounded lifespan to reach an expanding frontier and push it further. Some of the most consequential inventions in intellectual history—algebraic notation, calculus, modular software, standardized instruments, peer-reviewed syntheses—made prior achievements cheaper to acquire, manipulate and build upon.

The broader question is therefore general: **how can a community of bounded intellectual workers sustain open-ended intellectual progress?**

Fixed-weight language models offer an unusually well-controlled setting for an extreme version of this problem. Each fresh session starts with the same graduation-day weights. Fixing the agents’ weights removes one major confound that human history cannot easily separate—smarter or more experienced practitioners—so by holding human guidance steady, or recording which decisions a person supplied, we can isolate what changes to the shared knowledge, methods and tools contribute.

## Commonplace: a laboratory for the fixed-weight predicament

[Commonplace](../index.md) investigates open-ended learning in [localized forms](../theory/definitions/representational-form.md#applying-the-labels)—natural language and formal symbols—because an explanation, procedure or program can be inspected, criticized and edited without retraining a model. A retained change counts as [learning](../reference/vocabulary-collisions/learning.md) when it alters later behavior; whether it counts as improvement depends on our [objective](../reference/commonplace-declared-frame.md#what-commonplace-chooses-to-count): more useful, better-warranted knowledge work for the human judgment spent.

We use Commonplace to develop Commonplace. Our first realization is a wiki maintained by people and agents together, including the contracts, instructions and software checks for maintaining it. Other teams can use a wiki solely as a reference, and other domains may require agents to [build and maintain substantial software](../theory/new-domains-can-turn-theory-builders-into-software-houses.md).

One concrete episode illustrates how the arrangement works. Under [an earlier rule](../reference/adr/superseded/090-one-completeness-mark-reaches-members-in-one-hop.md), authors could mark a topic page complete if its links reached every note carrying that tag, directly or through a linked topic page, so agents reading the page could skip a membership lookup. Nothing checked whether anyone skipped it. In our human maintainer’s experience, [agents checked membership anyway](../reference/adr/140-tag-heads-are-selective.md), so maintaining those links imposed work without reliably saving a search. We retired the mark: exact listing stayed with the existing membership collector, while we revised the topic-page contract, validator and agent instructions so authors write selective guidance instead.

In Commonplace’s [declared frame](../reference/commonplace-declared-frame.md#the-boundary), the operator, agents, wiki and tools sit inside one system; the model provider and model weights sit outside. The episode immediately raises our central puzzle: could an amnesiac community of agents have noticed and repaired that flaw without the operator?

## Two conjectures about what external organization can buy

Even with fixed weights, two distinct conjectures explain why an organized external record could support more than passive storage.

### 1. Reflectivity, addressability and compounding

A system is [reflective](../theory/definitions/reflective-system.md) with respect to selected aspects when an internal process uses a causally connected representation of how the system operates: practice can update the representation, and operations mediated through it shape later practice. In Commonplace, readable contracts, type specs, instructions and decision records *are* that operative self-representation. In the topic-page episode, observed search practice led to revising the tag-head contract and instructions, which directly changed both what the validator enforces and how later agent sessions read and author topic pages. Direct editing of those rules (*intercession*) is a feature of this implementation, not a requirement of every reflective architecture.

Reflection is not the same as accumulation: a neural network trained by self-play accumulates improvements in its weights without any self-representation. What reflection distinctively buys is [addressability](../theory/reflection-buys-addressability.md)—retained commitments become readable objects that later work can inspect, criticize and target directly. Addressability enables [second-order operations](../theory/reflection-makes-retained-lessons-second-order.md) in one step: **reject** a rule outright, **revise** its content in place, or—when applicability conditions are represented—**rescope** its boundary. Because the community’s own methods of inquiry live in the same forms, those operations apply recursively to how the community acquires, checks and passes on knowledge.

Accumulating knowledge in the community’s own theory and methods of learning is specifically **expected to compound**. Unlike a domain fix that only amortizes across routine tasks, an improvement to search, criticism or testing feeds back into *later improvements themselves*—either directly or by freeing capacity that is reinvested into further improvement—which is why [investing in the learning machinery](../theory/an-optimal-long-run-learning-strategy-invests-in-its-own-machinery.md) can outperform spending every morning on immediate domain work.

Yet we cannot be sure in advance that it compounds, or for how long—settling that would answer some of the deepest open questions about science and technology themselves. Reflection supplies a structural path, not a guarantee: [improvements can accumulate without compounding](../theory/improvements-can-accumulate-without-compounding.md), leaving each new fix as expensive as the last. Compounding therefore remains an empirical conjecture whose net gain must survive upkeep.

### 2. Sample efficiency under structured shifts

A second conjecture concerns why the community should retain *explanations* rather than only raw logs or working patches. Suppose a task undergoes a **structured shift**: a parameter, dependency or applicability condition changes while an underlying causal or compositional relation survives. Across prespecified task families, [revising a retained addressable theory should take fewer new observations on average than reconstructing the rule from raw input-outcome records](../theory/revising-retained-theory-should-take-fewer-samples-than-reconstruction.md).

The leverage comes from [explanatory-reach](../theory/first-principles-reasoning-selects-for-explanatory-reach-over.md) combined with addressable premises. Consider a build system whose retained theory states two things: files read by the build behave as code, and the configured input list names every file the build reads. Later, the build gains support for included snippets—a structured shift where the link between reading a file and needing a check survives, while the input list now names only entry points. When an edit to an unlisted snippet breaks the build, criticism targets the exhaustiveness premise; repairing it predicts that a second, unseen included snippet also needs checking before another failure teaches the same lesson.

The real competitor is a reconstructor given the same searchable history, base model and inference budget, allowed to rebuild a rule before its first target prediction. Comparing both arms on new outcomes needed to regain a target performance level tests reuse and revision of an already derived theory; how the community discovered or selected it is a separate question. Three limits sit beside this conjecture:

- **Negative transfer.** A broad theory that is wrong fails just as widely as a right one generalizes, and [stating where a lesson stops](../theory/abstract-an-experience-only-when-you-can-state-the-boundary.md) is a judgment the evidence does not hand over.
- **Observations versus total cost.** Saving new experimental observations is distinct from lowering total cost once retrieval, applicability checking and upkeep are counted; under tight budgets, cheaper forgetting and tracking can win.
- **The reconstruction baseline.** Retaining a theory saves new observations—not just compute—only when raw history underdetermines which relation held or omits the testing record that localized the failing premise, or when a budget-limited reconstructor recovers the relation less reliably.

The two conjectures reinforce each other. Reflection makes a premise an addressable target for rejection, rescoping or revision, while reuse of that premise across cases gives a repair its cross-case reach. Turned onto the community’s *own* methods, sample-efficient revision is how flawed inquiry assumptions could be repaired without months of repeated failure.

## What experience in the weights might do that the library cannot

The strongest objection lives inside the thought experiment itself: *perhaps there is something about becoming an experienced scientist that cannot economically be replaced by any amount of preparation of the external environment.*

First, [Peter Naur’s compiler handover](../sources/programming-as-theory-building.ingest.md#quotes): a motivated successor group received full annotated code, extensive written design discussion and personal advice, yet proposed extensions that ignored facilities already built into the compiler and described in its documentation. What failed to transfer was recognizing a new request as an instance of a problem the system already solved. Naur’s case rules out "more prose of the same kind," yet [it tested one historically bounded documentation-and-consumption arrangement](../theory/naurs-compiler-case-tests-one-documentation-and-consumption-system.md)—not linked rationale, machine-maintained indexes, dependency-aware context assembly or active checks. How much of that gap better external organization can close remains empirical.

Second, [Richard Sutton and Khurram Javed](../sources/sutton-javed-why-ai-models-stop-learning.ingest.md#quotes) argue that continual concept formation requires updating model weights rather than only adapting context state. Even after a concept exists, there is [the recurring cost of using retained experience](../theory/one-case-for-continued-weight-updates-rests-on-the-recurring-cost-of.md). When weight updates internalize a concept so that it activates reliably unprompted, an experienced scientist recognizes a familiar problem without lookup. An amnesiac scientist consulting a library pays recognition and delivery costs (knowing what to retrieve, loading instructions, running routers) and *application* costs: stacking post-training concepts in context crowds the effective window or forces multi-call splitting, whereas cleanly internalized weights compose prerequisites in one forward pass.

Our working bet is to split what must happen every time from what needs occasional reconsideration. [Codification](../theory/definitions/codification.md) into always-run programs removes lookup and prompt-token costs for running the check itself—checking every edit for broken links, for instance, though repair diagnostics can still enter context—while natural-language explanations remain available when an agent needs to recognize a broken argument whose links all resolve. Whether that split keeps recognition and application costs bounded as the library grows is one open question. Sutton and Javed’s formation objection stands beside it: even if every relevant record arrived for free, could a fixed-weight community originate and select the next useful distinction in time?

## Three questions that structure the research programme

We can test these limits through three linked questions—asking whether the record pays for its upkeep, saves experiments after change, and makes later improvements easier.

### 1. Can knowledge accumulate faster than the cost of finding, using and maintaining it grows?

As cases accumulate, can successors make decisions of equal quality more cheaply with inherited rules, examples and checks than by reconstructing them from raw history? A validator can reject unregistered tags mechanically, whereas judging whether a note *deserves* a tag is softer: two borderline examples may spare a reviewer a hundred prior decisions, yet [delivering them](../agentic-systems/topics/memory.md) on every review taxes calls where neither applies. Any saving must survive [upkeep](../theory/maintenance-capacity-must-match-harmful-artifact-inflow.md), exceptions and human judgment.

### 2. Can accumulated theories enable diagnosis and adaptation that would otherwise require far more experience?

When a system shifts—as when the build gained included snippets—do retained explanations and addressable premises guide diagnosis and cut the new observations needed to adapt compared with raw history or bare patches alone? Because [a readable rationale need not be the faithful basis guiding a repair](../theory/revision-guided-by-rationale-needs-faithfulness-not-just-legibility.md), testing this requires separate counterfactual comparisons: withholding the explanation to check causal guidance, and measuring new outcomes against reconstruction from raw history, as developed in [what a learning system gains by retaining a theory](./what-does-a-learning-system-gain-by-retaining-a-theory.md).

### 3. Can the community improve its own ability to make further discoveries?

When the community revises its own search recipes, review criteria and diagnostic tools, do earlier improvements counterfactually make *later* improvements more productive? [Compounding is tested in later improvement episodes, not by the accepting metric](../theory/compounding-is-tested-in-later-improvement-not-by-the-accepting-metric.md). Suppose a tool flagging reversed edits passes its initial check by catching reversals. Testing compounding asks whether, when diagnosing and repairing a later flaw in the review procedure, that tool cuts human minutes to a verified repair compared with a frozen snapshot (testing *whether* it helped) and a one-line reminder (testing *whether* tooling beat a simple cue), backed by a causal trace and a sequence of episodes for sustained compounding. It also asks whether agents spot blind spots in their own tools—such as bad edits that authors quietly work around instead of undoing ([what would count as a better improver](../notes/what-would-count-as-a-better-improver.md)).

## Puzzles we have to solve before claiming results

**All three questions remain untested.** We are still doing conceptual groundwork to establish the right baselines and controls before running full experiments.

- **Upkeep and false alarms.** Every rule or diagnostic tool adds maintenance cost and can fail quietly. A silent report from a flawed check can reassure the community that a bad practice works, making a fault harder to notice than with no tool at all.
- **What the test itself supplies.** Any finite demonstration can be met by a system engineered to pass it. Planting a known defect tests reachability, not [discovery](../theory/known-target-discovery-benchmarks-show-reachability-not-discovery.md). Even in ordinary work, generating a good question among a thousand is different from choosing it for one afternoon of investigation ([how could we tell if language models lack a necessary capacity?](../notes/how-could-we-tell-if-language-models-lack-a-necessary-capacity.md)).
- **Hidden human steering and attribution.** In Commonplace today, the operator still initiates key reframings. While drafting this programme, review revisions accumulated 21 local repairs across [two notes on concept formation](../reference/case-studies/who-reconsidered-the-two-concept-formation-notes.md); the operator asked what job the first note should do, allowing whole arguments and their qualifications to be dropped. In a replay, two fresh sessions of the same model questioned source treatment, yet neither saw that tangling distinct questions across the two drafts was forcing each note to qualify claims belonging in the other—and even the neutral invitation supplied the occasion to reconsider.

That is why we track [which decisions move from people to agents](./bootstrapping-autonomous-selection-based-learning.md#the-bootstrap) separately from [whether later work improves](./testing-autonomous-selection-based-learning.md), and rely on [independent observations by the operator](../theory/removing-the-operator-can-hide-missed-problems.md) to expose problems the agents overlooked.

## When a stronger graduating class arrives

Now add one complication to the thought experiment: after years of building notations, indexes, theories and checks for daily amnesia, a new graduating class arrives one morning that can understand in an hour what took their predecessors a day.

Was the earlier work wasted?

Some of it erodes immediately, because [obsolescence tracks a note’s function rather than hitting the archive uniformly](../theory/model-upgrades-obsolete-notes-by-function-rather-than-uniformly.md). Checklists compensating for short reliable step-horizons, prose restating familiar general knowledge, and reminders whose principles the new model now activates reliably unprompted lose value on yesterday’s tasks—though confirming absorption requires withholding the reminder on representative work, since a model can recite a principle on request and still miss the occasion to use it.

Two parts of the inherited record are the strongest candidates to survive:

- **Authoritative local commitments, choices among incompatible competent methods, and unrecoverable history**—project decisions, empirical failure traces and constraints no general prior can derive.
- **Preserved search work**—hard-to-discover, cheap-to-verify [discriminating examples](../theory/discriminating-examples-may-outlast-principles-across-upgrades.md) and boundary cases. Even a stronger class works in bounded sessions over large search spaces; once a crisp failure case is written down, a stronger reader can verify it quickly and exploit it in new ways—testing a replacement theory against recorded boundary failures, or turning cases where shortening a definition broke downstream notes into a staleness check.

A separate question is whether the stronger class still needs external structure even if it discards yesterday’s files and writes new ones afresh. Because it finishes old work in an hour, deployments can assign larger, longer-horizon tasks until it hits its own capacity limits. [Scaling absorbs scaffolding at fixed task difficulty, not at the deployment frontier](../theory/scaling-absorbs-scaffolding-at-fixed-difficulty-not-at-the-frontier.md)—provided assigned work continues to stretch reliability or usable context, and at least one function remains cheaper, more inspectable or more governable outside the model. Fixed-offset tricks shrink as a share of capacity, whereas multiplicative ways of organizing work—decomposition, abstraction, indexing and shared vocabulary—may continue to amplify stronger classes unless internalized or overtaken by maintenance ([will stronger models dissolve off-weights improvements?](../theory/questions/will-stronger-models-dissolve-off-weights-improvements.md)).

Fixed-weight progress and cross-upgrade transfer can therefore come apart. Years of fixed-weight work might leave little a stronger class still needs; conversely, today’s community might leave a record it can barely exploit from which a stronger successor makes a discovery its predecessors could not afford. Separating these outcomes takes two comparisons: test what the same inherited record adds for *each* generation on comparable tasks (against raw history and no record), and test separately on each generation’s hardest assigned work what external checks or coordination add over the model and its standard runtime.

## Where to go next

- **Theory retention vs. fixes:** [What Does a Learning System Gain by Retaining a Theory Rather Than Just the Fix?](./what-does-a-learning-system-gain-by-retaining-a-theory.md) works through the build-failure case and counterfactual tests for diagnosis, separable premises and persistence.
- **Autonomy and experiments:** [Bootstrapping an Autonomous Improvement Loop in Commonplace](./bootstrapping-autonomous-selection-based-learning.md) tracks operator-held decisions; [Testing Whether an Agent Can Improve Its Own Methods](./testing-autonomous-selection-based-learning.md) separates improvement from autonomy in a first experiment.
- **Underlying theory:** Start with [reflective system](../theory/definitions/reflective-system.md), [revising a retained theory under structured shifts](../theory/revising-retained-theory-should-take-fewer-samples-than-reconstruction.md), [compounding in later improvement](../theory/compounding-is-tested-in-later-improvement-not-by-the-accepting-metric.md) and [will stronger models dissolve off-weights improvements?](../theory/questions/will-stronger-models-dissolve-off-weights-improvements.md).
