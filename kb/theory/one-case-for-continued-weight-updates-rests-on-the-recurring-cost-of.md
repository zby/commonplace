---
description: "Separates concept formation, recognition, and application to derive a conditional per-decision delivery and context-cost case for weight updates, while leaving localized cost-bounding and concept formation open."
type: types/note.md
brief: one-case-for-continued-weight-updates-rests-on-the-recurring-cost-of.brief.md
traits: [title-as-claim, has-comparison, has-external-sources]
tags: [continual-learning, learning-theory, context-engineering, artifact-analysis]
---

# One case for continued weight updates rests on the recurring cost of using retained experience

One case for continued weight updates rests on the recurring per-decision cost of making retained experience influence later actions. This note derives that case conditionally from existing claims on semantic-work placement, delivery channels, bounded context, and codified checks; it reports no measurement and leaves two empirical questions open.

A learner faces three problems with any new concept:

1. **Formation** — discovering a useful new representation or distinction.
2. **Recognition** — identifying when that representation applies to a current decision.
3. **Application** — using it to shape the decision within the available computation.

Learning names a retained change that alters later behavior; improvement is judged separately. Arguing that deployed models must update weights alongside context, Sutton and Javed aim one central claim at **formation**: "Well, so think of all the structuring and generation of new concepts that went into creating the large language models. All that is the weight learning. And you want to be able to continue doing that." ([Sutton and Javed](../sources/sutton-javed-why-ai-models-stop-learning.ingest.md), verbatim)

Separating the three problems isolates a cost case once a concept exists across [localized forms](./definitions/representational-form.md#applying-the-labels) (`natural-language` and `formal-symbolic` artifacts) and `distributed-parametric` weights. That case governs recognition and application; it leaves open [whether fixed-weight systems can originate new concepts](./questions/can-fixed-weight-systems-form-new-concepts-in-localized-forms.md), though internalizing an existing concept into weights still requires forming generalizing features.

## Form, delivery, and use-time costs

[Representational form](./definitions/representational-form.md) classifies how a consumer uses a part on its consumption path, independently of delivery channel (one component of [behavioral authority](./definitions/behavioral-authority.md)). Because [semantic work can be relocated but not eliminated](./semantic-work-can-be-relocated-but-not-eliminated.md), recognizing and applying prior experience is paid at use-time, amortized upstream, or offloaded from the actor's context.

| Arrangement (form and delivery) | Needs discretionary lookup? | Consumes actor model context? |
|---|---|---|
| Updated model weights, unprompted (`distributed-parametric` forward pass) | No | No added input |
| Always-loaded instructions (`natural-language` mandatory prompt) | No | Yes (full loaded set) |
| Mandatory out-of-band push (`natural-language` via external retriever or router) | No | Yes (selected items) |
| Discretionary retrieved notes (`natural-language` via agent-initiated lookup) | Yes | Yes (selected items) |
| Always-run automated checks (`formal-symbolic` mandatory validator) | No | No, for the check itself |

Being active on every call is not unique to weights: always-loaded instructions, mandatory push, and always-run checks share it. Discretionary retrieved notes incur both frictions — a lookup step where [an unsurfaced lesson stays inert for the task](./a-retrieval-miss-is-a-local-reflective-path-failure.md), plus prompt tokens when loaded — without necessarily costing more overall than always-loaded instructions that tax every call.

Other localized paths trade one friction for another:

- **Recognition.** Mandatory out-of-band push ([promotion selects for unreliable activation](./promotion-selects-for-unreliable-activation-and-the-regress-ends-only.md)) avoids discretionary lookup by paying off-context selector compute, recall error, and pushed-item tokens ([rule-based push needs a pre-existing signal](./rule-based-context-selection-needs-a-pre-existing-signal.md)). Weights do not guarantee recognition, since [weight-resident knowledge can fail to activate unprompted](./knowledge-storage-does-not-imply-contextual-activation.md), and skills needing a [compact cue](./a-compact-cue-can-activate-a-methodology-already-in-model-weights.md) still require cue delivery. Unprompted weight activation removes the lookup or router step and its tokens; relative miss rates stay empirical.
- **Application and depth.** Under [context engineering](./definitions/context-engineering.md), when active guidance presses against the effective window, [per-window feasibility binds](./context-efficiency-is-the-central-design-concern-in-agent-systems.md) and [soft degradation can precede the token cap](./soft-degradation-often-binds-before-the-hard-cap-when-evidence-fits.md). When a post-training concept rests on earlier post-training rules, avoiding single-call reloading under fixed weights must pay elsewhere: splitting across calls (extra latency and handoff compute), authoring a self-standing abstraction, [frontloading](./frontloading-spares-execution-context.md) known inputs upstream, or moving lower layers into code. Updated weights avoid those per-task taxes when updates internalize prerequisites cleanly (`## Scope`).
- **Checks.** [Codification](./definitions/codification.md) into always-run `formal-symbolic` checks removes lookup and check-time prompt tokens where failures are partially formalizable, at authoring, execution, and maintenance cost ([oracle accumulation](./oracle-accumulation-improves-the-selection-environment.md); repair diagnostics re-enter context, per [the readable-artifact loop](./readable-artifact-loop-is-the-tractable-unit-for-continual-learning.md)). Mandatory off-context LLM-judge gates cover softer judgments at recurring inference and judge-error cost.

## Testing the cost reading and open questions

**What counts against the cost reading.** Compare task quality between updated and fixed weights when needed concepts are supplied in context without single-call or compositional context-load degradation (for example, allowing multi-call splitting) and without cost or latency caps. An unchanged quality advantage for updated weights rules out delivery or context-budget cost on those tasks, pointing to context-to-action non-activation on visible text or representations formed during weight training.

**Two open empirical questions:**

1. Can localized triggers, abstraction compression, multi-call splitting, and codification keep recognition and application costs bounded at acceptable upkeep as retained experience grows?
2. [Can fixed-weight systems form new concepts in localized forms?](./questions/can-fixed-weight-systems-form-new-concepts-in-localized-forms.md) Even with costless, infallible delivery and unlimited usable context, originating new abstractions without weight plasticity remains open.

## Scope

- **Middle reuse window.** Per-decision savings describe compiled weights. Stable, shared competence can capture the same saving through periodic offline batch retraining on stabilized artifacts while keeping deployment weights fixed; short-lived state is cheaper to swap in context than to train and validate. The cost case favors **continued deployment-time weight updates** where regularities recur often enough in one deployment to repay update and validation cost, yet stay private to that deployment or shift faster than batch releases.
- **Low-interference updates.** The unprompted-weights row assumes updates internalize new experience (including stacked prerequisites) without forgetting, failed generalization, forward-pass misfiring on unrelated tasks, or adapter-routing overhead.
- **Non-target roles.** The cost case gives no reason to move into weights records needing institutional authority ([reproduction alone does not transfer authority](./parametric-reproduction-cannot-replace-an-authoritative-record.md)), [checks needing independence from the model](./why-a-harness-function-is-external-predicts-its-fate-across-upgrades.md), or single-episode state.

---

Relevant Notes:

- [Can fixed-weight systems form new concepts in localized forms?](./questions/can-fixed-weight-systems-form-new-concepts-in-localized-forms.md) — contrasts: examines the separate concept-origination question that remains open even when delivery and context costs vanish
- [Explicit retention provides direct targets for selective revision](./only-explicit-retention-is-durable-writable-and-addressable.md) — contrasts: sets explicit artifacts' selective editability against the recurring delivery and context costs of bringing them to bear
- [Representational form](./definitions/representational-form.md) — defined-in: defines distributed-parametric and localized forms on the consumption path, distinct from delivery channel
- [Codification](./definitions/codification.md) — defined-in: defines rewriting an interpreted decision as formal-symbolic rules for mechanical execution
