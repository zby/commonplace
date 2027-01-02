---
description: "How systems find possible improvements, decide which changes to reject and put accepted changes to work. Includes search control, backtracking and failures of evaluation."
type: types/tag-readme.md
---

# improvement-loop

How does a possible change become part of what a system does next time? In a [generate-and-test learning loop](../theory/generate-and-test-learning-requires-search-evaluation-and-retention.md), search produces candidates, evaluation can reject them and retention puts accepted changes to work. [Describing an update as a choice among alternatives](../theory/definitions/generate-and-test-learning.md) does not establish that the loop operates.

Use this tag for substantive work on any of these functions, how they work together or fail, or how they differ from direct updates with no separate acceptance decision. Work on finding candidate improvements qualifies even if the form of retention is unknown. Repeating a task or saving a record is not enough.

This is a child of [self-improving-systems](./self-improving-systems-README.md). Keep both tags. Add [continual-learning](./continual-learning-README.md) for work that also examines what the system learns across experiences. Use [theory-builder](./theory-builder-README.md) for work on stated theories and criticism of their content; use both when that criticism directs candidate search.

## Trace a change from proposal to reuse

- [A change to tag guides](../theory/evidence/tag-readme-trace-as-self-improving-loop.md) — follow the division of work between maintainer, agent and validator through adoption and later use.
- [Missing or frozen?](../theory/an-omitted-loop-function-and-a-frozen-one-need-different-repairs.md) — distinguish a required step nobody performs from one the system cannot revise. A direct update needs no acceptance gate.
- [Decisions still left to people](../theory/residue-classes-need-different-mechanisms-so-architecture-is-mixed.md) — distinguish missing information, inadequate checks, unresolved authority and decisions that arise too late.
- [Tested instructions](../theory/testing-model-generated-instructions-can-yield-a-reusable-choice.md) — why keep the winning procedure if the model can regenerate every option?
- [Reusable orchestration strategies](../theory/orchestration-strategies-and-run-state-have-opposite-persistence.md) — proposed checks for task fit and promotion to a library, rather than saving a whole run.

## What should we try next?

- [Choosing experiments before the evidence is in](../theory/open-ended-improvement-allocates-search-before-evaluation.md) — even proof requirements leave open which proofs to pursue.
- [Lightweight search control](../theory/lightweight-search-control-does-not-license-adoption.md) — when a hunch justifies investigation but not adoption.
- [Backtracking](../theory/backtracking-keeps-lightweight-search-control-provisional.md) — restore a usable earlier state and try another branch when evidence turns against a choice.
- [Did the postmortem matter?](../theory/failure-explanation-changes-later-branch-decisions.md) — look for a later change in scope, priority, test or decision to stop.
- [How project notes might steer a model](../theory/natural-language-project-state-specializes-search-heuristics.md) — intent and branch history may specialize search heuristics already in its weights.
- [Theory-guided search in Commonplace](../theory/evidence/commonplace-revision-used-theory-guided-computational-search.md) — a revision where the model explored changes and the operator judged overall fit.
- [Judging a search controller](../theory/a-search-controller-is-tested-by-what-it-brings-to-stronger-evaluation.md) — compare what reaches deeper testing, including informative failures.
- [Cost per yield](../reference/proposals/cost-per-yield-records-for-routine-controllers.md) — proposed records of cost, context and results for unattended controllers.

## Which changes should we keep?

- [Local comparison](../theory/generate-and-test-learning-needs-only-a-local-comparison.md) — choose among the few alternatives found without scoring every possible change.
- [Validity and learning value](../theory/choosing-what-to-learn-requires-both-validity-and-learning-value-gates.md) — what would a trustworthy candidate add to current capabilities?
- [From accepted edit to general rule](../theory/an-accepted-edit-verifies-the-change-not-the-rule.md) — what a person's approval establishes here and what still needs testing elsewhere.
- [When learned rules slow a solver](../sources/minton-utility-of-ebl-aaai88.ingest.md) — Minton weighs search savings against the recurring cost of checking whether rules apply.
- [Bad proposals versus bad approvals](../theory/false-positive-generation-is-filtered-before-retention.md) — a rejected mistake costs effort; an accepted one can compound through reuse.
- [Gödel machines](../theory/goedel-machines-are-a-proof-governed-case-of-self-modification.md) — what a proof must establish before the machine rewrites itself.

## Why do failures persist despite better scores?

- [When to automate evaluation](../theory/evaluation-automation-is-phase-gated-by-comprehension.md) — analyze errors and test the judge's ability to tell cases apart before optimizing.
- [What the judge barely notices](../theory/weakly-discriminated-qualities-tend-to-be-underselected.md) — why some qualities may improve less, not necessarily decline.
- [Beyond picking a winner](../theory/diagnostic-richness-constrains-outer-loop-learning-quality.md) — what evidence about failed attempts could guide the next proposal?
- [Which instruction caused the regression?](../theory/credit-assignment-without-a-chain-rule-is-a-debugging-problem.md) — why interacting rules and hard-to-reproduce failures complicate debugging.
- [Turn a lesson into a check](../theory/oracle-accumulation-improves-the-selection-environment.md) — a maintained test can catch a recurring fault even when nobody recalls the lesson.

## Can the system change how it improves?

- [Single-loop or double-loop learning?](../theory/definitions/single-loop-and-double-loop-learning.md) — for a given class of changes, can the learner revise the criterion governing later decisions?
- [Changing the objective](../theory/revising-an-improvement-objective-is-licensed-from-outside-it.md) — distinguish repairing a proxy from replacing the goal. What outside standard could justify the latter?
- [Can we revise again?](../theory/an-improvement-can-close-the-path-to-further-improvement.md) — a faster successor might disable the very process that produced it. Would the comparison catch that loss?
- [Revising the method need not compound](../theory/reflective-method-revision-does-not-compound-by-construction.md) — a system can keep improving how it learns without making later improvements more productive. What stops the gains from building on each other?

## Related Tags

- [self-improving-systems](./self-improving-systems-README.md) — parent; includes direct changes to the system's own organization in response to evidence.
- [continual-learning](./continual-learning-README.md) — learning across experiences by selection or direct updates.
- [theory-builder](./theory-builder-README.md) — how a system states, uses and criticizes theories.
- [software-factory](./software-factory-README.md) — revising reusable software production machinery.
- [reflection](./reflection-README.md) — changing a system through its representation of itself.
- [warranted-autonomy](./warranted-autonomy-README.md) — which acceptance decisions an agent can justifiably take over.
- [robust-comparison](./robust-comparison-README.md) — when no compatible measure favors the rival and at least one favors the candidate.
