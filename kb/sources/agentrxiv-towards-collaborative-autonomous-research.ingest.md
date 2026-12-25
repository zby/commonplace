---
description: "AgentRxiv lets labs build on searchable reports without jointly editing a synthesis. A single-lab ablation supports prior-report access; the parallel comparison leaves the benefit of sharing unresolved."
source: https://arxiv.org/abs/2503.18102
captured: "2026-12-25"
capture: pdftotext
capture_scope: full-source
genre: scientific-paper
snapshot_sha256: f743b4bd2bd428c2f8c053ef3f2058f176f92ae115efed45684a8e2b367be94d
ingested: "2026-12-25"
occasion: "What does a shared editable wiki add to search, linked records and other ways of organizing open-ended knowledge work across investigators?"
type: types/ingest-report.md
domains: [AgentRxiv, Agent Laboratory, MATH-500, preprint search]
tags: [agent-memory, improvement-loop, self-improving-systems, learning-theory, evaluation, llm-reliability]
learning_claims: true
---

# Ingest: AgentRxiv: Towards Collaborative Autonomous Research

## Classification

Samuel Schmidgall (Johns Hopkins University) and Michael Moor (ETH Zurich) describe their preprint server in an [arXiv paper](https://arxiv.org/abs/2503.18102). They test it in an automated research workflow, remove access to prior reports and document failures observed during development.

## Summary

Agent Laboratory agents search AgentRxiv by text similarity during literature review, test prompting methods and upload reports that other labs can retrieve immediately. Over 40 papers, one lab using its prior reports alongside arXiv found a method that reached 78.2% accuracy on MATH-500 with GPT-4o mini. With arXiv still available but no prior lab reports, best accuracy plateaued at 73.4–73.8%. Three parallel labs sharing reports reached 79.8% at best, but produced 120 papers at roughly triple the cost of the single lab. The best single-lab method also beat zero-shot prompting on average across five models and four benchmarks. The authors manually checked code and outputs before reporting accuracies because generated manuscripts could describe experiments that never ran.

## Contribution assessment (our opinion)

The promising advance over isolated research runs is making dependence on earlier work experimentally testable. Removing access to the lab's own papers is a stronger challenge to the cumulative progress claim than plotting successive records. The result looks useful for search under a stable scoring rule. The harder claim that labs accelerate one another's work remains open: more independent attempts could also produce an earlier winner. The authors' own comparisons suggest mostly variations on known reasoning methods, so the workflow seems more significant than algorithmic novelty.

## Quotes

No source quotes have been retained yet.

## Connections Found

AgentRxiv supplies a non-wiki baseline for [accumulation through a retained result](../theory/accumulation-counts-dependence-through-the-retained-result.md). The authors describe a lab combining two earlier prompting methods into Dual-Role Divergence Prompting. A successor can thus draw on separate reports without anyone maintaining a joint account of which findings still hold. The example suggests reuse, but the authors did not substitute a different earlier report while holding new evidence and randomness fixed to test that particular dependency.

## Learning Claims (our opinion)

The labs propose and score methods, then make reports available to later experimenters. For the labs plus archive, **localized content** is clear: papers state identifiable methods and results. **Consumption** has qualitative support from combinations and named revisions such as Meta-Mirror Prompting 2. **Content-directed criticism** is less clear. Accuracy tests a performance claim when the code implements the method, but a low score alone does not say which assumption failed. **Iteration** is evident for method variants; the paper does not trace a stated criticism of one method into the design of its successor. That leaves the full [theory builder](../theory/definitions/theory-builder.md) judgment open.

Reports persist across paper generations and are available across independent labs on the same objective. The examples suggest learning through changes in later proposals. The access comparison separately supports improvement in the best method found under the fixed review, experiment and writing workflow. Applying that method on other benchmarks tests the product, not whether the labs became better at investigating new problems.

## Extractable Value

1. **Test what a shared correction changes.** Searchable reports already let investigators reuse methods. A distinct benefit to test for a wiki is whether revising one shared account after a finding is overturned changes later plans more reliably than publishing a linked correction beside the original report. [experiment]
2. **Separate publication delay from discovery failure.** The parallel labs sometimes tried similar ideas before peers published results. Even immediate indexing of completed reports cannot expose an unpublished plan. Count overlap before publication separately from duplication after a result became searchable. [quick-win]
3. **Check the method against the executed code.** In one failure mode, repair removed unsupported temperature sampling while the manuscript still described it. Other programs printed plausible scores without implementing the experiment. A report and its log can agree and still mislead the next investigator. [quick-win]

## Limitations (our opinion)

The [actual experimental contrast](../theory/an-experiment-identifies-only-the-contrast-it-actually-runs.md) in §3.1 adds prior lab papers to external literature review. It does not isolate similarity ranking from extra reading or compare reports with linked records or editable pages. The setup specifies five AgentRxiv papers, but the results passage refers to ten. The headline 11.4% relative gain compares 78.2% with the 70.2% zero-shot baseline, not with the lab denied its history.

The parallel comparison lacks three equally funded labs with private archives. Earlier milestones need not mean less total work. Repeated selection on one test set also leaves open how investigators would resolve conflicting evidence without a common score. Human checks before reporting accuracy (§4.1) do not establish that every upload was checked before another lab could use it, or that a faulty report actually influenced a successor.

## Recommended Next Action

Draft a Commonplace evaluation protocol comparing searchable reports, reports with linked corrections and the same linked reports plus a jointly editable synthesis. Give teams the same evidence reversal and work budget, then measure how often a fresh investigator's next plan still relies on the overturned claim.
