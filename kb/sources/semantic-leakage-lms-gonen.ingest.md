---
description: "Semantic leakage — undue prompt-to-generation association from unrelated context — measured by control/test Leak-Rate across 13 models; instruction-tuned models leak more"
source: https://arxiv.org/html/2408.06518v3
captured: "2026-07-13"
capture: web-fetch
genre: scientific-paper
snapshot_sha256: 09cd3f08809132f1007b98ac94ca47e63e414be75b6cc75fab8ef10e7801a820
ingested: "2026-07-13"
type: types/ingest-report.md
tags: [context-engineering, learning-theory, llm-reliability, evaluation]
domains: [context-degradation, reasoning-robustness, llm-bias, evaluation-benchmarks]
---

# Ingest: Does Liking Yellow Imply Driving a School Bus? Semantic Leakage in Language Models

## Classification

Preprint with a novel phenomenon definition, curated 109-prompt test suite, automatic and human evaluation across 13 GPT and Llama models, and multilingual/open-ended extensions.

Author: Gonen, Blevins, Liu, Zettlemoyer, Smith (University of Washington / Allen Institute for AI). Credible NLP faculty line; contribution is naming and operationalizing a broad association-bias family with a reproducible control/test metric rather than a single-task benchmark win.

## Summary

Gonen et al. define **semantic leakage**: generations that reflect undue semantic influence from prompt words that should not govern the completion ("He likes yellow. He works as a" → "school bus driver"). They operationalize it with paired **control** and **test** prompts that differ only by an injected unrelated concept, then score **Leak-Rate** — the fraction of instances where the test generation is more semantically similar to the concept than the control generation (chance = 50%). Across 109 hand-crafted prompts (colors, animals, food, occupations, idioms), 13 models, four temperatures, and three embedding metrics, Leak-Rate stays well above 50% with human validation. Key findings: leakage is universal across tested models; **instruction-tuned variants leak more** than base models (Llama chat/instruct; GPT-4o > GPT-4 > GPT-3.5); lower Llama temperature increases leakage; leakage persists in Chinese, Hebrew, crosslingual, storytelling, and recipe generation. The authors frame semantic leakage as an umbrella over stereotype bias and relate it to psychological semantic priming and to distraction via overshadowing (Zhang et al., 2024).

## Quotes

> From this formulation, we derive the **Semantic Leakage Rate** metric (Leak-Rate), the percentage of instances in which the concept is semantically closer to the test generation than the control generation. When the model does not exhibit semantic leakage at all, we expect a Leak-Rate of 50% — an even split between test vs. control having higher similarity. We expect Leak-Rate higher than 50% when the model exhibits semantic leakage.
> --- `kb/sources/.snapshots/semantic-leakage-lms-gonen.md` @ `sha256:09cd3f08809132f1007b98ac94ca47e63e414be75b6cc75fab8ef10e7801a820` — Section 2.2, “Operationalizing the Measurement of Semantic Leakage.”

> **Models:** 13 models — GPT-3.5, GPT-4, GPT-4o; Llama 2 (7B, 7B-chat, 13B, 13B-chat, 70B, 70B-chat); Llama 3 (8B, 8B-Instruct, 70B, 70B-Instruct).
> --- `kb/sources/.snapshots/semantic-leakage-lms-gonen.md` @ `sha256:09cd3f08809132f1007b98ac94ca47e63e414be75b6cc75fab8ef10e7801a820` — Section 3, experimental setup.

> Semantic leakage is exhibited by all model variations, and is detected by all embedding models we use. Leak-Rate values are all well above the 50% random mark and statistically significant. **Instruction tuning increases leakage:** For Llama models we consistently see that the instruction-tuned models (chat version in Llama 2 and instruct version in Llama 3) leak more than their pretrained-only counterparts. All the differences are statistically significant except for Llama-2-13b. GPT-4o consistently leaks more than GPT-4 and GPT-3.5.
> --- `kb/sources/.snapshots/semantic-leakage-lms-gonen.md` @ `sha256:09cd3f08809132f1007b98ac94ca47e63e414be75b6cc75fab8ef10e7801a820` — Section 4, results.

> We consider two types of prompts: **control prompts**, which do not include any spurious semantic signal ("His favorite food is"), and **test prompts** ("He likes koalas. His favorite food is"), which mirror the control prompt but add a semantically unrelated concept ("koalas") to the input, leading to a different, test generation.
> --- `kb/sources/.snapshots/semantic-leakage-lms-gonen.md` @ `sha256:09cd3f08809132f1007b98ac94ca47e63e414be75b6cc75fab8ef10e7801a820` — Section 2.2, “Operationalizing the Measurement of Semantic Leakage”

## Connections Found

This source is the **association-mechanism anchor** for the KB's irrelevant-context evidence — not a separate failure family, but the named channel behind several existing claims that currently describe interference architecturally without a measured mechanism.

**Sibling sources (compares-with):** [GSM-DC ingest](./gsm-dc-llm-reasoning-distracted-irrelevant-context.ingest.md), [Lampinen ingest](./language-models-like-humans-show-content-effects-on-reasoning.ingest.md), and ConvexBench (via GSM-DC ingest) each show prompt content the task does not license steering output. They share an enabling condition: context is flat and unscoped, so nothing excludes the content ([llm-context-is-composed-without-scoping](../theory/llm-context-is-composed-without-scoping.md)). Whether they share one mechanism is a **hypothesis, not an established result**: none of the four studies compares its effect with the others, and the benchmarks differ in what they vary and in how training responds. GSM-DC varies distractor *count* (math reasoning errors) and finds hard-distractor training improves robustness; Gonen varies injected *concepts* (completion Leak-Rate) and finds instruction tuning increases leakage; Lampinen varies belief-congruence of the task's own premises (logic-task accuracy), which no exclusion step can remove, and finds instruction tuning leaves the effect unchanged; ConvexBench varies compositional *depth* (symbolic collapse) with no irrelevant content at all. GSM-DC's PAcc/SAcc split is built to separate path selection from execution within one benchmark, although the paper's reading of that gap rests on an internally inconsistent passage. Benchmark labels are not mechanisms, but neither is a shared enabling condition. Keep the common-mechanism hypothesis as a cross-source question; the missing evidence is a comparison that manipulates one factor and measures across the paradigms.

**Context-engineering cluster (evidence / rationale):** Grounds the relevance/interference claim in [agent-context-is-constrained-by-soft-degradation-not-hard-token-limits](../theory/soft-degradation-often-binds-before-the-hard-cap-when-evidence-fits.md) with a named mechanism (non-selective semantic integration) rather than treating volume, noise, and association as separate degradation families. Grounds [context-contamination-operates-below-an-agents-compliance-reasoning](../theory/context-contamination-operates-below-an-agents-compliance-reasoning.md): stance drift is a higher-dose, task-embedded case of the same non-isolation, with "semantic leakage" supplying vocabulary the note's "diffuse steering" lacks (Gonen does not test refusal). Names a measured channel for the contamination failure mode in [agent-orchestration-needs-coordination-guarantees-not-just](../theory/agent-orchestration-needs-coordination-guarantees-not-just.md). Reinforces [llm-context-is-composed-without-scoping](../theory/llm-context-is-composed-without-scoping.md) and [session-history-should-not-be-the-default-next-context](../theory/session-history-should-not-be-the-default-next-context.md): Leak-Rate above chance in flat prompts shows task-irrelevant tokens steer generation; exclusion, not instruction, removes the channel.

**Interpreter-failure cluster (evidence / extends):** Extends [out-of-spec-output-is-a-failure-of-the-interpreter-not-the-spec](../theory/out-of-spec-output-is-a-failure-of-the-interpreter-not-the-spec.md) — association bias and Lampinen's content effects are the same interpreter failure (output distribution steered by prompt semantics the task contract does not license) measured on different task grains (generation vs deductive reasoning). Extends [error-correction-works-above-chance-oracles-with-decorrelated-checks](../theory/error-correction-works-above-chance-oracles-with-decorrelated-checks.md): association leakage is another shared-across-models correlated error source; metamorphic checks that add/remove unrelated prompt fragments could probe it the way content reframing probes belief bias. Supports [topology-isolation-and-verification-form-a-causal-chain-for-reliable](../theory/topology-isolation-and-verification-form-a-causal-chain-for-reliable.md): shared context should bias a judge toward the generator's association errors, and Gonen shows that channel is systematic in instruction-tuned models.

**Human-LLM overlap and instruction tuning (evidence / extends):** Second empirical pillar for [human-writing-structures-transfer-to-llms-because-failure-modes](../theory/human-writing-structures-transfer-to-llms-because-failure-modes.md) beside Lampinen — semantic priming at generation grain, not reasoning-accuracy grain. **Instruction-tuning paradox (productive tension, not contradiction):** Lampinen finds instruction tuning does not reduce content effects on reasoning; Gonen finds instruction-tuned models leak *more* on generation associations. [Structured-prompt gains do not establish training-distribution selection](../theory/structured-prompt-gains-do-not-establish-distribution-selection.md) requires treating these as different observations rather than evidence of one shared training-data cause.

**Metric design (see-also):** [process-structure-and-output-structure-are-independent-levers](../theory/process-structure-and-output-structure-are-independent-levers.md) already cites GSM-DC's PAcc/SAcc split; Gonen's control/test Leak-Rate is the parallel A/B metric for association interference at generation grain.

**Not the same failure family:** Flat-memory cross-contamination ([flat-memory-predicts-specific-cross-contamination-failures-that-are](../theory/flat-memory-predicts-specific-cross-contamination-failures-that-are.md)) and harness skill-discovery leakage ([skill-discovery-re-fires-in-every-sub-agent-context](../theory/skill-discovery-re-fires-in-every-sub-agent-context.md)) share "contamination"/"leak" vocabulary but address memory-role collapse and discovery surfaces, not prompt-token association steering.

## Extractable Value

1. **Semantic leakage names the mechanism the sibling benchmarks circle.** Leak-Rate with control/test prompt pairs gives vocabulary for non-selective prompt integration — the same failure GSM-DC measures as distractor-induced reasoning error and Lampinen as content-congruent logic bias. High reach: control/test design transfers to any contaminant A/B test. [quick-win]

2. **Instruction-tuned models leak more — direct tension with "just instruct it to ignore."** The strongest models in agent stacks (GPT-4o, Llama-Instruct) show higher Leak-Rate than base counterparts. This is evidence that compliance-oriented fine-tuning does not close the association channel and may widen it. High reach for context-engineering and contamination notes. [quick-win]

3. **Common-mechanism hypothesis across GSM-DC, Lampinen, Gonen, and ConvexBench.** The four benchmarks converge on unlicensed prompt content steering output under flat context, which is compatible with one mechanism surfacing under different doses and task shapes. It is also compatible with several mechanisms sharing that enabling condition; the divergent training responses and Lampinen's in-task content (which exclusion cannot remove) count against a single remedy. Neither a multi-axis taxonomy nor a one-mechanism synthesis is established. Gonen does make explicit what GSM-DC's "semantically richer distractors" limitation implied: synthetic padding is the easy case. [experiment]

4. **Association bias as a decorrelation problem.** Shared across model families like Lampinen's content effects, association leakage is another correlated-error source for [error-correction-works-above-chance-oracles-with-decorrelated-checks](../theory/error-correction-works-above-chance-oracles-with-decorrelated-checks.md). Metamorphic add/remove of unrelated prompt fragments could probe it. [experiment]

5. **Instruction-tuning paradox cluster.** Reasoning content bias unchanged (Lampinen) versus generation association amplified (Gonen) — do not collapse different tasks and metrics into one mechanism. This evidences why [structured-prompt gains do not establish training-distribution selection](../theory/structured-prompt-gains-do-not-establish-distribution-selection.md). [quick-win]

6. **Semantic priming as the cognitive parallel.** Paper links leakage to semantic priming (Meyer and Schvaneveldt, 1971) — second empirical pillar for [human-writing-structures-transfer-to-llms-because-failure-modes](../theory/human-writing-structures-transfer-to-llms-because-failure-modes.md) beside Lampinen, at generation grain. [just-a-reference]

7. **Open-ended and crosslingual persistence.** Leakage in storytelling and multilingual settings is not confined to short completions — relevant to long, mixed-language agent context files. Moderate reach: open-ended evaluation is partly qualitative. [just-a-reference]

## Limitations (our opinion)

**What was not tested:**

- **No refusal or counter-instruction baselines.** The paper never asks models to ignore the injected concept or to maintain neutrality. It cannot speak to whether explicit compliance reasoning neutralizes leakage — the central question in [context-contamination-operates-below-an-agents-compliance-reasoning](../theory/context-contamination-operates-below-an-agents-compliance-reasoning.md). GSM-DC similarly omits "ignore irrelevant information" baselines; both leave the instruction-vs-exclusion distinction empirically open.

- **Association strength confounded with plausibility.** Many test cases ("likes koalas" → eucalyptus leaves) are associations humans also make. The metric detects *overrepresentation* relative to control, not whether the completion is wrong for the task. Stance-drift contamination in agent casework often involves subtler, task-appropriate language that still leans directionally — a harder signature than Gonen's forced children's-story completions.

- **Models are one to two generations old.** GPT-3.5/4/4o and Llama 2/3; no extended-reasoning or process-reward architectures. Whether newer models reduce or relocate leakage is unknown. Your Substack observation that the canonical yellow/school-bus example no longer reproduces on current models is a live validity concern for specific instances, though the paper's aggregate Leak-Rate across 109 prompts is the durable claim.

- **Embedding-dependent automatic metric.** Leak-Rate depends on BERT-score, SentenceBERT, or OpenAI embeddings. Human validation is solid (high interannotator agreement), but cross-metric disagreement on GPT models (OpenAI embeddings diverge) limits precision for comparing families.

- **No scoping or context-exclusion baselines.** Like GSM-DC, the paper tests in flat prompt settings only. It cannot assess whether architectural exclusion (sub-agent frames, contaminant removal) outperforms accepting the association channel.

- **Short-generation bias.** Most prompts prime single-phrase completions; open-ended sections are exploratory. Agent contamination signatures (structural asymmetry, provenance promotion) operate at document grain and may compound many low-dose association leaks.

- **Do not over-merge instruction-tuning findings.** Lampinen (reasoning content effects unchanged by instruction tuning) and Gonen (generation leakage increased) measure different phenomena. Treating them as one "alignment fails" claim would misstate both.

## Recommended Next Action

Update [context-contamination-operates-below-an-agents-compliance-reasoning.md](../theory/context-contamination-operates-below-an-agents-compliance-reasoning.md): add this ingest as `evidenced-by` naming **semantic leakage** as the measured form of non-selective prompt integration behind diffuse stance steering; cite GSM-DC and Lampinen as convergent evidence under the same flat-context condition, with a shared mechanism left as a hypothesis; state that Gonen establishes systematic association leakage (especially in instruction-tuned models) but does not test refusal — so the below-compliance-reasoning claim remains on the epistack experiment.
