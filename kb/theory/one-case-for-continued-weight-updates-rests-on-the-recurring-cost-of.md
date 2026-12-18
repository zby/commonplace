---
description: "Separates concept formation, recognition, and application to derive a recurring use-time cost case for weight updates, states a refutable conjecture on localized workarounds, and leaves concept formation open."
type: types/note.md
brief: one-case-for-continued-weight-updates-rests-on-the-recurring-cost-of.brief.md
traits: [title-as-claim, has-comparison, has-external-sources]
tags: [continual-learning, learning-theory, context-engineering, artifact-analysis]
---

# One case for continued weight updates rests on the recurring cost of using retained experience

One case for continued weight updates rests on the recurring per-decision cost of making retained experience influence later actions. This note derives that cost case conditionally from existing claims about semantic-work placement, retrieval delivery, bounded model context, and codified checks. It fails if one of those premises fails or a step does not follow; by itself it reports and predicts no measurement. It raises two open empirical questions stated below — including a refutable conjecture on whether [localized forms](./definitions/representational-form.md#applying-the-labels) (natural-language and formal-symbolic artifacts) can bound those costs at acceptable upkeep, and the separate open question of whether fixed-weight systems can originate new concepts.

A learner faces three distinct problems with any new concept:

1. **Formation** — discovering a useful new representation or distinction.
2. **Recognition** — identifying when that representation applies to a current decision.
3. **Application** — using it to shape the decision within the available computation.

Learning names a retained change from experience that alters later behavior; whether that change produces improvement is evaluated separately. Javed and Sutton argue that for many problems a bounded agent benefits from continual adaptation: "if the agent does not have the resources to learn and retain everything important about the world simultaneously, it can learn aspects that are important for decision-making at the current time and discard them when they are no longer useful by learning continually." ([Javed and Sutton](../sources/big-world-hypothesis.ingest.md), verbatim) When successive decisions draw on related knowledge and what matters shifts over time, tracking current aspects can help a bounded agent. That argument leaves the location of the retained updates open.

In an interview, Sutton and Javed accept that context can be part of system state while arguing that weights must continue to change: "So context can be in the state, too. It could be both, but you still need to be able to update the weights." ([Sutton and Javed](../sources/sutton-javed-why-ai-models-stop-learning.ingest.md), verbatim) Their primary argument targets **formation**: "Well, so think of all the structuring and generation of new concepts that went into creating the large language models. All that is the weight learning. And you want to be able to continue doing that." ([Sutton and Javed](../sources/sutton-javed-why-ai-models-stop-learning.ingest.md), verbatim)

Separating formation from recognition and application isolates a second, independent case for weight updates. Even after a concept has already been formed and retained, making it influence later decisions imposes recurring use-time costs that fall differently across arrangements. That cost argument governs recognition and application; it does not reach formation.

## Form and delivery vary independently

[Representational form](./definitions/representational-form.md) classifies how a consumer uses an operative part on its consumption path: combining numerical parameters without a stated rule for the distinction (`distributed-parametric`), interpreting a stated claim or instruction (`natural-language`), or mechanically executing a stated rule (`formal-symbolic`). Form does not by itself determine the delivery channel — one component of [behavioral authority](./definitions/behavioral-authority.md) — through which retained experience reaches a decision.

Two use-time properties vary independently across arrangements: whether influence depends on discretionary retrieval or invocation, and whether use consumes the model's context window.

| Arrangement (form and delivery) | Needs discretionary retrieval? | Consumes model context? |
|---|---|---|
| Updated model weights (`distributed-parametric` forward pass) | No | None, or a compact cue |
| Always-loaded instructions (`natural-language` mandatory prompt) | No | Yes |
| Retrieved notes (`natural-language` via discretionary discovery) | Yes | Yes |
| Always-run automated checks (`formal-symbolic` mandatory validator) | No | No, for the check itself |

Being included or executed on every applicable call is not unique to updated model weights. Always-loaded instructions and always-run automated checks share that property. The recurring use-time cost case for weight updates is strongest against **retrieved notes**, which bear both costs.

Localized arrangements can remove either cost or both, each under specific conditions. Always-loaded instructions remove discretionary lookup by taxing every call's context. Pushing notes automatically when a rule matches ([rule-based context selection needs a pre-existing signal](./rule-based-context-selection-needs-a-pre-existing-signal.md)) removes discretionary lookup only where a pre-existing feature already distinguishes the occasion, while still consuming context. An on-demand symbolic script or tool avoids model context for its own execution while still depending on discretionary invocation. Always-run automated checks remove both for the check itself, though routing a failure diagnostic back to a model for repair re-enters context ([the readable-artifact loop](./readable-artifact-loop-is-the-tractable-unit-for-continual-learning.md)).

## Deriving the recognition and application costs

Because [semantic work can be relocated but not eliminated](./semantic-work-can-be-relocated-but-not-eliminated.md), a meaning-dependent judgment about when prior experience applies or what it requires cannot disappear at the point of use. Any arrangement pays for that judgment at use-time, amortizes it upstream in time, or offloads it from the consuming call's context. Tracing where the four arrangements place that work exposes two recurring pressures on fixed-weight systems and the boundary on checks.

### Recognition without a lookup trigger

With retrieved notes, relevance-based discovery is best-effort rather than enumerated over declared inputs. A search miss blocks that discovery route, and [a retained lesson that no available path surfaces remains inert for that task](./a-retrieval-miss-is-a-local-reflective-path-failure.md). An agent using retrieved notes can miss that past experience matters even when an accurate archive exists, because nothing in the live task triggers a lookup ([promotion selects for unreliable activation](./promotion-selects-for-unreliable-activation-and-the-regress-ends-only.md)). Localized forms can pay part of recognition upstream by [naming a shared structure so later cases match against the name](./recognition-not-linking-is-the-hard-problem-in-knowledge-systems.md) (that note uses "recognition" in a wider sense that includes discovering shared structure, which this note places under formation). The saving holds only when the name carries usable membership criteria and the structure recurs, and the current case and named criteria must still meet in one evaluation.

Updated model weights relocate part of recognition upstream into parameters so live task cues can activate a trained disposition without a separate lookup step. Training content into weights still does not guarantee recognition, since [knowledge stored in weights can fail to activate unprompted](./knowledge-storage-does-not-imply-contextual-activation.md). Removing the separate lookup step removes one failure point and its routing tokens; it does not establish that a trained disposition fails to activate less often than retrieval misses, which remains an empirical comparison.

### Application and compositional depth under bounded context

Always-loaded instructions avoid lookup misses by paying in the model's context window on every call. Under [context engineering](./definitions/context-engineering.md) — designing routing, loading, scoping, and maintenance around bounded calls — [per-window feasibility is the binding constraint](./context-efficiency-is-the-central-design-concern-in-agent-systems.md), and [soft degradation can bind before the hard token cap](./soft-degradation-often-binds-before-the-hard-cap-when-evidence-fits.md) through volume, interference, and compositional complexity. Always-loaded instructions therefore cannot absorb an open-ended stream of lessons without evicting or compressing earlier ones, and the usable ceiling can arrive before the token limit. Parameters have finite capacity too, as Javed and Sutton's premise notes; the difference derived here is the recurring per-call context cost of what is currently retained, not unbounded storage.

Compositional depth increases that single-call load under a specific condition. Suppose a third post-training concept rests on two earlier ones, and a single call must interpret all three together on live inputs. If continual updates integrate the two lower layers into weights as coherently as pretraining integrates a conventional method, later calls need at most [a compact cue](./a-compact-cue-can-activate-a-methodology-already-in-model-weights.md) (which triggers a learned reconstruction rather than an exact specification; no linked note establishes that post-deployment weight updates achieve that fidelity). Under fixed weights, if those prerequisites remain natural-language rules interpreted in the same call — rather than being compressed into a self-standing abstraction, applied upstream to already-known inputs with a shorter result inserted ([frontloading](./frontloading-spares-execution-context.md)), split across separate calls at higher total compute, or executed in code — that call must load the prerequisite definitions together. Single-call input then grows with conceptual depth.

### What always-run automated checks remove and where they stop

[Codification](./definitions/codification.md) rewrites an interpreted decision as `formal-symbolic` rules that a mechanical consumer applies. Once wired into validation or execution over declared inputs, [an accumulated check runs against every candidate in its scope whether or not anything remembered to look](./oracle-accumulation-improves-the-selection-environment.md). For the predicate it enforces, an always-run automated check removes discretionary retrieval and consumes no model context during its own execution.

Two limits from that oracle-accumulation analysis prevent always-run automated checks from closing the entire cost case:

- **Partial formalizability.** The check channel exists only where failures can be partially formalized. At the soft end — judgment calls, taste, and research selection — failures yield lessons rather than checks.
- **Non-free accumulation.** Retaining checks imposes authoring, execution, triage, and maintenance costs, and an inaccurate check on an exhaustive channel enforces a false floor across its whole scope.

## Separating the cost division from the questions and conjectures it generates

The three-problem division and delivery table locate where use-time costs fall. To prevent that accounting from accommodating every outcome, separate the test of whether an observed gap is a cost case from the two open questions it raises.

**What counts against the cost reading itself.** Compare task quality between a system with updated model weights and a fixed-weight system on matched tasks before and after supplying the relevant concepts directly in context, with no binding token-cost or latency cap. Verify independently that context load is not binding — for example, the fixed-weight system applies each supplied concept accurately in isolation and its quality does not change when distractors are trimmed or the supplied text is reordered. Load-dependent degradation belongs to the context-budget cost case. If the task-quality gap remains unchanged under verified, ample context and direct delivery, missed retrieval and context load do not explain that gap; a gap that shrinks without vanishing shows at most a partial cost contribution, leaving load-independent application limits (this note's addition) or representations formed during weight training.

**Two open empirical questions, kept distinct:**

1. *Can arrangements in localized forms keep recognition and application costs bounded as retained experience grows?* One refutable conjecture is that, over a declared task stream and store-growth range, combining external triggers, periodic abstraction compression that replaces lower-layer definitions, and selective codification keeps task quality above a declared floor and keeps retrieval-miss rates and per-call prerequisite tokens below declared ceilings, at an upkeep cost below the avoided miss and context cost. Reproducibly violating the quality, miss-rate, or token bound on recurring tasks — or paying upkeep above the use-time saving — counts against *that localized workaround strategy*; either failure is consistent with the recurring-cost case for weight updates. Conversely, if a localized arrangement matches the weight-updated system's task quality at equal or lower use-time cost on that stream, the recurring-cost case gives no reason to prefer weight updates there (comparing upstream update and validation costs belongs to lifecycle cost in `## Scope`).
2. *Can a system with fixed weights keep forming the new concepts it needs?* Suppose delivery were infallible and costless, and usable context unlimited and free of degradation. The recurring-cost argument for weight updates would have nothing left to explain, while Sutton and Javed's main claim — that forming new concepts requires weight updates — would remain open: whether work over localized artifacts around fixed weights can originate needed new abstractions or hits a formation ceiling.

## Scope

- **Use-time cost, not net lifecycle cost.** This derivation isolates recurring per-decision delivery and context cost after an update exists. Net advantage over a task stream also counts producing and validating updates: updated model weights spare per-call prompt tokens while risking broad behavioral shifts that require expensive regression probing across unrelated tasks ([the readable-artifact loop](./readable-artifact-loop-is-the-tractable-unit-for-continual-learning.md)).
- **Reusable competence, not authority, independence, or single-episode state.** The cost case concerns reusable concepts, skills, and dispositions. It gives no reason to move three things into weights: records whose role depends on institutional authority ([reproducing content alone does not transfer authority](./parametric-reproduction-cannot-replace-an-authoritative-record.md)), [checks and permission boundaries whose value depends on independence from the model](./why-a-harness-function-is-external-predicts-its-fate-across-upgrades.md), and single-episode working state that no later task reuses.
- **Conditional on effective weight updates.** The updated-weights row assumes an update procedure that integrates new experience into parameters without catastrophic forgetting or failed cue generalization. Whether continual weight-update algorithms achieve that at foundation-model scale is a separate empirical question.

---

Relevant Notes:

- [Semantic work can be relocated but not eliminated](./semantic-work-can-be-relocated-but-not-eliminated.md) — grounds: supplies the relocation premise that judgments appearing free at use-time were amortized upstream in time or offloaded from scarce context
- [Oracle accumulation improves selection for later candidates in its maintained domain](./oracle-accumulation-improves-the-selection-environment.md) — grounds: separates best-effort lesson retrieval from exhaustive check enforcement and bounds checks by partial formalizability and corpus upkeep
- [Rule-based context selection needs a pre-existing signal](./rule-based-context-selection-needs-a-pre-existing-signal.md) — grounds: bounds automatic note push to occasions that a codified feature already distinguishes
- [Promotion selects for unreliable activation, and the regress ends only at an external trigger](./promotion-selects-for-unreliable-activation-and-the-regress-ends-only.md) — extends: carries the activation-rooting comparison across trained dispositions, always-loaded slots, retrieval, and rule-ready triggers into a use-time cost case for weight updates
- [Context efficiency is the central design concern in agent systems](./context-efficiency-is-the-central-design-concern-in-agent-systems.md) — grounds: establishes per-window feasibility as the binding scarcity that limits always-loaded instructions and simultaneously loaded prerequisites
- [Soft degradation can bind before the hard cap even when required evidence fits](./soft-degradation-often-binds-before-the-hard-cap-when-evidence-fits.md) — mechanism: explains how volume, interference, and compositional complexity can degrade in-context application before the token limit
- [Treat continual learning as representational-form coevolution](./treat-continual-learning-as-representational-form-coevolution.md) — extends: isolates the recurring recognition-and-application cost pressure that bears on allocation across parametric, natural-language, and symbolic loops
- [The Bitter Lesson applies compute to design rather than intellectual execution](./the-bitter-lesson-applies-compute-to-design-not-execution.md) — extends: separates the recurring delivery and context cost of localized artifacts from the open concept-formation objection noted in its scope
- [The deployed system, not the model alone, is the unit of learning](./the-deployed-system-not-the-model-is-the-unit-of-learning.md) — extends: specifies when internalizing reusable competence in weights lowers per-decision delivery cost inside a whole-system learning boundary
- [Explicit retention provides direct targets for selective revision](./only-explicit-retention-is-durable-writable-and-addressable.md) — contrasts: sets explicit artifacts' selective editability against the recurring retrieval and context costs of bringing them to bear
- [Representational form](./definitions/representational-form.md) — defined-in: defines distributed-parametric and localized forms on the consumption path, distinct from delivery channel
- [Codification](./definitions/codification.md) — defined-in: defines rewriting an interpreted decision as formal-symbolic rules for mechanical execution
