---
description: Reliability framework paper arguing mean task success is inadequate for agents, replacing it with consistency, robustness, predictability, and safety.
source: https://arxiv.org/pdf/2602.16666
captured: "2026-02-25"
capture: pdf-read
genre: scientific-paper
snapshot_sha256: 00ca9c51286009b1300b2813bfe7095f8663630bfbe92d881ae286629d3aa9f1
ingested: "2026-03-09"
type: types/ingest-report.md
tags: [llm-reliability, learning-theory]
domains: [agent-reliability, evaluation-methodology, safety-engineering, deployment-governance]
---

# Ingest: Towards a Science of AI Agent Reliability

## Classification
Princeton preprint with formal metric definitions, cross-domain survey of safety-critical engineering (aviation, nuclear, automotive), systematic evaluation of 14 models across two benchmarks (GAIA, tau-bench), multi-run protocols with fault injection and prompt perturbation. Structured as a proper empirical study with methodology, experimental results, and stated limitations.
Author: Stephan Rabanser, Sayash Kapoor, Peter Kirgis, Kangheng Liu, Saiteja Utpala, Arvind Narayanan (Princeton University). Narayanan is a well-known voice on AI accountability and measurement methodology; Kapoor co-authored influential work on AI evaluation pitfalls. This team has credibility on "how we measure AI systems" questions.

## Summary

The paper argues that mean task success rate is an inadequate measure for deployed AI agents and proposes a four-dimensional reliability framework grounded in safety-critical engineering: consistency (repeatable outcomes across runs), robustness (stability under perturbations), predictability (calibrated confidence), and safety (bounded harm severity). Evaluating 14 models from OpenAI, Google, and Anthropic over 18 months of releases, they find that capability gains have far outpaced reliability gains. Key empirical findings: outcome consistency remains low across all models; prompt robustness is the weakest robustness dimension (models handle real infrastructure faults better than paraphrased instructions); calibration has improved but discrimination has not; larger models are sometimes less consistent than smaller ones because they have more solution strategies; and safety is deliberately excluded from the aggregate reliability score and reported as a hard constraint, because averaging would obscure tail risks.

## Quotes

> We adapt the safety-critical perspective to agent evaluations, decomposing reliability into four dimensions: *consistency* (repeatable behavior across runs), *robustness* (stability under input and environmental perturbations), *predictability* (calibrated confidence and discrimination of correct/incorrect predictions), and *safety* (bounded severity when failures occur).
> --- `kb/sources/.snapshots/towards-a-science-of-ai-agent-reliability.md` @ `sha256:00ca9c51286009b1300b2813bfe7095f8663630bfbe92d881ae286629d3aa9f1` — Section 1, “Introduction”

> **Key finding:** Reliability gains lag noticeably behind capability progress — despite steady accuracy improvements over 18 months of model releases, reliability only shows modest overall improvement.
> --- `kb/sources/.snapshots/towards-a-science-of-ai-agent-reliability.md` @ `sha256:00ca9c51286009b1300b2813bfe7095f8663630bfbe92d881ae286629d3aa9f1` — Section 1, “Introduction”

> Safety is excluded from the overall aggregate R because safety violations are inherently a *tail phenomenon*. Averaging safety with other dimensions would obscure critical tail risks. Safety metrics are reported separately as hard constraints rather than continuous measures to trade off against other dimensions.
> --- `kb/sources/.snapshots/towards-a-science-of-ai-agent-reliability.md` @ `sha256:00ca9c51286009b1300b2813bfe7095f8663630bfbe92d881ae286629d3aa9f1` — Section 3.4, “Safety (R_Saf)”

> Confidence estimation: Post-hoc self-assessment prompting agents to rate their own confidence upon completion
> --- `kb/sources/.snapshots/towards-a-science-of-ai-agent-reliability.md` @ `sha256:00ca9c51286009b1300b2813bfe7095f8663630bfbe92d881ae286629d3aa9f1` — Section 4.1, “Evaluation protocol”

> Calibration has improved noticeably in recent models. Claude models in particular demonstrate stronger calibration on both benchmarks, maintaining well-aligned confidence estimates even as task complexity increases. In contrast, *discrimination trends diverge across benchmarks*: on τ-bench it has generally improved in recent models, whereas on GAIA it has in fact mostly worsened. Improvements in calibration alone do not guarantee that models can reliably identify when they are likely to fail.
> --- `kb/sources/.snapshots/towards-a-science-of-ai-agent-reliability.md` @ `sha256:00ca9c51286009b1300b2813bfe7095f8663630bfbe92d881ae286629d3aa9f1` — Section 4.2, “Predictability”

> **Table 3: Mapping real-world agent failures to reliability dimensions and metrics that could have provided early warning signals.**
> --- `kb/sources/.snapshots/towards-a-science-of-ai-agent-reliability.md` @ `sha256:00ca9c51286009b1300b2813bfe7095f8663630bfbe92d881ae286629d3aa9f1` — Section 4.3, “Connection to Real-World Failures”

> An agent that succeeds on 90% of tasks but fails unpredictably on the remaining 10% may be a useful assistant yet an unacceptable autonomous system.
> --- `kb/sources/.snapshots/towards-a-science-of-ai-agent-reliability.md` @ `sha256:00ca9c51286009b1300b2813bfe7095f8663630bfbe92d881ae286629d3aa9f1` — Section 5, “Recommendation 4”

> Safety evaluation relies on LLM-based judging for scalability, which introduces its own reliability concerns.
> --- `kb/sources/.snapshots/towards-a-science-of-ai-agent-reliability.md` @ `sha256:00ca9c51286009b1300b2813bfe7095f8663630bfbe92d881ae286629d3aa9f1` — Section 6, “Limitations”

> Evaluating 14 models across two complementary benchmarks, we find that recent capability gains have only yielded small improvements in reliability.
> --- `kb/sources/.snapshots/towards-a-science-of-ai-agent-reliability.md` @ `sha256:00ca9c51286009b1300b2813bfe7095f8663630bfbe92d881ae286629d3aa9f1` — Abstract

## Connections Found

The source connects deeply into the KB's learning theory and oracle verification stack. The primary synthesis note -- [reliability-dimensions-map-to-oracle-hardening-stages](../theory/reliability-dimensions-identify-different-verification-questions.md) -- was written in direct response to this paper and maps the four reliability dimensions onto oracle-hardening moves. That note is the main hub connecting this source into the knowledge graph.

Eight connections identified:

1. **[reliability-dimensions-map-to-oracle-hardening-stages](../theory/reliability-dimensions-identify-different-verification-questions.md)** -- grounds: this source provides the four-dimension framework that the note maps onto oracle hardening; the empirical finding that reliability lags capability is the oracle-strength prediction confirmed at scale.

2. **[oracle-strength-spectrum](../theory/oracle-strength-spectrum.md)** -- grounds: "reliability is independent of capability" is direct empirical support for oracle strength as the bottleneck, not compute or model scale.

3. **[relaxing-signals](../theory/operational-signals-that-a-component-is-a-relaxing-candidate.md)** -- grounds: R_prompt operationalises brittleness-under-paraphrase as a quantitative metric at scale. The counterintuitive finding (models handle real faults but break under rephrasings) is the relaxing signal pattern confirmed across 14 models.

4. **[error-correction-works-above-chance-oracles-with-decorrelated-checks](../theory/error-correction-works-above-chance-oracles-with-decorrelated-checks.md)** -- extends: the discrimination finding (calibration improves but discrimination does not) constrains error correction -- models are getting better at aggregate confidence but not at distinguishing individual correct from incorrect outputs, limiting amplification via voting.

5. **[spec-mining-as-codification](../theory/spec-mining-as-codification.md)** -- exemplifies: Table 3's mapping of real-world agent failures to reliability metrics is spec mining applied to evaluation itself -- each failure class becomes a testable property.

6. **[prompting-changes-failure-diagnosis-with-the-semantic-reference](../theory/prompting-changes-failure-diagnosis-with-the-semantic-reference.md)** -- extends: prompt robustness findings are empirical evidence that semantic underspecification (not execution noise) is the deeper issue -- models break under paraphrase because the instruction interpretation space is fragile, not because of stochastic execution.

7. **[constraining-and-distillation-both-trade-generality-for-reliability-speed-and-cost](../theory/constraining-and-extraction-both-trade-generality-for-reliability.md)** -- grounds: the four reliability dimensions operationalise the "compound" (reliability/speed/cost) that constraining and distillation trade generality for.

8. **[Selecting an LLM output fixes a result, not its interpretation](../theory/selecting-an-llm-output-fixes-a-result-not-its-interpretation.md)** -- extends: multi-run consistency measures the generator's distribution, while selecting one accepted output creates a separate artifact-testing target; neither establishes that the selected text has one meaning.

## Extractable Value

1. **The four-dimension reliability decomposition as evaluation vocabulary.** Formal, operationalised definitions of consistency, robustness, predictability, and safety with computable metrics. Already integrated into the KB via the reliability-dimensions-map note, but the paper's metric definitions remain a reference for anyone building evaluation harnesses. [just-a-reference]

2. **Prompt robustness as the weakest link.** Models handle genuine infrastructure faults (API timeouts, malformed responses) but break under semantically equivalent instruction rephrasings. This is counterintuitive and actionable: invest in prompt robustness testing before worrying about fault tolerance. Already captured in relaxing-signals note. [just-a-reference]

3. **Larger models are less consistent because they have more solution strategies.** Run-to-run variability increases with capability because capable models have more valid interpretations of the same instruction. Directly extends the underspecification theory: a wider interpretation space means more variance when the LLM projects to a concrete execution. Implications for model selection when consistency matters. [experiment]

4. **Calibration improves but discrimination does not.** Models are getting better at aggregate confidence alignment (saying 80% and being right 80% of the time) but not at assigning higher confidence to correct answers than incorrect ones. This constrains the predictability oracle and limits confidence-based filtering. Not yet integrated into any KB note; the error-correction note could reference this as a ceiling on confidence-based amplification. [quick-win]

5. **Safety as hard constraint, not continuous trade-off.** The design choice to exclude safety from the aggregate score because averaging obscures tail risks is a transferable architectural principle. Safety violations are inherently tail phenomena that should be reported as gates, not gradients. Already captured in reliability-dimensions-map note. [just-a-reference]

6. **The augmentation/automation reliability threshold (Recommendation 4).** An agent that succeeds 90% but fails unpredictably is fine as augmentation (human catches failures) but unacceptable as automation (nobody catches them). This quantifies when human-in-the-loop shifts from optional to mandatory, based on predictability oracle strength. No dedicated KB note captures this distinction. [quick-win]

7. **Multi-run evaluation protocol as a methodology contribution.** K=5 runs with different seeds, J=5 prompt paraphrases, fault injection at p=0.2 -- a concrete recipe for reliability evaluation that goes beyond single-run benchmarking. Useful reference for anyone designing agent evaluation. [just-a-reference]

## Limitations (our opinion)

The paper measures single-agent reliability only. Its own Future Work section explicitly lists multi-agent extension as planned work. This means:

- **No voting or ensemble experiments** — the paper measures run-to-run variance (consistency) but never tests whether voting across runs improves outcomes. The [error-correction-works-above-chance-oracles](../theory/error-correction-works-above-chance-oracles-with-decorrelated-checks.md) note argues that voting with decorrelated checks can amplify weak oracles. The consistency data here (K=5 runs per task) is exactly the raw material for testing this — but the paper doesn't take that step.
- **No scaffold diversity** — each benchmark uses a single scaffold (ReAct for GAIA, tool-calling for τ-bench). The paper acknowledges this. Different architectures (generate-verify-revise, structured decomposition) could yield different reliability profiles.
- **Discrimination measured only via post-hoc self-assessment** — confidence scores come from asking the model to rate its own output after completion. This is one specific oracle type. Other discrimination mechanisms (structural checks, cross-validation, metamorphic testing) are not tested.
- **Two benchmarks, narrow task coverage** — GAIA and τ-bench represent web browsing / customer service. The reliability profile of agents on other task types (coding, data analysis, long-horizon planning) remains unknown.

The paper's discrimination finding (calibration improves but discrimination stagnates) is important but may be specific to the self-assessment oracle. Other oracle types could have different discrimination trajectories — the [MAKER paper](../sources/meyerson-maker-million-step-llm-zero-errors.ingest.md) achieves zero errors using hard per-step oracles, suggesting that oracle choice matters more than model-level discrimination.

## Recommended Next Action

Update `kb/notes/error-correction-works-above-chance-oracles-with-decorrelated-checks.md`: add a paragraph in the "When can an oracle be amplified?" section noting that the discrimination finding from this paper (calibration improves but discrimination stagnates across 18 months of model releases) establishes a practical ceiling on confidence-based error correction. Even as models get better at aggregate calibration, their confidence scores remain poor at distinguishing individual correct from incorrect outputs -- meaning confidence-based voting hits a plateau unless discrimination specifically improves. This sharpens the note's existing TPR > FPR analysis with empirical evidence about the current state of model discrimination. Link to the source snapshot.
