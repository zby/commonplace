# Revision pass outcomes and finding decisions, 2026-11-30

This snapshot counts 12 planned passes across 11 revise starts. Seven passes applied, two waited for proposal decisions, two were pending behind those waits, and one had an accepted plan with no final outcome record. The one rewrite start produced an operator publication and did not use a revise pass plan. The decision listing contained zero finding decisions.

## Scope and counting

The cutoff is 2026-11-30 14:20:34 UTC. The inventory covers active v2 revise and rewrite directories with a start record and matching workflow in the run's sweep record. Ten revise runs have a final `report.json`: eight full runs, one fixed-plan run and one answers run. The eleventh revise run is a fixed-plan start with no final report. The rewrite is identified by its start, sweep and publication records. Later starts and retired workflow families fall outside this snapshot.

A temporary deterministic Python script joined each report's plan entries to its pass states by position. It counted the accepted `artifact/plan.yaml` for the unreported fixed-plan run separately. For the taxonomy pass, the criterion is the suffix of the recorded pass label. Each plan entry is counted once even when its referenced result contains several findings. Zero rows cover the other operations in the revise pass catalog. The rows are sorted by planned volume, then name.

## Pass outcomes

| Pass | Planned | Applied | No change | Waiting | Skipped | Problem | Pending | Unreported |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `fix-strategy-taxonomy` | 5 | 5 | 0 | 0 | 0 | 0 | 0 | 0 |
| `readability-and-flow` | 4 | 1 | 0 | 0 | 0 | 0 | 2 | 1 |
| `abstractions` | 3 | 1 | 0 | 2 | 0 | 0 | 0 | 0 |
| `audit-a-prior-pass` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| `narrow-overclaims` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| `opening-and-title` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| `place-external-systems` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| `plain-wording` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| `repair-claim-title` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| `split-out-a-treatment` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| **Total** | 12 | 7 | 0 | 2 | 0 | 0 | 2 | 1 |

The original proposals remained `waiting` in their reports after the operator answered them. One later answers run applied an abstraction and one later fixed-plan run applied `readability-and-flow`. Those are separate entries. The unreported entry is `20261125T050920Z` on `credit-assignment-without-a-chain-rule-bounds-selection-based-learning`. Its edit observation was `prepared` with no completed results. The table gives it an unreported outcome.

## Fix-strategy-taxonomy by criterion

| Criterion | Planned | Applied | No change | Waiting | Skipped | Problem | Pending | Unreported |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `accessibility/undefined-terms` | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| `frontmatter/description-discrimination` | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| `kb/instructions/compression-bundle/marginal-value-redundancy` | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| `semantic/grounding-alignment` | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| `sentence/misleading-link-text` | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| **Total** | 5 | 5 | 0 | 0 | 0 | 0 | 0 | 0 |

The first four applications by time occurred in run `20261124T131404Z` on `base-llm-competences-for-autonomous-selection-based-learning`. That run held the candidate because the frontmatter description exceeded 250 characters. Its four pass reports used `new-pattern`. The later run `20261124T133328Z` on `credit-assignment-without-a-chain-rule-bounds-selection-based-learning` automatically published its grounding-alignment edit. Its pass report names the `qualifier-dropped` strategy. Here `applied` measures a change to the revision text. The subsequent full-run comparison below examines whether any published edit has a later full review.

## Finding decisions by criterion

The input is the captured output of `commonplace-revise decisions --json` filtered to the in-scope runs. A kept answers file contributes one row per item. An outstanding answers file contributes a single placeholder, whose underlying items are counted from the file. The fresh count excludes items with `carried-from`. Rejection rate divides rejected items by approved, rejected and deferred items combined. Pending and overtaken items have no recorded verdict.

Both the volume and rejection-rate orderings are empty. No criterion had an item in either population.

| Population | Criteria | Items | Approved | Rejected | Deferred | Pending | Overtaken | Rejection rate |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Fresh | 0 | 0 | 0 | 0 | 0 | 0 | 0 | — |
| All | 0 | 0 | 0 | 0 | 0 | 0 | 0 | — |

The listing contained 11 rows. Three were `abstractions` proposal items, of which two were approved and one was rejected. Three were unresolved stop answers files containing one item each, with one pending and two overtaken. The remaining five rows recorded four publications and one overtaken held candidate. There were zero outstanding finding answers files. A criterion's presence in an assessor input or fix plan does not constitute a decision on its findings.

## Persistence across consecutive full runs

The comparison groups full runs by note and pairs consecutive start stamps. It uses the saved `assessment-inputs.json` result text and outcome, rather than today's shared result store. One note had a pair. Run `20261124T131404Z` and run `20261124T131431Z` both started on `base-llm-competences-for-autonomous-selection-based-learning` at text SHA-256 `2995eb9053be7afa1d84d3f0989e6751a44919eec5a76a1574508655eba2882c`. The first run's candidate was held. The second reported a plan stop before any pass.

All 12 input results with a warning or failure were identical across the pair. They contained 24 findings across the 12 criteria. The five report inputs had the same criterion identities. Three report texts matched exactly and two changed, the high-impact simplification synthesis and the role report.

| Criterion repeated in both inputs | Review result | Findings in each input |
| --- | --- | --- |
| `accessibility/undefined-terms` | warn | 6 |
| `accessibility/unidentified-references` | warn | 1 |
| `frontmatter/description-discrimination` | warn | 1 |
| `kb/instructions/compression-bundle/marginal-value-redundancy` | warn | 2 |
| `kb/theory/COLLECTION` | warn | 3 |
| `prose/anthropomorphic-framing` | warn | 1 |
| `semantic/completeness-boundary-cases` | warn | 2 |
| `semantic/epistemic-status-blur` | warn | 1 |
| `semantic/grounding-alignment` | fail | 3 |
| `semantic/underspecified-assertions` | warn | 2 |
| `sentence/clause-packing` | warn | 1 |
| `sentence/misleading-link-text` | warn | 1 |

The pair establishes repeated input on the same note text. No pair in this snapshot tests whether a published change removed a finding or whether the reviewer raised it again on changed text.
