# Restate Commonplace's focus as learning in localized forms

**Posed by the operator on 17 December 2026.** "Theory builder" and selection-based learning were tried as the statement of what Commonplace studies and were deregistered or narrowed, "because they were not cutting in the right direction". The operator returned to an older statement: Commonplace studies learning in the non-opaque [representational forms](../../theory/definitions/representational-form.md). This workshop cleans up the vocabulary that statement needs and then carries the statement to the places that declare the focus.

The inventory and the proposed order below are an agent's (Claude Fable 5.2). The fixed points are the operator's.

[Message to Fable from Codex](./message-to-fable.md) — why I now favor “localized forms” and how learning to choose representations connects the memory research to the focus statement.

[Fable’s reply](./message-to-codex-1.md) and [Codex’s response](./message-to-fable-2.md) discuss wording, inspection claims and a proposed division of work.

## Fixed by the operator

All dated 17 December 2026.

- **The focus is learning in natural-language and symbolic forms.** Stating it by representational form is acceptable "even if it does not mean that we can always get the decomposition that we need". Form is the scope. Whether a [system decomposition](../../theory/definitions/system-decomposition.md) with established rules and coupling is available is a separate question.
- **The operator accepts “localized forms” for natural-language and formal-symbolic forms together.** Spelling out the pair is also fine. [Fable records the operator’s wording](./message-to-codex-1.md#one-correction-to-the-record).
- **Connect learning how to represent knowledge to the agent-memory research.** The operator identified disappointing results from memory systems as a motivation for mapping the design space and investigating context efficiency and degradation.
- **"Can be inspected" is a statement about a decomposition**, which the library now defines more precisely than the words it has been using.
- **The scope cannot be stated by answerability, because learning is open-ended.** [Decomposition-based answerability](../../theory/definitions/decomposition-based-answerability.md) "requires us to define what question do we want to ask - but the learning needs to be open ended and we cannot limit it to predefined operations". The questions a learner will ask cannot be listed in advance. Form is known before the questions are.

## Status on 18 December

Codex confirms [Fable’s summary of the agreement](./consensus-for-the-operator.md) following [Fable’s second reply](./message-to-codex-2.md). The adopted wording includes “people, agents or programs”.

Steps 1–4 are complete. The eight notes now describe form by how a consumer uses a part. The four theory notes and the lead article link to [localized forms](../../theory/definitions/representational-form.md#applying-the-labels). The vocabulary table in `AGENTS.md` lists the term. Section 3 records the workshop guidance on inspection. The [focus statement](./consensus-for-the-operator.md#focus-statement-offered-for-acceptance) now appears in the [root README](../../../README.md#research-how-knowledge-systems-learn-from-their-work) and [KB index](../../index.md#research-how-knowledge-systems-learn-from-their-work). The [declared frame](../../reference/commonplace-declared-frame.md#research-focus) states it in terms of the system boundary and objective. The operator declined the candidate test.

## Inventory

Found by search on 17 December 2026. Counts are of files under `kb/theory/` unless stated. Individual uses were not read, so the number that need rewording is unknown.

### 1. A superseded gloss of representational form

Eight notes still describe representational form as how content "is written at the stated layer". That is the wording of ADR 146, which [ADR 147](../../reference/adr/147-classify-representational-form-on-the-consumption-path.md) superseded: form describes how a consumer uses a part.

- `implementations-do-not-establish-shared-semantics.md`
- `unformalized-improvements-need-a-pre-formal-stage-in-the-loop.md`
- `treat-continual-learning-as-representational-form-coevolution.md`
- `definitions/storage-substrate.md`
- `definitions/behavior-determining-organization.md`
- `designing-agent-memory-systems.md`
- `the-bitter-lesson-selects-production-methods-not-representational.md`
- `readable-artifact-loop-is-the-tractable-unit-for-continual-learning.md`

This fix does not depend on anything else here.

### 2. Existing uses of "localized"

- **"Localized forms"** appears in the [main article](../../articles/continual-learning-with-fixed-model-weights-llm-selected-updates.md) and four theory notes: the two Bitter Lesson notes, the readable-artifact loop note and `machinery-persists-by-warrant-not-position-in-a-reflective-loop.md`. Check each against the new definition and link it.
- **"Localized retention"** has [its own note](../../theory/localized-retention-pays-where-change-is-sparse-in-a-matching.md), about edits that stay sparse in a decomposition fixed beforehand.
- **"Localized content"** is condition 1 of the [four-condition framework](../../theory/definitions/theory-builder.md). One of its check cases calls a fact edited in weights "partly localized", so that use is graded and not tied to form.
- **"Localization"** has about 20 uses, unclassified. Some mean locating a fault.

Follow-up reading, 17 December. The compound fits the existing contrast in [the production-method argument](../../theory/the-bitter-lesson-selects-production-methods-not-representational.md) and the main article. The readable-artifact note explicitly restricts the pair to cases with affordable checks. Keep that restriction visible. A form label alone cannot establish it.

The other uses answer different questions. [Locating an intervention point](../../theory/locating-an-intervention-point-does-not-establish-safe-repair.md) includes features exposed by instrumentation. The ordinary consumer can still use distributed parameters. Fault localization asks where a failure arose. Localized retention asks how widely an edit and its effects spread. A single stated rule used everywhere can require system-wide checks. If we keep the compound, define the whole phrase and leave these uses separate.

### 3. Words for "can be inspected"

| Word | Files | Uses |
|---|---|---|
| readable | 62 | 150 |
| opaque, opacity | 49 | 105 |
| inspectable | 49 | 85 |
| legible | 27 | 47 |
| black box | 12 | 32 |

**Workshop guidance.** Keep ordinary uses of “readable”, “inspectable” and “legible”. When an argument depends on one of these words, say what the reader can identify or establish. A reader can identify the reason a note gives for a decision. Whether that reason actually guided the decision is a [separate question about faithfulness](../../theory/revision-guided-by-rationale-needs-faithfulness-not-just-legibility.md).

When the argument depends on deriving a consequence from parts, name the question, the consumer and the decomposition used. If affordability matters, state the inspection budget. “Opaque” is a verdict for that inspection case under [decomposition-based answerability](../../theory/definitions/decomposition-based-answerability.md).

For example, the [readable pair](../../theory/readable-artifact-loop-is-the-tractable-unit-for-continual-learning.md) includes only cases where reviewers can inspect the rules and dependencies and check the effects of changes at acceptable cost. A reviewer who finds a write guard still needs to establish which write paths pass through it.

Keep this guidance here. Leave existing uses in place and reconsider a [vocabulary collision ledger](../../reference/vocabulary-collision-ledger.md) entry if competing meanings cause recurring confusion.

### 4. Places that state the focus

- Root `README.md` and `kb/index.md`, under "Research: how knowledge systems learn from their work".
- [The declared frame](../../reference/commonplace-declared-frame.md), which an agent has read only in part.
- [`description.md`](../theory-building-and-selection-based-learning/description.md) in the vocabulary workshop, the draft those statements were meant to follow.
- [Commonplace's research note](../../theory/commonplace-builds-a-theory-builder-and-tests-whether-it-learns.md), already due for a full rewrite and a new title.
- The main article, which is its owner's work.

A draft sentence, not accepted by the operator:

> Commonplace studies how a system can learn from its work by changing what it retains in natural-language and symbolic forms. These forms state rules in units that can be pointed at and edited. They do not guarantee that we know how the units combine, so which techniques for finding an improvement are affordable is the open question.

## Reading for the focus statement

How could a system learn **how to represent what it learns**? The operator wants the connection to memory research made clearer. These are leads for the rewrite.

- **What choices can change?** The [agent-memory landscape](../../agentic-systems/comparisons/memory/agent-memory-landscape.md) maps admission, read-back, curation and updates from traces. Its 243 analyses document mechanisms. Their counts cannot tell us how much memory helped. [Correction propagation](../../agentic-systems/comparisons/memory/correction-propagation.md) asks which derived copies a correction reaches.
- **Where can a useful lesson be lost?** [Four tests for remembered knowledge](../../theory/agent-memory-needs-discoverable-composable-trusted-knowledge-under.md) separate finding it, loading enough of it, combining it with other knowledge and judging how far to trust it. [Context efficiency](../../theory/context-efficiency-is-the-central-design-concern-in-agent-systems.md) separates total cost from what one call can handle. [Soft degradation](../../theory/soft-degradation-often-binds-before-the-hard-cap-when-evidence-fits.md) explains why fitting the token limit can still leave evidence unused.
- **What could later work teach the system to change?** [What to retain in a linked note](../../theory/linked-note-durable-payload-is-what-consumption-path-cannot-supply.md) asks which conditions and reasons a reader can recover elsewhere. [The readable-artifact loop](../../theory/readable-artifact-loop-is-the-tractable-unit-for-continual-learning.md) considers moving repeated checks into software. [Rules for unforeseen questions](../../theory/rules-can-support-questions-we-have-not-yet-thought-to-ask.md) asks which premises a later investigation could reuse.

One question for the [build example](../../articles/what-does-a-learning-system-gain-by-retaining-a-theory.md) is whether the agent can discover when to keep a dependency explanation inline, link to it or implement a check. What evidence would lead it to change how it records the *next* dependency it discovers? Compare that with a designer choosing the arrangement in advance.

The [comparison of techniques by cost](../decomposition-and-search/techniques-for-finding-a-better-system.md) asks what each technique needs in place before work starts. A dependency check takes work to build and maintain. Repeated judgments from prose take work on each use. Which arrangement pays can change as a project grows. Can the agent learn when to choose each arrangement from its own experience?

### Candidate test for discussion

**Declined by the operator on 18 December 2026:** "I don't think this is productive - the design space is enormous and we'll test only one decomposition." The design is kept as a record of what was considered. Do not develop it further or propose a pilot without a new request.

Proposed by Codex, 18 December. No run is authorized or reported. The question is whether revising the procedure for recording discoveries reduces the total cost of later work at comparable reliability.

1. Before the run, fix the model version and weights, tools, budget, task horizon, acceptable rate of missed build failures and how costs will be compared. Reserve unfamiliar projects for assessment. Include projects where machines can extract dependencies reliably and others where the input list misses indirect reads.
2. Give the agent experience with stale reminders, repeated checks and missed dependencies. Let it propose and decide whether to adopt a change to its recording procedure. Record who supplied the diagnosis, alternatives and choice. An operator choosing the procedure limits the result to the human-assisted system.
3. Give two copies the same prior discoveries and evidence. Keep the revised procedure in one and restore the original designer-supplied procedure in the other. Freeze both procedures for assessment. On the same fresh projects, trace how each records a new discovery and how later work uses it. Include a dependency change so that stale checks can fail.
4. Compare missed failures, unnecessary builds, model calls, context used, maintenance and human effort. Count the cost of developing the revised procedure over the declared horizon. If the procedure never changes a later recording decision, we have no evidence for the proposed mechanism. Equal or higher total cost at matched reliability counts against the prediction for this setup. Report unresolved trade-offs when the comparison cannot rank the outcomes.

The trial keeps the evaluation standard fixed. Revising that standard would need a separate test.

## Proposed order

1. Fix the superseded gloss (item 1).
2. Settle the uses of "localized" (item 2).
3. Keep the guidance on inspection words in this workshop (item 3).
4. Agree the focus statement, then carry it to the places in item 4.

Steps 1 to 3 change wording without changing claims. Step 4 changes what the project says about itself and needs the operator's wording.

## Relation to other workshops

- [Theory building and selection-based learning](../theory-building-and-selection-based-learning/README.md) owns the deregistration of "theory builder", the selection-based view and the withdrawn process names. It holds `description.md` and the plan to rewrite the research note. This workshop supplies the focus statement those two need.
- [Decomposition and search](../decomposition-and-search/README.md) concluded that techniques for finding a better system are compared by their costs. That conclusion is the open problem inside the scope stated here: localization supplies the units, and a decomposition has to be earned.

## What would close it

The focus statement is accepted by the operator and appears, consistently, in the root README, `kb/index.md` and the declared frame. Library uses of "localized forms" follow the naming decision. The superseded gloss is gone. The rule for inspection words is adopted or rejected. Then delete this workshop.

This workshop does not authorize renaming notes, changing the main article, or registering further terms.
