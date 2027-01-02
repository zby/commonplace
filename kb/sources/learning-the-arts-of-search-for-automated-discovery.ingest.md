---
description: "ARTS uses execution logs to decide which ML hypotheses deserve another trial. Its search traces show how a diagnosis can redirect a retry; its training results do not isolate memory for past failures."
source: https://arxiv.org/abs/2606.21891
captured: "2026-12-24"
capture: pdftotext
capture_scope: full-source
genre: scientific-paper
snapshot_sha256: dff4c206ce179ad446002b8aa57528ab4dafc367556d63a46a2788f17c2f8a35
ingested: "2026-12-24"
type: types/ingest-report.md
domains: [ARTS, MLGym, MLEBench, test-time training]
tags: [improvement-loop, self-improving-systems, learning-theory, continual-learning, trace-learning, context-engineering, evaluation]
learning_claims: true
---

# Ingest: Learning the ARTS of Search for Automated Discovery

## Classification

This [research preprint](https://arxiv.org/abs/2606.21891) specifies two search algorithms and reports benchmark comparisons, component ablations and annotated experiment histories. Gurusha Juneja and colleagues at UC Santa Barbara and Université de Montréal/Mila include Deepak Nathani and William Yang Wang, coauthors of the MLGym benchmark used here.

## Summary

A poor score can mean that the proposed experiment never got a fair test. In Agentic Reasoning for Tree Search (ARTS), a scientist model inspects earlier code and logs, chooses where to resume search and proposes alternatives. An external sampler picks a proposal for a separate coding agent to implement and validate. Across 22 MLGym and MLEBench tasks, the authors report a 15.3% relative gain in mean normalized score over the strongest baseline under an eight-hour budget. That comparison varies the reasoning model as well as the search procedure. A second variant, ARTS*, trains a smaller scientist during search. It improves on untrained Qwen3-4B on average in MLGym, but the comparison does not establish that the model remembered particular experiments.

## Contribution assessment (our opinion)

When a trial takes hours, deciding whether to repeat it can matter as much as generating a new idea. Relative to the score-guided methods tested, the promising contribution is to let the agent that diagnoses an execution also decide which earlier experiment to extend. The annotated retries make that mechanism plausible and the benchmark results make the combined system worth investigating. The stronger claim that diagnosis explains its advantage remains open: better initial proposals or broader sampling could also produce better final scores.

## Quotes

> It can inspect any existing node to learn about the prior explored hypothesis, execution errors, and performance. Using this information, the scientist "reasons" to select the node for expansion and generates the next hypothesis. This reasoning let’s scientist judge if a poor score is the outcome of a fundamental limitation in the hypothesis or a correctable fault in its execution.
> --- `kb/sources/.snapshots/learning-the-arts-of-search-for-automated-discovery.md:98-102` @ `sha256:dff4c206ce179ad446002b8aa57528ab4dafc367556d63a46a2788f17c2f8a35`

> Figure 7: MetaMaze search trees. ARTS (top, 7 nodes) recovers from a config-truncation crash via failure attribution, then climbs 15.73 → 48.57 on a pure-MLP path – the scientist explicitly identifies recurrent memory as the missing axis at steps 2, 3 and 5 but the verbalized sampler always selects a cheaper alternative.
> --- `kb/sources/.snapshots/learning-the-arts-of-search-for-automated-discovery.md` @ `sha256:dff4c206ce179ad446002b8aa57528ab4dafc367556d63a46a2788f17c2f8a35` — Fig. 7, MetaMaze

> The o3 sampler verbalises LSTM/GRU at every step and selects it at step 1 and step 8, but the executor falls back to hp tuning each time
> --- `kb/sources/.snapshots/learning-the-arts-of-search-for-automated-discovery.md` @ `sha256:dff4c206ce179ad446002b8aa57528ab4dafc367556d63a46a2788f17c2f8a35` — Fig. 9, ARTS-o3, conflicting account

> AIRA picks LSTM at depth 1 (48.04) and never refines it. ARTS-o3 recovers from a crash via failure attribution and climbs 15.7 → 48.57 on an MLP path, but never lands LSTM. ARTS+TTT commits to the recurrent direction and reaches 53.0.
> --- `kb/sources/.snapshots/learning-the-arts-of-search-for-automated-discovery.md` @ `sha256:dff4c206ce179ad446002b8aa57528ab4dafc367556d63a46a2788f17c2f8a35` — Fig. 9, comparison

> step 0 INSPECT NONE: flatten_3d=True destroys walls/goal geometry (every 2D maze slice is vectorised before the network sees it) → add a CNN encoder [root] flatten_3d=True + MLP PPO baseline, reward 15.73 [root_0, hp] config.yaml truncated + num_train_steps= 108 , XLA crash, no score step 1 post-mortem READ src/config.yaml, src/networks.py: root_0 has no validate output to INSPECT; the only diffs vs. baseline are truncated config and num_train_steps= 108 – the CNN idea was never actually tested → implementation error, not idea failure [root_1, arch] restored steps + CNN preserving maze geometry, reward 23.03 failure-attribution decision: keep the CNN hypothesis alive; restore num_train_steps= 10M and the original config
> --- `kb/sources/.snapshots/learning-the-arts-of-search-for-automated-discovery.md` @ `sha256:dff4c206ce179ad446002b8aa57528ab4dafc367556d63a46a2788f17c2f8a35` — Fig. 7, steps 0–1, the encoder retry

## Connections Found

ARTS illustrates how [diagnostic evidence](../theory/diagnostic-richness-constrains-outer-loop-learning-quality.md) can change [a later branch decision](../theory/failure-explanation-changes-later-branch-decisions.md). In the MetaMaze run in Figure 7, a crash left no validation output. Reading the configuration revealed a truncated file and a changed training budget. The scientist treated the proposed convolutional encoder as untested. The next attempt restored the settings and ran the encoder. The informative step was preserving the proposal while changing its test, not simply revisiting a low-ranked branch. The trace shows the sequence, not what the same agent would have done without the diagnosis.

## Learning Claims (our opinion)

ARTS shows the scientist a compact tree of identifiers, hypotheses and scores. It can fetch individual executions rather than reread the entire history. It also writes short, nonduplicate observations linking evidence to an inference for later calls. ARTS* adds a different path: groups of eight trials supply rewards based on validation outcomes, with a positive reward at or above the tree's 70th percentile. Group relative policy optimization (GRPO) updates low-rank adapters in the scientist, changing how it chooses parents and proposes experiments. The reward rates the executed result, not the accuracy of the scientist's explanation.

The reported APTOS retry (Appendix G.2) illustrates the [four theory-builder conditions](../theory/definitions/theory-builder.md) within one search:

- **Localized content.** The plan identifies a pretrained backbone and a fine-tuning schedule separately. The scientist can question the schedule while retaining the backbone.
- **Consumption.** The first run implements end-to-end tuning at the proposed high learning rate. This is evidence of use beyond merely listing the candidate.
- **Content-directed criticism.** Training loss fell while the validation metric stayed at zero. The scientist conjectured that aggressive tuning had destroyed useful pretrained features. That diagnosis yields a different test from rejecting the backbone, though the curves alone do not settle the cause.
- **Iteration.** The next trial kept the backbone, trained only the classifier head first and then unfroze the backbone at a lower rate. The validation metric rose from 0 to 0.92. The retry tests the revised schedule as a package, not which change mattered.

These episodes support learning within a run: retained evidence shaped later actions. They do not establish which memory entry was necessary. The adapter update can also change behavior without making any particular diagnosis separately identifiable in the weights. On MLGym the authors report mean normalized scores of 0.72 without training and 1.01 with training for Qwen3-4B. This supports improved search results under the training setup, not improved capacity on a fresh problem. Training changes choices [within a fixed division of work](../theory/learning-inside-a-fixed-decomposition-inherits-its-mistakes.md): the scientist can redirect experiments but cannot replace the executor, redefine validation or change how the sampler draws a proposal. Neither path establishes transfer across runs.

## Extractable Value

1. **Check whether the intended change reached the test.** In a KB revision trace, compare the proposed change with the actual edit and the evidence the reviewer saw. A missing edit calls for a different retry from an edit that reached review and failed on its merits. ARTS supplies examples of the distinction, not a measured benefit for KB review. [quick-win]
2. **Test what a short lesson adds when the original evidence remains available.** Removing ARTS's editable memory while retaining inspection lowered normalized scores on HMS and Kuzushiji (Table 6). For a KB analogue, compare later branch choices with and without a short diagnosis while giving both agents the same access to the underlying records. This tests the added cue, not whether a summary can replace the records. [experiment]

## Limitations (our opinion)

The main comparison averages the best validation score from three runs per task. The executor, sandbox and time limit are shared, but ARTS uses o3 for reasoning where unsplit baselines use Gemini 3 Flash for both roles. Table 6 varies audit, sampling, memory and initial breadth on two tasks. It does not switch only the rule linking a diagnosis to a retry. The active-search prompt in Appendix K.2 mandates investigation for regressions greater than 20%, a narrower rule than Appendix G.4's account of classifying every regression.

The MetaMaze evidence does not locate where the recurrent-policy proposal was lost. Section 6.2 describes ARTS reaching 53 with an LSTM; Table 2 assigns 53 to trained Qwen, and Figure 7 shows an o3 run reaching 48.57 without executing an LSTM. Figure 9 alternately attributes the omission to sampling and to the executor substituting another change. It lacks comparable per-step records for the trained run. Remembering the idea, selecting it and implementing it are distinct explanations for the difference.

The reported inference savings are not total cost savings. Appendix I budgets 24 GPU-hours per training run versus eight for inference-only runs. Without a matched comparison varying access to old history, the gains could reflect a better policy for the current task rather than recovery of information lost from context.

## Recommended Next Action

Add the MetaMaze configuration-crash retry from Figure 7 to [the failure-explanation note](../theory/failure-explanation-changes-later-branch-decisions.md) as a worked example of preserving an untested proposal by changing its next test.
