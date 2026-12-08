---
description: "Curated head for the evaluation tag — how claims, changes, and agent outputs are judged and tested: oracles and LLM judges, warrant versus theory fit, experiment and benchmark design, and evidence records from Commonplace review runs"
type: types/tag-readme.md
---

# Evaluation

Evaluation asks what a check, judge, or experiment establishes about a claim, change, or output. [LLM reliability](./llm-reliability-README.md) asks instead why an output deviates from intent and how to correct it.

## Start with the question

- **Does this candidate meet a requirement?** A pass or fail need not rank candidates. Passing the check does not establish that the requirement was right.
- **How well did it perform on a stated measure?** Accuracy on a test set scores performance there, not the value of the whole system.
- **Should we prefer this change to the current version?** [Selection-based learning](../theory/definitions/selection-based-learning.md) needs [a local comparison, not a global value function](../theory/selection-based-learning-needs-only-a-local-comparison.md). [Robust comparison](./robust-comparison-README.md) favors the change if no compatible measure favors the current version and at least one favors the change. If measures disagree on the direction, the comparison stays open.

## Oracles and judges

- [Warranted autonomy is bounded by oracle domain](../theory/warranted-autonomy-is-bounded-by-oracle-domain.md) — autonomy is free, but warranted evaluation autonomy extends only as far as a confident oracle reaches
- [Evaluation automation is phase-gated by comprehension](../theory/evaluation-automation-is-phase-gated-by-comprehension.md) — error analysis and demonstrated judge discrimination come before an automated loop can improve behavior rather than just score
- [Weakly discriminated qualities tend to be underselected](../theory/weakly-discriminated-qualities-tend-to-be-underselected.md) — conjecture: unequal oracle discrimination yields unequal enrichment under proposal selection
- [Reasoning production is not reasoning evaluation](../theory/reasoning-production-is-not-reasoning-evaluation.md) — a critic can reconstruct the answer instead of checking the reasoning, so process validity needs its own check
- [Review automation should target verifiable subroles before reviewer identity](../theory/verifiable-subroles-before-reviewer-identity.md) — decompose reviewer work into separately checkable parts before granting reviewer-level authority
- [A search controller is tested by what it brings to stronger evaluation](../theory/a-search-controller-is-tested-by-what-it-brings-to-stronger-evaluation.md) — provisional judgments route candidates to stronger checks; they are not acceptance claims
- [Brainstorming: pairwise comparison and soft oracles](../theory/questions/can-pairwise-comparison-harden-soft-oracles.md) — a staged plan for testing whether pairwise judges improve discrimination, stability, and calibration

## Warrant and theory fit

- [A claim's test record does not determine its fit in a working theory](../theory/a-claims-test-record-does-not-determine-its-fit-in-a-working-theory.md) — truth, test record and fit are separate questions; fit is a test only where the claim could have failed
- [System use provides evidence of theory fit, not an independent test](../theory/system-use-provides-evidence-of-theory-fit-not-an-independent-test.md) — live use tests integration and usefulness; factual, source, or scope evidence is still needed for warrant
- [System use is an initial selection environment when theory fit lacks a fixed oracle](../theory/system-use-selects-theory-fit-without-a-fixed-oracle.md) — distributed consequences of use can select claims where no fixed oracle exists
- [Disconnected witnesses do not establish a causal path through theory](../theory/disconnected-witnesses-do-not-establish-a-causal-path-through-theory.md) — evidence of learning through theory must join one causal path
- [Mixed epistemic status must be preserved below the document level](../theory/mixed-epistemic-status-must-be-preserved-below-the-document-level.md) — observations, deductions, and plausible explanations keep their separate warrant inside one document

## Experiment and benchmark design

- [An experiment identifies only the contrast it actually runs](../theory/an-experiment-identifies-only-the-contrast-it-actually-runs.md) — missing comparisons and bundle-to-component attribution overstate causal conclusions
- [A retained-theory intervention isolates one surface](../theory/retained-theory-intervention-isolates-one-explicit-surface.md) — intervening on retained theory estimates that surface's contribution, not whole-program theory possession
- [A benchmark that holds the client fixed exports the least-warrantable decisions](../theory/holding-the-client-fixed-exports-the-least-warrantable-decisions.md) — fixed-client benchmarks measure worker capability and leave closure untested
- [Prompt ablation converts human insight into deployable framing](../theory/a-known-review-miss-makes-prompt-framings-comparable-on-that-case.md) — controlled variation against a human-verified finding picks the framing agents can execute
- [Systematic prompt variation serves verification and diagnosis](../theory/systematic-prompt-variation-serves-verification-and-diagnosis-not.md) — varying prompts decorrelates checks or measures brittleness; it does not test explanatory-reach
- [Selecting theories by explanatory-reach](../theory/selecting-theories-by-explanatory-reach-should-beat-source-fit.md) — compares explanatory-reach with fit and prequential code
- [Ablation baselines for the declared objective](../reference/proposals/ablation-baselines-for-the-declared-objective.md) — proposal: matched repository tasks with curated theory, review, or episodes removed
- [Trajectory-aware evaluation of transforming agent workflows](../reference/proposals/trajectory-aware-evaluation-of-transforming-agent-workflows.md) — proposal: compare blinded output-only and trajectory-aware judges before adding trajectory checks

## Review evidence

- [A five-link cap missed four grounding findings in twelve reviews](../reports/retained/a-five-link-cap-missed-four-grounding-findings-in-twelve-reviews.md) — paired assay: fuller reading of linked artifacts surfaced findings the cap hid
- [An independent pass tightened three of four Pirolli grounding verdicts](../theory/evidence/independent-pass-tightened-three-of-four-pirolli-verdicts.md) — separating source reconstruction from claim judgment changed verdicts; a candidate control, not a proven cause
- [Single-artifact review bundles still cut Claude costs substantially](../reports/retained/single-artifact-review-bundles-still-cut-claude-costs-substantially.md) — cache-weighted telemetry for the single-artifact bundle refactor
- [Three simplification passes exposed different clarity–precision tradeoffs](../theory/evidence/three-simplification-passes-exposed-different-tradeoffs.md) — broad style guidance, a compact cue, and exhaustive local review compared on one article

## Related Tags

- [llm-reliability](./llm-reliability-README.md) — why LLM output deviates and the correction machinery; oracle hardening sits on the boundary and many notes carry both tags
- [review-system](./review-system-README.md) — the shipped assay pipeline whose gates, verdicts, and runs several evidence records here measure
- [claims-and-grounding](./claims-and-grounding-README.md) — whether a claim is supported by its sources; the grounding-verdict evidence records belong to both
- [robust-comparison](./robust-comparison-README.md) — a child area: comparing two versions across every measure compatible with the purpose of the work
- [learning-theory](./learning-theory-README.md) — how systems learn; an evaluation belongs on both lists when it also addresses learning, not simply because it tests a claim
- [self-improving-systems](./self-improving-systems-README.md) — improvement loops need oracles and evidence of improvement; warranted autonomy and theory-fit notes are shared
