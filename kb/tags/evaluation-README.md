---
description: "What a passing check establishes, when to trust an LLM judge, how to compare revisions and what Commonplace reviews found"
type: types/tag-readme.md
---

# Evaluation

Tag work that examines how to judge claims, changes or outputs, what a test establishes or what worked under stated conditions. Running a check, reporting a score or listing a limitation is not enough on its own. For example, noting that an experiment lacks a control is different from explaining which competing explanations the missing control would distinguish.

LLM reliability asks why outputs depart from requirements and how to correct them. Both tags can apply.

## Did it pass, score well or improve?

- **Pass:** [The checks passed but the task failed](../theory/exact-implementation-does-not-validate-a-requirement.md) — distinguish a faulty implementation, a broken handoff and a requirement that misses the user's need. Passing need not rank alternatives.
- **Score:** Test accuracy doesn't rate the whole system. [Better search, same answers?](../theory/knowledge-access-architecture-must-be-evaluated-end-to-end.md) Trace what the agent loaded, transformed and used, and the cost of upkeep.
- **Choice:** In [a generate-and-test learning loop](../theory/generate-and-test-learning-requires-search-evaluation-and-retention.md), changes to what a system keeps can be rejected. [Compare the alternatives at hand](../theory/generate-and-test-learning-needs-only-a-local-comparison.md); a global score is optional.
- **Trade-offs:** [Robust comparison](./robust-comparison-README.md) favors a revision if no measure compatible with the purpose favors the original and at least one favors the revision. Opposing verdicts leave the choice open. [Asking an LLM](../theory/on-balance-judgment-with-an-llm.md)? Check for a remedy that avoids the loss first.

## When can we trust a judge?

- [Oracle strength](../theory/oracle-strength-spectrum.md) — an oracle judges a result. How cheaply and reliably can it check a particular property?
- [Unattended decisions](../theory/warranted-autonomy-is-bounded-by-oracle-domain.md) — which candidates can the oracle judge with the confidence needed for automation?
- [Automating peer review](../theory/verifiable-subroles-before-reviewer-identity.md) — separate checkable tasks like tracing proofs from authority to recommend acceptance.
- [Screening, not acceptance](../theory/a-search-controller-is-tested-by-what-it-brings-to-stronger-evaluation.md) — judge a search strategy by what it sends for stronger checks.
- [Rising scores, unchanged behavior](../theory/evaluation-automation-is-phase-gated-by-comprehension.md) — diagnose real failures and show the judge can detect them before optimizing against it.
- [Uneven gains](../theory/weakly-discriminated-qualities-tend-to-be-underselected.md) — conjecture: qualities a judge struggles to distinguish may benefit less from selection, not necessarily decline.
- [Right answer, bad argument](../theory/reasoning-production-is-not-reasoning-evaluation.md) — a critic can solve the problem again without checking the submitted steps.
- [Compare pairs or score separately?](../theory/questions/can-pairwise-comparison-harden-soft-oracles.md) — test plan for discrimination, repeatability and confidence calibration.

## What evidence supports a claim?

- [Truth, test record and theory fit](../theory/a-claims-test-record-does-not-determine-its-fit-in-a-working-theory.md) — surviving independent tests need not make a claim useful in a working theory.
- [Does successful use count as a test?](../theory/system-use-provides-evidence-of-theory-fit-not-an-independent-test.md) — check whether the system assumed the very claim it seems to confirm.
- [Choosing claims without a fixed test](../theory/system-use-selects-theory-fit-without-a-fixed-oracle.md) — see what changes in diagnosis or recovery and whether it holds up later.
- [Did the theory guide learning?](../theory/disconnected-witnesses-do-not-establish-a-causal-path-through-theory.md) — trace one causal path from decisions through criticism to later use.
- [Mixed evidence in one document](../theory/mixed-epistemic-status-must-be-preserved-below-the-document-level.md) — distinguish observations, deductions and plausible explanations.
- [One accepted edit](../theory/an-accepted-edit-verifies-the-change-not-the-rule.md) — what the user wanted here need not be a rule for future edits.

## What did the experiment isolate?

- [Missing comparisons](../theory/an-experiment-identifies-only-the-contrast-it-actually-runs.md) — when several things changed together, don't credit one component or an untested variant.
- [Removing repository aids](../reference/proposals/ablation-baselines-for-the-declared-objective.md) — proposed matched tasks with and without curated theory, review or examples.
- [Varying retained theory](../theory/retained-theory-intervention-isolates-one-explicit-surface.md) — test what the edited material contributes, not all the system knows.
- [Fixed client benchmarks](../theory/holding-the-client-fixed-exports-the-least-warrantable-decisions.md) — which design or diagnosis decisions did the client still make for the agent?
- [Varying prompts](../theory/systematic-prompt-variation-serves-verification-and-diagnosis-not.md) — reduce shared errors across checks or test sensitivity to wording, not what else an explanation predicts.
- [Replaying a known review miss](../theory/a-known-review-miss-makes-prompt-framings-comparable-on-that-case.md) — compare prompts on a human finding with inputs, tools and model fixed.
- [Choosing theories for new conditions](../theory/selecting-theories-by-explanatory-reach-should-beat-source-fit.md) — conjecture: among similar fits, favoring theories that predict more beyond the original problem may improve transfer.
- [Judging the workflow](../reference/proposals/trajectory-aware-evaluation-of-transforming-agent-workflows.md) — proposed blind test: output alone versus output plus execution trace.

## Commonplace reviews and edits

- [Five-link reading cap](../reports/retained/a-five-link-cap-missed-four-grounding-findings-in-twelve-reviews.md) — four grounding findings surfaced only with fuller reading across twelve paired reviews.
- [Independent source reconstruction](../theory/evidence/independent-pass-tightened-three-of-four-pirolli-verdicts.md) — three of four Pirolli verdicts tightened; cause not isolated.
- [Bundled reviews](../reports/retained/single-artifact-review-bundles-still-cut-claude-costs-substantially.md) — Claude costs still fell after accounting for cache discounts.
- [Three simplification passes](../theory/evidence/three-simplification-passes-exposed-different-tradeoffs.md) — clarity versus precision on one article.
- [Write briefs](../theory/evidence/in-a-small-pilot-full-write-briefs-reduced-edit-drift.md) — fewer broken requirements with full briefs than with none in a small pilot; other comparisons depend on the scoring rule.

## Related Tags

- [robust-comparison](./robust-comparison-README.md) — child of evaluation; keep both tags for comparisons across compatible measures.
- [llm-reliability](./llm-reliability-README.md) — detecting and correcting model errors.
- [review-system](./review-system-README.md) — Commonplace review gates and verdicts.
- [claims-and-grounding](./claims-and-grounding-README.md) — what sources support.
- [learning-theory](./learning-theory-README.md) — how systems learn, not every test.
- [self-improving-systems](./self-improving-systems-README.md) — how systems change their own future behavior.
