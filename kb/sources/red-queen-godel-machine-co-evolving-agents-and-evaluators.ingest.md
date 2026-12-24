---
description: "Red Queen Gödel Machine changes the judge during agent search. Its selective erasure rule shows which review evidence can survive a new criterion and why a stricter judge need not be a better one."
source: https://arxiv.org/abs/2606.26294
captured: "2026-12-24"
capture: pdftotext
capture_scope: full-source
genre: scientific-paper
snapshot_sha256: 540da70727090e5d7f6db08dfdb195bee15eaaa27e82061a560b01370762001c
ingested: "2026-12-24"
type: types/ingest-report.md
domains: [red-queen-godel-machine, controlled-utility-evolution, selective-erasure, evaluator-co-evolution]
tags: [improvement-loop, self-improving-systems, learning-theory, evaluation, continual-learning]
learning_claims: true
---

# Ingest: The Red Queen Gödel Machine: Co-Evolving Agents and Their Evaluators

## Classification

Alex Iacob, Andrej Jovanović, William F. Shen and colleagues report their own search experiments in an [arXiv preprint](https://arxiv.org/abs/2606.26294) (v3). They specify the algorithm, derive conditional guarantees and report held-out comparisons, ablations and edits along winning lineages.

## Summary

The Red Queen Gödel Machine (RQGM) searches over shared workspaces containing a task agent, an evaluator and the agent that edits them. One evaluator judges outputs throughout each search interval. At checkpoints a challenger can replace it on the strength of agreement with external labels, sometimes combined with a reward for rejecting outputs the previous judge accepted. Search keeps the workspaces but drops scores that depended on the displaced judge. On 28 held-out DeepSWE tasks, the low-effort coder selected with both executable tests and evolving patch review passed 82.1% versus 75.0% for fixed-evaluation HGM-H, at higher search cost to the winner. For generated papers and proofs, automated panels rather than human experts judged the outputs. A separate robot reward-design experiment changes task difficulty rather than evolving a judge.

## Contribution assessment (our opinion)

Changing a judge during search creates a real comparison problem: an unchanged candidate can gain or lose standing because the test changed. Relative to the fixed-evaluation archive searches discussed here, the strongest advance is a precise rule for carrying evidence across that change, with a control showing how stale scores can preserve the old ranking. The case that changing judges reliably produces better agents is weaker. The headline searches rarely replicate, and the most discriminating DeepSWE reviewer arrived after the winning coder. Those limits narrow the performance claim without undoing the evidence-management result.

## Quotes

No source quotes have been retained yet.

## Connections Found

RQGM gives a partial answer to the [open question about unfreezing an acceptance criterion](../theory/an-omitted-loop-function-and-a-frozen-one-need-different-repairs.md#open-questions). The search revises what earns a paper an acceptance or a proof full credit. That verdict steers future search; it does not decide whether a child workspace can enter the archive. The judge is frozen for one interval, while the rule for promoting judges stays outside the entire search. This is [proxy revision rather than a new terminal objective](../theory/revising-an-improvement-objective-is-licensed-from-outside-it.md): a new grader can still be checked against the same human grades. Where promotion also rewards rejection of a changing pool, a win on the combined score need not mean better agreement with those external labels.

## Learning Claims (our opinion)

The meta-agent reads ancestral training predictions, transcripts and diffs, not validation verdicts. It can rewrite prompts, tools, shared code and its own editing loop. Validation outcomes instead guide which workspace gets tested, which lineage gets another edit and which evaluator serves next. The paper's learned judges are selected programs, not evidence of model-weight updates.

For the running search as a [theory builder](../theory/definitions/theory-builder.md), the evidence differs by condition:

- **Localized content:** Strong. The proof rubric separately states what counts as a minor gap and when a missing lemma rules out near-full credit (Appendix E.2).
- **Consumption:** Strong for whole judges. Search uses the installed grader's full-credit decisions, and successive code reviewers disagree on the same patches. The comparisons do not isolate individual clauses.
- **Content-directed criticism:** Partial. The prover edit in Listing 1 identifies a risk in asking for a cleaner rewrite: a shorter answer may replace a sound argument with an unsupported theorem. This is more specific than a low score. The evaluator promotion rule itself requires no diagnosis of which rule failed or why.
- **Iteration:** Clear for selection. Descendants inherit edits, and a displaced reviewer's acceptances can become challenges for its successors. Evidence that later edits take up a stated criticism, rather than just inheriting the selected code, is thinner.

Changed decisions across rounds establish learning within a run. Held-out tests exercise selected programs on new problems, not continued revision across independent runs. The coding results support improved capacity on those samples, not a better ability to edit future agents. As in [learning inside a fixed decomposition](../theory/learning-inside-a-fixed-decomposition-inherits-its-mistakes.md), the search can change how a judge gathers evidence but cannot replace the supplied labels or promotion rule. The gains do not compare alternative ways of defining success.

## Extractable Value

1. **Keep the artifact apart from its standing under a review rule.** Appendix F.4 tracks which criteria affected generation, sampling, replay or scoring. A rule change invalidates dependent outcomes and their aggregate statistics, not independent test results or audit history. For KB review this matters even when the changed judge only chose which cases another judge saw. [quick-win]
2. **Compare judges on the same cases and count both kinds of error.** On 337 DeepSWE patches seen by both the final reviewer and predecessors, acceptance fell from 85% to 19% on failures but also from 89% to 47% on passes (Appendix E.4). A KB gate trial could likewise distinguish catching more defects from rejecting more sound edits. [experiment]

## Limitations (our opinion)

The fixed-criterion argument assumes stable generation, sampling and scoring within each interval. Exact comparison on an unchanged validation set guarantees progress only on that set. Actual promotion uses estimated lower quantiles, and the optional pool changes the objective. Figure 4 and the paper-domain no-erasure control show effects on ranking, not that reranking alone improves held-out work.

DeepSWE has one headline search per arm. The winners cost about 587M versus 429M blended tokens to produce (Table 14). Only three of eleven reviewer replacements preceded the winning coder, and early reviewers accepted most failing patches. Extra search and shared code edits remain plausible explanations for the gap. The proof ablation that lets both roles evolve while keeping the active judge fixed is a closer control, but the problem-level intervals are wide (Tables 12–13).

Matching acceptance rates on generated and human papers does not establish equal treatment at equal quality. The pool rewards rejection without establishing that each accepted paper was defective. Panel composition also matters: removing the co-evolved grader reverses the specialist prover's small mean advantage over IMO25 (4.03 versus 4.08, Appendix D.1).

## Recommended Next Action

Add RQGM as a bounded case in [An omitted improvement-loop function and a frozen one need different repairs](../theory/an-omitted-loop-function-and-a-frozen-one-need-different-repairs.md), distinguishing the revisable output judge from the fixed rules for archive admission and judge promotion.
