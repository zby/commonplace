---
description: "SlopCodeBench separates new functionality from cumulative correctness in agent-written Python. Code size correlates more strongly than structural erosion with next-change cost, but can either rank correct designs?"
source: https://arxiv.org/abs/2603.24755
captured: "2027-01-01"
capture: pdftotext
capture_scope: full-source
genre: scientific-paper
snapshot_sha256: 2098035f5beb0e614633d25c8c44262f5507f102668f949118be229b08cd6e32
ingested: "2027-01-01"
occasion: "As a learner accumulates capabilities, when does the organization of earlier work make it affordable to add a capability while preserving earlier ones?"
type: types/ingest-report.md
domains: [SlopCodeBench, iterative coding, structural erosion, regression testing]
tags: [evaluation, observability, llm-reliability, learning-theory]
learning_claims: true
---

# Ingest: SlopCodeBench: Benchmarking How Coding Agents Degrade Over Long-Horizon Iterative Tasks

## Classification

Gabriel Orlanski and colleagues at Wisconsin–Madison, Washington State and MIT report a benchmark study in an [arXiv preprint](https://arxiv.org/abs/2603.24755) (v2). The authors designed and reviewed the problems, built the hidden tests and evaluated 15 models as coding agents.

## Summary

Across 36 problems and 196 checkpoints, agents extend their own Python workspaces from successive CLI or API requirements. They choose the internal design but receive neither prior conversation nor hidden test feedback. The authors screened out problems frontier agents could solve in one shot. On this set, GPT 5.5 passed 28.1% of checkpoints on current tests alone and 14.8% with all earlier tests included, the best rates reported. No run passed every checkpoint of any problem. Mean cost per checkpoint rose 2.2-fold from start to finish. Counting only checkpoints with a workspace, the authors report rising structural erosion (the share of size-weighted complexity concentrated in high-complexity functions) in 77% of trajectories and a rising share of duplicated or rule-flagged lines in 75.5%. On three GPT models, quality-oriented prompts generally improved starting scores on these measures without reliably slowing deterioration or improving cumulative correctness.

## Contribution assessment (our opinion)

The strongest contribution is a way to test what happens after an agent commits to a design. Earlier work cited by the authors already chained agent code across milestones. Measuring structure alongside behavior at each step adds a way to distinguish a poor starting point from deterioration during extension. That distinction makes the benchmark promising for testing proposed remedies.

## Quotes

> the agent’s workspace is carried forward to the next checkpoint, and quality is measured at every step.
> --- `kb/sources/.snapshots/slopcodebench.md` @ `sha256:2098035f5beb0e614633d25c8c44262f5507f102668f949118be229b08cd6e32` — §2.2

> problems that did not meaningfully test design decisions, or that frontier agents could solve in a single shot, were removed from the pool.
> --- `kb/sources/.snapshots/slopcodebench.md` @ `sha256:2098035f5beb0e614633d25c8c44262f5507f102668f949118be229b08cd6e32` — §2.2

> Regression — All tests from prior checkpoints. C1 has no regression tests. The produced workspace yi is correct if all tests pass. Because regression tests carry earlier requirements forward, a mistake at C2 can zero out later checkpoints even if later code partly works.
> --- `kb/sources/.snapshots/slopcodebench.md` @ `sha256:2098035f5beb0e614633d25c8c44262f5507f102668f949118be229b08cd6e32` — §2.4

> When an agent fails or crashes mid-problem, remaining checkpoints receive a correctness score of zero. Erosion and verbosity are computed only for checkpoints where the agent produced a workspace; missing checkpoints are excluded rather than imputed.
> --- `kb/sources/.snapshots/slopcodebench.md` @ `sha256:2098035f5beb0e614633d25c8c44262f5507f102668f949118be229b08cd6e32` — §2.4

> Table 1 summarizes solve rates across 15 models on SlopCodeBench. No agent fully solves any of the 36 problems. No run passes every test at every checkpoint end-to-end.
> --- `kb/sources/.snapshots/slopcodebench.md` @ `sha256:2098035f5beb0e614633d25c8c44262f5507f102668f949118be229b08cd6e32` — §3.1

> erosion as the fraction of the codebase’s total complexity mass that resides in high-complexity functions. To this end we first assign each callable a complexity mass that accounts for both its cyclomatic complexity (CC, [39]) and its size:
> --- `kb/sources/.snapshots/slopcodebench.md` @ `sha256:2098035f5beb0e614633d25c8c44262f5507f102668f949118be229b08cd6e32` — §2.3

> predictive correlation with next-checkpoint pass rate stays near zero, while predictive correlation with next-checkpoint cost stays positive.
> --- `kb/sources/.snapshots/slopcodebench.md` @ `sha256:2098035f5beb0e614633d25c8c44262f5507f102668f949118be229b08cd6e32` — Appendix B.3

> Table 6: Erosion metric sensitivity sweep. Metric Reported erosion Best variant (CC > 12 + Linear SLOC) LOC Mean CC Max CC Clone Ratio AST-grep hits / LOC Pass Cost −0.018 −0.136 −0.212 −0.046 −0.117 −0.042 −0.052 0.167 0.095 0.502 0.218 0.356 0.114 0.151
> --- `kb/sources/.snapshots/slopcodebench.md` @ `sha256:2098035f5beb0e614633d25c8c44262f5507f102668f949118be229b08cd6e32` — Appendix B.3, column-major

## Connections Found

The paper suggests a comparison for [How could we build maintainability oracles for agentic development?](../theory/questions/how-could-we-build-maintainability-oracles-for-agentic-development.md) In these Python workspaces, lines of code correlated more strongly than erosion with both next-checkpoint cost (0.502 versus 0.167) and pass rate (−0.212 versus −0.018; Appendix B.3, Table 6). Later checkpoints could combine larger programs with harder requirements. Neither correlation tells us which of two correct implementations will be cheaper to extend on the same task.

## Learning Claims (our opinion)

For the agent and its workspace together, retained edits can change how the program behaves at later checkpoints of one problem. In the paper’s `forge` example, repeated branches for two flag formats replace library argument parsing (Appendix B.2). The branches state identifiable rules for the program to execute. The example does not trace how the editing agent later used or revised those rules.

Evidence for content-directed criticism is weaker. The agent can test examples, but the paper does not trace a diagnosis of a particular rule to a repair. Hidden tests judge behavior externally; their verdicts neither reject the workspace nor guide the next edit. What persists is the workspace, not necessarily a criticism that informs the next revision. The study does not show that the agent becomes better at making extensions or transfers a method across problems. Agents could rewrite internal interfaces, but the harness fixed what history they received. The study therefore does not compare ways of retaining earlier requirements.

## Extractable Value

1. **Separate inherited defects from lost capabilities.** A current-only pass can fail the cumulative check because an earlier case never passed or because a previously passing case broke. The aggregate gap does not distinguish them. For a preservation measure, track which previously passing cases fail after each extension, alongside new cases passed and the cost of the attempt. [experiment]
2. **Compare structural predictions with size alone.** Before using erosion to rank correct designs, test whether it predicts extension cost beyond what size predicts for the same follow-up task. [experiment]
3. **Check structural scores against correctness and cost.** With the authors’ anti-slop prompt, GPT 5.5 averaged lower erosion than with the baseline prompt (0.21 versus 0.49), but also fewer cumulative passes (9.2% versus 14.8%) and higher mean checkpoint cost ($1.68 versus $1.51). These are observed differences, not estimates of how reliably the trade-off recurs (Table 3). [quick-win]

## Limitations (our opinion)

Unlike the [proposed pilot](../theory/questions/how-could-we-build-maintainability-oracles-for-agentic-development.md#a-minimal-pilot), the study did not compare matched, initially correct designs on the same follow-up change. Spending per attempt is not the cost of a successful extension that preserves earlier behavior. On this deliberately difficult set, cumulative passes were rare. Missing checkpoints count as failures but contribute no structural measurements, so the structural trends omit those failures.

Erosion weights each function’s cyclomatic complexity by the square root of its size and counts the share in functions whose complexity exceeds ten. It does not measure which other behaviors depend on an edited branch. Similarly, clone detection and the authors’ 137 AST-grep pattern rules cannot establish which repeated lines should change together. The 473 Python repository histories provide context, not a matched human control: a sampled commit need not represent a feature of comparable scope. The prompt variants also bundle style advice with other instructions, so their differences cannot be attributed to planning alone.

## Recommended Next Action

Use the paper’s `code_search` problem as a known-change demonstration for the [maintainability-oracle pilot](../theory/questions/how-could-we-build-maintainability-oracles-for-agentic-development.md#a-minimal-pilot). Start with two similarly sized search tools that pass through checkpoint 2, one with separate language adapters and one with repeated language branches. Record which has lower erosion, including a tie if the score cannot distinguish them. In repeated runs with the same agent and spending cap, compare the designs on cost, checkpoint 3 pattern-matching success and loss of previously passing cases.
