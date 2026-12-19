---
description: "Microsoft preprint reverts each block of 7,660 resolved coding-agent patches and reruns tests; shows patch size is not over-editing, and that the agent-versus-developer verdict flips with the oracle used"
source: https://arxiv.org/abs/2611.34875
captured: "2026-12-19"
capture: pdftotext
capture_scope: full-source
genre: scientific-paper
snapshot_sha256: 7efda6b0953b190519932689c85b22199c640d39809200e0e69c57d25bc2dfdd
ingested: "2026-12-19"
type: types/ingest-report.md
tags: [evaluation, llm-reliability]
domains: [over-editing, coding-agents, patch-minimality, delta-debugging]
---

# Ingest: How Much Do Coding Agents Over-Edit, and Why? Unneeded Edits in Agent Patches

## Classification

An empirical software-engineering study with a stated method, five research questions, bootstrap confidence intervals, and an appendix of pre-registered hypotheses with their outcomes and deviations. It is an arXiv v1 preprint dated 25 November 2026, with no peer-review signal.
Author: Aakash Goel, Benjamin Steenhoek and Yu Hu, all at Microsoft. The main results use GitHub Copilot CLI, a Microsoft-owned harness, and the authors had run access to trajectories that are not public.

## Summary

The paper asks whether the larger patches that coding agents produce are over-editing. Its method, Delta Residue Attribution (DRA), replays a resolved trajectory, splits the final patch into units (contiguous blocks of changed lines), traces each unit to the step that last wrote it, reverts each unit alone, and reruns the task tests. A unit is "needed" if the tests then fail. The share of needed code units is NPcode. The study covers 7,660 resolved Copilot CLI patches from 18 models on SWE-bench Verified (6,728) and DeepSWE (932), and grades developer patches the same way. Agent patches change 2.33 times as many lines as developer patches on SWE-bench Verified, but 61% of the extra edits are test-file edits and 13% documentation; on DeepSWE 58% are code. Under the task tests, agents' mean NPcode is 0.887 against 0.864 for developers, so about 11% of agent code units are unneeded, and behavioral probes find that 89% of those change behavior. This comparison depends on the oracle: under a probe-strengthened oracle the agent-minus-developer gap flips from +2.3 to −4.5 percentage points. Only 154 of 3,987 unneeded code units come from debug steps; fix steps write 83%. Code necessity differs by model, is uncorrelated with resolve rate on SWE-bench Verified (Spearman −0.10) and negatively correlated on DeepSWE (−0.59). Two post-generation cleanups trade off: self-audit has 65.7% precision and 35.5% recall; pruning with the agent's own tests plus regression tests has 46.3% precision and 67.3% recall on the 2,495 eligible patches, and 89.1% of those still resolve. All results hold inside one decomposition: line-block units, single-unit reversion, resolved patches only, and one harness.

## Contribution assessment (our opinion)

The problem matters: patch size is the usual evidence for over-editing, and the remedy differs depending on whether the excess is tests, debugging leftovers or code written into the fix. We think the most durable contribution is the measurement design, not the headline comparison. Grading each unit by counterfactual removal, grading developer patches with the same oracle, and reporting the result under three oracles let the paper criticise its own metric: the task tests call 33% of developer code units unneeded, which shows the oracle is weak before any agent is judged. The finding that debug steps leave almost no code residue eliminates one plausible explanation and redirects attention to fix-writing, though it rests on LLM role labels with no human audit. The claim that agents' code is "at least as necessary as developers'" is the weakest part, because its sign depends on the oracle. The cleanup results are a useful first measurement of a precision-recall trade-off, but the pruning arm applies to about a third of patches and breaks about one in nine. Originality is hard for us to judge; the paper positions itself against reference-patch and patch-size measures, and we know of no earlier block-level necessity study with trajectory provenance, but we did not survey the literature. Reporting the pre-registered hypotheses, including the one whose support depends on a changed statistic and the three left unconfirmed or not run, raises our confidence in the reporting more than in any single number.

## Quotes

> On average, 11% of an agent patch’s code units on SWE-bench Verified are
> still unneeded, and 89% of those change behavior.
> --- `kb/sources/.snapshots/coding-agents-over-edit-unneeded-edits-study.md` @ `sha256:7efda6b0953b190519932689c85b22199c640d39809200e0e69c57d25bc2dfdd` — abstract

> The task-test oracle Otest runs the SWE-bench
> FAIL_TO_PASS and PASS_TO_PASS tests (Jimenez et al., 2024) (on DeepSWE, the task’s own tests). We
> analyze only resolved patches, so O(ST ) = 1. A unit is needed for O if reverting it causes rejection (nO (u) = 1,
> written NEEDED), and unneeded otherwise (nO (u) = 0, written UNNEEDED).
> --- `kb/sources/.snapshots/coding-agents-over-edit-unneeded-edits-study.md` @ `sha256:7efda6b0953b190519932689c85b22199c640d39809200e0e69c57d25bc2dfdd` — Section 3.1, Definitions

> Unneeded code is an unneeded unit in a code file; units in test files are graded
> separately (Section 3.2). NP inherits the oracle’s blind spots: a unit that the tests do not need may still serve
> the developer’s intent (Smith et al., 2015). We therefore treat the share of unneeded units as an upper bound
> on true excess, and we compare agents with developer patches graded the same way
> --- `kb/sources/.snapshots/coding-agents-over-edit-unneeded-edits-study.md` @ `sha256:7efda6b0953b190519932689c85b22199c640d39809200e0e69c57d25bc2dfdd` — Section 3.1, Definitions

> On SWE-bench Verified, among the 3,987 unneeded code units, the behavioral probes (run on 3,559 unneeded
> agent units) show that 89% change behavior, for example by raising or swallowing an exception on nearby
> inputs. The other 11% are inert guards or duplicate checks (Appendix C.1).
> --- `kb/sources/.snapshots/coding-agents-over-edit-unneeded-edits-study.md` @ `sha256:7efda6b0953b190519932689c85b22199c640d39809200e0e69c57d25bc2dfdd` — RQ2 results

## Connections Found

The source is a measured coding-agent case for the KB's notes on what a passing check establishes. Every analysed patch passes its benchmark tests, yet about one code unit in nine can be removed without failing them, and most of those units change behavior. That is evidence for [a check can pass without testing what the user needs](../theory/exact-implementation-does-not-validate-a-requirement.md): resolution shows the patch meets the test requirement, not that it contains only what the issue needs. The same data gives [Oracle strength spectrum](../theory/oracle-strength-spectrum.md) a concrete case where the verdict's sign depends on the oracle. The agent-minus-developer gap is +2.3 points under the task tests, −4.5 under the strengthened oracle and +0.8 under the live-behavior oracle.

The source bears on [Weakly discriminated qualities tend to be underselected](../theory/weakly-discriminated-qualities-tend-to-be-underselected.md) as observation consistent with the conjecture, not a test of it. Necessity is a quality the task tests discriminate weakly, and it varies by model independently of resolve rate on SWE-bench Verified. The study does not vary selection pressure, and the task tests were hidden from the agents, so they were not the operative oracle during generation.

For the open question [How could we build maintainability oracles for agentic development?](../theory/questions/how-could-we-build-maintainability-oracles-for-agentic-development.md), the source exercises several candidate evidence surfaces on real patches: mutation testing, LLM-written differential probes, a developer baseline graded by the same oracle, and necessity by reversion. The paper's "necessity" is not maintainability; it measures whether stated tests need a unit. For [How do we fight bloat in agent-produced systems?](../theory/questions/how-do-we-fight-bloat-in-agent-produced-systems.md), it quantifies code bloat in agent output and measures two removal methods, within resolved Python patches from one harness. It answers only the code half of that question. It also gives a count for one cross-boundary case the question names, tests locking in incidental behavior.

Two source-to-source comparisons are worth keeping. Compared with [Zeller's delta debugging paper](./zeller-yesterday-my-program-worked-delta-debugging.ingest.md) on what a reduction oracle needs, DRA borrows 1-minimality but reverts units one at a time with no interference handling, and its limitations concede that jointly needed units can mislead. The study cites the 2002 Zeller and Hildebrandt paper, not the 1999 one ingested here. Compared with the [SWE-bench Science full paper](./swe-bench-science-arxiv-2608-19799.ingest.md) on what visible benchmark success hides, both separate task-test success from a stricter standard; SWE-bench Science uses private scientific cases, and this study uses counterfactual reversion plus probes and reports pre-registered hypotheses with deviations.

- [A check can pass without testing what the user needs](../theory/exact-implementation-does-not-validate-a-requirement.md) — is-evidence-for: resolved patches carry behavior-changing code the passing tests do not need
- [Oracle strength spectrum](../theory/oracle-strength-spectrum.md) — is-evidence-for: the agent-versus-developer verdict changes sign across three oracles
- [Weakly discriminated qualities tend to be underselected](../theory/weakly-discriminated-qualities-tend-to-be-underselected.md) — is-evidence-for: observational only; necessity is weakly discriminated by task tests and does not track resolve rate
- [How could we build maintainability oracles for agentic development?](../theory/questions/how-could-we-build-maintainability-oracles-for-agentic-development.md) — is-evidence-for: measured use of mutation testing, differential probes and a same-oracle developer baseline
- [How do we fight bloat in agent-produced systems?](../theory/questions/how-do-we-fight-bloat-in-agent-produced-systems.md) — is-evidence-for: quantified code bloat and the self-audit versus test-pruning trade-off, code only
- [Zeller, Yesterday my program worked](./zeller-yesterday-my-program-worked-delta-debugging.ingest.md) — compares-with: what a reduction oracle needs; DRA skips interference handling
- [SWE-bench Science full paper](./swe-bench-science-arxiv-2608-19799.ingest.md) — compares-with: what visible benchmark success hides

## Extractable Value

1. **A same-oracle baseline calibrates the oracle before it judges the candidate.** Grading developer patches with the task tests shows the tests call 33% of developer code units unneeded. The paper treats the share of unneeded units as an upper bound for that reason and says the oracle and the baseline are "part of the metric". This reaches beyond code: any removal-based check of necessity inherits the blind spots of the check it reruns. [quick-win]
2. **The comparison's sign depends on the oracle, and the strengthened oracle is not symmetric.** The gap is +2.3 points under the task tests, −4.5 under O+ and +0.8 under the live-behavior oracle. Our reading of the O+ definition: a unit is rescued when its reversion makes the same behavioral change as the developer patch, so every behavior-changing developer unit is rescued (363 of 432 probed), while an agent unit is rescued only when it agrees with the developer (1,263 of 3,559). O+ therefore measures agreement with a reference patch for agents. This is a concrete case for the oracle-strength note. [quick-win]
3. **Agent-written tests lock in unneeded code.** In the paper's oracle-guided simulation over 6,724 patches, 617 of 2,717 unneeded code units (22.7%) survive pruning because the agent's own tests require them. Among test-editing patches with unneeded code, 37.8% of test units reference symbols unique to that code. This is measured support for the "tests locking in incidental behavior" item in the bloat question, within the tested decomposition. [quick-win]
4. **Self-audit and test-based pruning fail differently.** On resolved SWE-bench Verified patches, self-audit is precise but misses about two thirds of unneeded code and breaks 1.8% of patches. Pruning with the agent's and repository's tests finds about two thirds but breaks 10.9% of the eligible patches. Intersecting both raises precision to 67.7% with 98.3% of patches still passing, at 27.1% recall. Neither is a safe automatic gate at these rates. The result is bound to line-block units, one harness and Python tasks. [just-a-reference]
5. **Excess is written while building the fix, not left over from debugging.** Debug steps write 154 of 3,987 unneeded code units, and stopping at the first green run barely changes NPcode (0.700 to 0.710). If this holds, cleanup instructions aimed at scratch work target the wrong step. It rests on LLM role labels and on attributing each unit to the latest step that touched it. [just-a-reference]
6. **Size is a poor proxy for excess.** Counting test edits as unneeded makes the all-unit measure track how many tests a model writes. The same caution applies to judging KB bloat by word or file count; the bloat question already says to target zero-structure expansion and not word count. [just-a-reference]
7. **Pre-registration with reported deviations as a reporting pattern.** The appendix states that the debug-share conclusion "rests on switching" statistics, that the validity hypothesis is not confirmed without human labels, and that two intervention hypotheses were not run. This is a usable model for stating which conclusions depend on a post-hoc change. [just-a-reference]

## Limitations (our opinion)

In our opinion the paper supports bounded claims about resolved Copilot CLI patches on two benchmarks, and its central comparative claim is weaker than the abstract suggests.

- **The headline comparison is oracle-relative.** "At least as necessary as developers" holds under the task tests, which misjudge a third of developer code. Under O+ twelve models fall below developers and none above; under the live-behavior oracle fourteen are above. We read O+ as structurally favoring developers, as described above. No oracle here answers whether a reviewer would remove a flagged unit; the human labeling stage was prepared and not run. Consistent with [a check can pass without testing what the user needs](../theory/exact-implementation-does-not-validate-a-requirement.md), "unneeded under the tests" is a requirement-level result, not a judgment of the objective.
- **The unit decomposition is fixed and coarser than planned.** The registered plan used statement-level units with dependency closure; the study uses contiguous line blocks. A single-code-unit patch has NPcode of 1 by definition, and such patches are 50% of developer patches and 62% of Claude Sonnet 5's. Units are reverted one at a time, so jointly unneeded or jointly needed groups are misjudged, the case [Zeller's paper](./zeller-yesterday-my-program-worked-delta-debugging.ingest.md) treats as interference. The multi-unit and line-weighted checks preserve the model ranking but do not compare alternative unit definitions.
- **LLM judges supply the role labels and the probes.** Both come from GPT-6.1 Sol, a model in the evaluated pool. Role labels were checked only against a second LLM (κ = 0.69; 0.55 for debug versus non-debug). The two judges disagree on the behavior-changing share (89% versus 81%, κ = 0.53). No human audit exists.
- **Selection on success.** Only resolved patches with exactly replayable trajectories are analysed, and each model is graded on its own resolved tasks. Task fixed effects address task mix, not what over-editing looks like in failed attempts.
- **Cleanup evidence is narrower than the summary numbers.** Pruning applies to 2,495 of 6,724 patches, of which 1,468 are single-code-unit patches where nothing can be pruned. The self-audit used sibling models for three of the audited models. The in-loop interventions (revert-on-reject, pre-submit audit) were written and not run, so the statement that in-loop cleanup would have little to remove is an inference.
- **The DeepSWE reversal is thin.** The negative correlation with resolve rate rests on 17 models, a third of DeepSWE patches contain a unit without provenance, and the developer baseline there is 0.785, which marks a weaker oracle. The paper offers no mechanism for the reversal.
- **Generalization.** The main results use one harness; other harnesses are compared on final patches only, with few models. SWE-bench Verified is Python-only and may be contaminated. The training recommendation (drop test-unneeded units from fine-tuning trajectories) is untested here, and by the paper's own probe results it would also drop the roughly 35% of flagged units that match the developer's behavior.
- **Our inspection.** We read the preprint only. We inspected no code, data or trajectories and reproduced nothing; the Copilot CLI trajectories are not public.

## Recommended Next Action

Add this ingest to [Oracle strength spectrum](../theory/oracle-strength-spectrum.md) as a worked case where one set of patches gets opposite agent-versus-developer verdicts under three oracles, stating that the task-test oracle calls 33% of developer code unneeded and that the strengthened oracle rescues developer and agent units by different rules.
