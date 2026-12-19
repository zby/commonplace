---
description: "Queen's preprint measures code that resolved SWE-bench patches keep after developers removed it; a deletion-sensitive check cuts resolution, but most audited tasks admit a repair that keeps the code"
source: https://arxiv.org/abs/2607.28887
captured: "2026-12-19"
capture: pdftotext
capture_scope: full-source
genre: scientific-paper
snapshot_sha256: 31f7568535816bd5d9f657387f2061afaa12a69c6ac88a616cd7fcd37d5b00b9
ingested: "2026-12-19"
type: types/ingest-report.md
tags: [evaluation, llm-reliability]
domains: [deletion-avoidance, coding-agents, swe-bench, code-editing-benchmarks]
---

# Ingest: To Add Is Machine, To Delete Is Human: Deletion Avoidance in LLM Code Editing

## Classification

An empirical software-engineering preprint (arXiv v2, 15 December 2026) with four linked studies: a patch-comparison measurement, a retrofitted evaluation, a new benchmark with a prompt ablation, and a post-training pilot. It reports methods, tables and its own limits, so it is read as a scientific paper.
Author: Ebrahimi, Hasan, Bhatia, Rajbahadur and Hassan, School of Computing, Queen's University. The group publishes on mining software repositories and code-editing benchmark audits. The data link names an AAAI-27 submission; no peer review is recorded in the capture. The pilot uses a model from the authors' industrial setting.

## Summary

The paper defines deletion avoidance as observable patch behavior: a model keeps code that the developer's repair removed. On 197 SWE-bench Verified tasks that five OpenHands-based leaderboard submissions all solve, mean deletion recall against the developer patch is 65.2% to 71.7%. The models edit the right file for over 92% of developer-deleted lines but remove the exact line in 44.6% to 51.6% of cases. An LLM classifier labels 29.0% of passing task–model pairs Guard-and-Go, meaning the removed logic stays and a condition or bypass is added around it. The authors then hold patches fixed and add a source-level check that fails when a chosen deletion target remains: across 34 deletion-heavy tasks and four newer models, resolution falls from 63.2% to 41.9%. Their own audit finds that only 7 of those 34 issues require the deletion; the other 27 admit a repair that keeps the target. CanItDelete, 200 single-file tasks whose whole reference edit is deletion, gives 18.0% to 79.0% success across twelve models. A four-step prompt ladder shows that an explicit "delete, no workarounds" instruction barely moves success, while exact line spans help every model and expose a second failure, deleting past the boundary. A single 7B-model pilot with 0.7% extra deletion-focused training tokens reduces incomplete deletion by 13.9 points and raises its SWE-bench Verified score by 5.3 points.

## Contribution assessment (our opinion)

The problem is important: test-passing agent patches that maintainers would not merge are a known gap, and the paper turns one suspected contributor into a measurable behavior. Our guess is that the most durable contributions are the measurement design and the instruments, not the headline rates. The file, scope and line decomposition rules out wrong-file localization as the whole explanation. The paired retrofit changes only the acceptance criterion, so its 21.3-point drop is cleanly attributable to the criterion. The CanItDelete outcome split (incomplete deletion versus complete deletion with an invalid edit) shows what a single pass rate hides. The paper also criticizes its own claim: the 27-of-34 audit and the finding that 37 of 57 audited Guard-and-Go patches repaired the issue another way both narrow "avoidance" from an error rate to a divergence from one reference. That narrowing bounds the central claim without undermining it. The causal reading is weaker. "Control rather than capability" and "undertrained" are conjectures that survive these tests but were not compared against rivals: there are no complexity-matched addition or replacement tasks, and the pilot has no equal-budget control. We do not know the prior literature well enough to judge priority; the paper's own related-work section says earlier studies used synthetic or adjacent settings. Likely significance is moderate to high as an evaluation tool, and tentative as an account of why models retain code.

## Quotes

> We identify a recurring pattern, Guard-and-Go, in an estimated 29.0% of passing patches: models retain developer-removed code behind guards or fallbacks.
> --- `kb/sources/.snapshots/deletion-avoidance-llm-code-editing.md` @ `sha256:31f7568535816bd5d9f657387f2061afaa12a69c6ac88a616cd7fcd37d5b00b9` — abstract

> An LLM-based classifier, MiniMax-M2.7, assigns each task–model pair one of three labels. Delete-and-Replace removes or replaces most of the developer-removed logic. Guard-and-Go retains that logic and introduces a condition or bypass around it.
> --- `kb/sources/.snapshots/deletion-avoidance-llm-code-editing.md` @ `sha256:31f7568535816bd5d9f657387f2061afaa12a69c6ac88a616cd7fcd37d5b00b9` — label definition, section "Models Substitute Added Control Flow for Removal"

> Among the 1,703 passing pairs, 494 (29.0%) retain the logic the developer removed and route execution around it (Table 2).
> --- `kb/sources/.snapshots/deletion-avoidance-llm-code-editing.md` @ `sha256:31f7568535816bd5d9f657387f2061afaa12a69c6ac88a616cd7fcd37d5b00b9` — counts behind the rate

## Connections Found

The source's role in the KB is an empirical case about what a passing check establishes for agent-written code, with a built-in counterweight.

Its clearest contribution is to [A check can pass without testing what the user needs](../theory/exact-implementation-does-not-validate-a-requirement.md). Of 86 attempts that passed the original suites, 29 kept a validated deletion target. The tests never required the removal, so the requirement the tests encode differs from the requirement the developer patch met. The paper's audit keeps this a requirement gap and not only a model defect: 27 of 34 issues admit a repair that keeps the target. The same paired comparison is a worked case for [Oracle strength spectrum](../theory/oracle-strength-spectrum.md): patches are fixed, the oracle changes, and the verdict moves from 63.2% to 41.9%. That note's caution applies directly, because checking target absence reliably does not make target absence the right goal.

The source is weaker, observational support for [Weakly discriminated qualities tend to be underselected](../theory/weakly-discriminated-qualities-tend-to-be-underselected.md). Complete removal is a quality the original tests barely discriminate, and retained code is common in accepted patches. The paper does not test the selection mechanism; it hypothesizes it in one paragraph.

Guard-and-Go is a measured instance of the additive default described in [Project-theory possession requires comparing new demands with existing organization](../theory/project-theory-relates-new-demands-to-existing-organization.md). The dominant form, Retained Path as Live Fallback, is 40.2% of typed pairs. The paper does not vary any project theory or assimilation step, so it documents the default and does not test the note's remedy. It also supplies evidence items for two standing questions: [How do we fight bloat in agent-produced systems?](../theory/questions/how-do-we-fight-bloat-in-agent-produced-systems.md) (passing Guard-and-Go patches are larger than the developer patch in 61.1% of pairs) and [How could we build maintainability oracles for agentic development?](../theory/questions/how-could-we-build-maintainability-oracles-for-agentic-development.md) (a validated source-level deletion check, which measures agreement with a reference patch and not maintainability).

Among sources, it compares with [Ingest: How Much Do Coding Agents Over-Edit, and Why?](./coding-agents-over-edit-unneeded-edits-study.ingest.md) on what a resolved SWE-bench Verified patch hides. That study finds added code the tests do not need; this one finds developer-removed code that stays. In both, the verdict depends on the oracle chosen. It also compares with [Ingest: What requirements don't you have?](./sean-goedecke-what-requirements-dont-you-have.ingest.md) on remedies for agents acting through added guards: Goedecke proposes stated tolerances and scope review, while here an explicit no-workaround instruction changed success by only −4.1 to +1.2 points on single-file deletion tasks.

Terminology: the paper's "over-deletion" and "invalid edit" are evaluator categories for edits that remove the target and then change more. Its "undertrained" refers to model post-training data, not to anything a KB retains.

## Extractable Value

1. **A stricter check can lower a pass rate without showing the earlier passes were wrong.** The retrofit drops resolution by 21.3 points on 34 deletion-heavy tasks, with patches held fixed, yet the authors' audit finds only 7 of the 34 issues require the deletion. This is a compact case for separating oracle reliability from target validity, and it carries its own bound: the check is derived from the developer patch, and the 34 tasks are deletion-heavy by construction. [quick-win]

2. **An outcome partition shows what kind of progress a pass rate records.** CanItDelete splits failures into incomplete deletion and complete deletion with an invalid edit. Along the GPT line, incomplete deletions fall from 114 to 20 while invalid edits after complete removal rise from 14 to 32. The result holds inside this benchmark's decomposition: single-file, deletion-only tasks selected as the 200 structurally hardest, with a deterministic evaluator. It transfers as a method for any evaluation where an intervention may trade one failure for another. [quick-win]

3. **A cumulative cue ladder localizes a failure to intent, search or boundary.** Each mode adds one cue on the same 173 tasks. An explicit complete-removal instruction that forbids guards and fallbacks changes success by −4.1 to +1.2 points; region pointers help three of five models; exact spans raise success by 8.7 to 31.8 points. For this task format, stating the intent more firmly was not the effective lever. The ladder varies only the prompt cue; it does not vary the task format, the model's edit interface or the instruction length. [experiment]

4. **Guard-and-Go as a named, typed form of additive substitution.** Ten structural forms with definitions, led by Retained Path as Live Fallback (221 of 550 typed pairs). The labels come from an LLM classifier on one fixed scaffold; in a human audit of 57 typed pairs, 37 repaired the issue another way, with 2.4 times the branching of the developer patch. The vocabulary is useful for review prompts and for the bloat question; the 29.0% rate is not an error rate. [just-a-reference]

5. **Removing one failure exposed its neighbor in every intervention tried.** Exact spans cut retention but leave GPT-5.6 Sol at 14.5% invalid edits; deletion-focused training converts 13.9 points of incomplete deletion into 7.2 points of success and 6.7 points of complete-but-invalid edits. Two interventions in one paper is thin support for a general claim, so treat this as an observation to watch for. [just-a-reference]

6. **Localization decomposition as a way to rule out a cheap explanation.** Checking each reference deletion at file, enclosing scope and exact line shows a 21.4 to 27.8 point drop after the model has already edited the enclosing scope. The method is reusable wherever "the agent never found it" competes with "the agent found it and did something else". The authors note that editing a scope does not show the model inspected every line in it. [just-a-reference]

## Limitations (our opinion)

The developer patch is a reference, not a specification. Every recall figure in the in-the-wild study measures divergence from one human repair. The paper says so, and its audits show how much this matters: 27 of 34 retrofit issues admit a repair that keeps the target, and only 20 of 57 audited Guard-and-Go patches retained logic the developer had made obsolete. The claim that retained code raises maintenance burden rests on cited prior work and on branching and duplication ratios, not on a maintenance outcome measured here. [Oracle strength spectrum](../theory/oracle-strength-spectrum.md) names this gap: a reliable check of target absence is not evidence that absence was the right target.

Deletion-specificity is not tested. CanItDelete has no complexity-matched addition or replacement tasks, which the authors list as future work. The tasks are the 200 hardest of 74,485 candidates by file length, deleted lines and hunk count, with a median 1,551-line file, 34 deleted lines over 4 hunks, and a median 8-word instruction. A simpler account of many failures is that precise multi-site editing of long files from a terse request is hard in general, and that an 8-word request underdetermines the boundary. The authors' validation says boundaries are recoverable from the file, but that judgment was made by an LLM gate and by an author who also checked the request against the reference deletions, not by a solver blind to them. Instructions were drafted by GPT-5.6 Sol, which is also an evaluated model.

"Control rather than capability" is hard to hold fixed. With exact spans, Claude Opus 4.8 reaches 97.7% while Qwen3-235B still retains target code in 16.2% of tasks, so the residual differs by model in kind as well as size. The explicit-deletion result (little movement) is evidence against an intent-misreading account for these single-file tasks only.

The Guard-and-Go rate depends on LLM labeling. MiniMax-M2.7 assigns strategy labels and the closed subtype codes; open and axial coding were also done by models. Human checks cover 50 pairs for definitional fit and 85 sampled pairs, with agreement on 43 of 57 typed pairs. The in-the-wild sample is five pre-December-2025 submissions on one scaffold, Python non-test files only, with uncontrolled decoding settings.

The training pilot supports little. It is one 7B model with a 6.5% baseline, one training run per arm, and no equal-budget control, so added tokens of any kind are not ruled out. The added data includes 2,821 repository-level repairs produced by a teacher agent and filtered by generated tests. A rival explanation for the 5.3-point SWE-bench Verified gain is therefore distilled repository-repair behavior, not deletion skill. The evidence that the gain concentrates on reference-deletion tasks is a best-run comparison, and 377 of 500 Verified tasks count as reference-deletion tasks, so the contrast group is small. "Undertrained rather than beyond reach" remains a conjecture.

Model names and benchmark states are point-in-time. Prior exposure of evaluated models to the public source files cannot be ruled out, as the authors state.

## Recommended Next Action

Update [How could we build maintainability oracles for agentic development?](../theory/questions/how-could-we-build-maintainability-oracles-for-agentic-development.md) with the deletion-sensitive source check as a worked candidate signal: record how it was validated (fails on the base revision, passes on the developer patch), its 21.3-point effect on fixed patches, and the 7-of-34 audit that shows it measures agreement with a reference repair and not maintainability.
