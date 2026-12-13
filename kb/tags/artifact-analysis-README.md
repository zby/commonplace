---
description: "How retained state shapes later behavior: classify its storage, form, lineage and authority to decide what to inspect, regenerate or replace."
type: types/tag-readme.md
---

# Artifact analysis

What did the system keep, and how can it change what happens next? Use this tag for definitions, tests or design consequences of [artifact analysis](../theory/axes-of-artifact-analysis.md) or one of its fields: storage, form, lineage or authority. A field distinction must change a design or maintenance conclusion. Merely filling in the record doesn't qualify.

Writing or checking documents alone belongs under document-system. Use both tags when both tests hold. This is a child of learning-theory; keep both child and parent tags.

## What should I classify?

A [retained artifact](../theory/definitions/retained-artifact.md) can affect later behavior. For each [operative part](../theory/definitions/operative-part.md) that makes a difference, ask:

- [Storage substrate](../theory/definitions/storage-substrate.md) — where does it persist?
- [Representational form](../theory/definitions/representational-form.md) — which distinctions does it express and how does the consumer apply them?
- [Lineage](../theory/definitions/lineage.md) — which source changes invalidate it?
- [Behavioral authority](../theory/definitions/behavioral-authority.md) — who uses it, through which channel, with what force?

Use the record to [review cost, security and owner control](../theory/the-four-field-record-exposes-an-efficiency-security-and-sovereignty.md), including who can roll back a change. For a KB, [classify regions separately](../theory/artifact-classification-separates-content-kind-lineage-and-authority.md) from the document's writing contract.

## Does it advise or direct action?

- One file can be a [knowledge artifact](../theory/definitions/knowledge-artifact.md) when consulted as evidence and a [system-definition artifact](../theory/definitions/system-definition-artifact.md) when it routes or validates work.
- [Knowledge admission](../reference/definitions/knowledge-admission-criterion.md) — what does the claim answer to, and what would trigger correction?
- [Action models](../theory/an-action-model-matters-only-through-its-consumption-path.md) — does the agent consult one to choose an action or act directly?
- [Playbooks](../theory/system-definition-artifacts-are-crystallized-reasoning-under-context.md) — which rules save reasoning and which still bind with unlimited context?
- [Unauthorized promotion](../theory/a-consumption-channel-delivers-force-without-the-history-that.md) — did anyone authorize this version as instruction? Even with [the same consumer, channel and force](../theory/evidence/consumer-channel-and-force-can-stay-fixed-while-the-governed-use.md), the trigger or affected group can change.
- [Six Commonplace paths](../reports/retained/six-commonplace-paths-establish-broad-addressability-not-completeness.md) — what reviewers could find and revise, without claiming complete coverage.

## What counts as correct execution?

- [Code in a prompt or a runtime](../theory/code-complements-weight-prompt-with-symbolic-operations.md) — who executes it, regardless of who wrote it?
- [Map design choices](../theory/first-principles-analysis-maps-design-space-before-selection.md) — adopting a model as the standard versus adding a validator.
- [Implementations](../theory/implementations-do-not-establish-shared-semantics.md) can be modeled without proving agreement. The [governing reference](../theory/a-governing-reference-fixes-conformance-not-notation.md) decides which differences count as errors.
- [English as prediction](../theory/english-can-approximate-a-model-defined-prompt-language.md) — how well do prompt clauses describe what the adopted model does?

## Can I check or change just one part?

- [Reusable checks](../theory/verification-needs-a-typed-target-before-it-needs-an-oracle.md) need a target class. [Publication rules](../theory/rules-can-support-questions-we-have-not-yet-thought-to-ask.md) show how to design for questions not yet known.
- [Decomposition-based answerability](../theory/definitions/decomposition-based-answerability.md) — can the parts settle a specific question within budget, exactly or with bounded exceptions?
- [Opacity despite full source](../theory/symbolic-specification-does-not-guarantee-affordable-inspection.md) — why explicit rules can be too costly to check.
- [What justifies skipping the rest?](../theory/an-inspector-reading-less-than-an-artifact-needs-non-reading-warrant.md) See also a [conjecture about local reading](../theory/pre-inspection-dependency-structure-predicts-accurate-local-reading.md): when do interface summaries suffice?
- [Model probes](../theory/probe-decodability-does-not-establish-a-causal-part-in-weights.md) — detecting a concept versus showing causal influence. [Safe repair](../theory/locating-an-intervention-point-does-not-establish-safe-repair.md) asks what else an edit must preserve.
- [Explicit retention](../theory/only-explicit-retention-is-durable-writable-and-addressable.md) — what a named edit target buys you.

## Which copy should I fix?

- [Commitment or derivation?](../theory/commitment-not-derivation-creates-new-ground-truth.md) Recompute a copy; supersede a decision the source left open.
- [Reconstructing docs from code](../theory/documentation-generates-the-system-rather-than-describing-it.md) tests for missing information, not which governs. [Seven documentation cases](../theory/evidence/seven-documentation-cases-left-routing-and-synthesis.md) — why navigation and synthesis survived cuts.
- [Stale self-description](../theory/stale-self-description-conceals-its-own-staleness.md) — the checker trusts the outdated account.
- [Generate facts beside their uses?](../theory/local-materialization-should-outperform-distant-declarations.md) An untested prediction. [Compiled views](../notes/checklist-for-agentic-memory-systems.md#keep-compiled-views-aligned) need drift checks.
- [When does a database become canonical?](../theory/files-defer-centralized-schema-commitment-until-invariants-stabilize.md) A shared schema isn't enough. [Many-to-many records](../theory/many-to-many-edge-state-is-where-files-yield-to-a-database.md) need a complete key, not necessarily a database.

## What should survive replacement or a new task?

- [Old decisions versus refuted beliefs](../theory/superseded-choices-are-retained-superseded-beliefs-are-not.md) — when history needs a witness.
- [Regenerated software](../theory/regenerable-software-splits-continuity-across-durable-carriers.md) — preserving behavior, rationale and historical evidence separately.
- [Model recall](../theory/parametric-reproduction-cannot-replace-an-authoritative-record.md) — reciting a record doesn't transfer its authority.
- [Schedulers](../theory/orchestration-strategies-and-run-state-have-opposite-persistence.md) — reuse strategies across tasks, not run state. [RLM variants, Tendril and llm-do](../theory/rlm-tendril-and-llm-do-place-symbolic-work-at-different-persistence.md) separate language restrictions from persistence.
- [Memory design](../theory/memory-design-adds-operational-axes-to-artifact-analysis.md) adds capture and activation policies. [Adaptation taxonomies](../theory/adaptation-taxonomies-by-optimization-locus-omit-artifact-governance.md) can omit governance.
- [The bitter lesson](../theory/the-bitter-lesson-selects-production-methods-not-representational.md) — learning doesn't dictate form. [Coevolution](../theory/treat-continual-learning-as-representational-form-coevolution.md) links updates to weights, prose and code.

## Related Tags

- [Learning theory](./learning-theory-README.md) — parent: learning, verification and improvement.
- [Document system](./document-system-README.md) — writing and checking KB documents.
