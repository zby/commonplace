---
description: Behaviour change spans distributed-parametric, natural-language, and symbolic forms, so the question is how their improvement loops relate — not which is the real locus of learning
type: types/note.md
traits: [title-as-recommendation]
tags: [learning-theory, self-improving-systems, continual-learning, artifact-analysis]
---

# Treat continual learning as representational-form coevolution

A deployed system can retain changes in three [representational forms](./definitions/representational-form.md). The form depends on how a consumer uses the changed part. A model can combine weights without a stated rule for the distinction at issue (**distributed-parametric**), an agent can interpret a written instruction (**natural-language**), and a validator can enforce a stated rule (**formal-symbolic**). [Deployed systems can learn from feedback with fixed model weights](./deployed-systems-can-learn-from-feedback-with-fixed-model-weights.md), so retained natural-language and symbolic artifacts already adapt durably during deployment. How should their improvement loops relate? They aren't independent: optimizing one assumes a position about the others.

A clause or function can locate a candidate edit. Predicting what else will change requires evidence about how that unit interacts with the rest of the system. The practical starting point is therefore the [readable-artifact loop](./readable-artifact-loop-is-the-tractable-unit-for-continual-learning.md), scoped to artifacts whose behavior can be inspected and whose changes can be checked at acceptable cost. This note is about the generic coevolution frame.

## A mainstream direction: scaling the opaque loop

Computer vision provides the model. Before representation learning, features (SIFT, HOG) were hand-crafted and classifiers (SVMs) were learned — a clean separation that looked normal. Representation learning won by extending gradient descent across both, end-to-end. The general method didn't change; it covered more of the pipeline.

Wikipedia's secondary summary of the [bitter lesson](../sources/wikipedia-bitter-lesson.ingest.md) describes a long-run tendency for computationally scalable methods such as search and statistical learning to outperform approaches based on domain-specific understanding, and reports Sutton's recommendation to prefer simple scalable methods over increasingly elaborate human insight. One linked Commonplace analysis offers a narrower, case-level conjecture: pressure may consume a hand-crafted component whose [claimed scope was never earned](./bitter-lesson-selects-against-unearned-reach-not-against-structure.md). It explicitly does not establish that mechanism as a broad historical tendency. This note uses it only as a possible explanation for why tokenizers and test suites might survive pressure that consumed SIFT. The next step is likewise this note's extrapolation, not the source's claim: it reads RLHF, RLAIF, continual pretraining, online learning, and fast adapters as a mainstream attempt to extend the opaque loop far enough to subsume the hand-crafted prompts, tools, and evals that deployed systems depend on. This may or may not succeed; new architectures could close the tempo gap, or structural limits could keep large opaque updates on a slower cycle. This note takes no position on the outcome.

## Loops today

Current methods range from single-form optimization to early cross-form loops. The labels below describe ordinary instruction interpretation and code execution paths; frozen weights alone do not mean that a system adopts the model as the governing reference for its prompts. "Opaque loop" here is shorthand for instruction-level inspection difficulty in learned numerical state, not another form.

- **DSPy, ProTeGi** — automated search over prompts (natural-language), weights frozen.
- **Genetic programming, FunSearch** — automated search over code (symbolic), weights frozen.
- **[Meta-Harness](../agentic-system-analyses/retained/stanford-iris-lab--meta-harness/runtime.md#rt-rte-classification-search)** — the proposer can use traces to edit candidate harness code and prompt logic without training model weights. Validation scores, not traces alone, determine which candidates reach the frontier.
- **[Symbolic Learning](../sources/symbolic-learning-enables-self-evolving-agents.ingest.md)** — a prompted language loss produces textual gradients that guide updates to prompts, tools, and pipeline topology (natural-language + symbolic); re-evaluation with the language-based loss decides rollback, while model weights remain fixed.
- **[Memento-Skills](../sources/memento-skills-let-agents-design-agents.ingest.md)** — deployment-time mutation of natural-language-plus-code skill folders around a frozen LLM, with a contrastive parametric router trained separately through single-step offline reinforcement learning.
- **[Co-Harness](../sources/co-harness-co-evolving-harness-and-model-weights.ingest.md)** — in a two-round experiment, validated repair of prompts, tool schemas, skills, middleware, and memory alternates with model fine-tuning on verified trajectories, spanning distributed-parametric weights plus a natural-language/symbolic harness.
- **RLHF / RLAIF** — updates weights (opaque), treating prompts and code as fixed.
- **Hand curation** (Commonplace and similar) — evolves natural-language fast and symbolic artifacts slowly, without automated search or weight updates.

The cross-form cases change the inventory, not the underlying difficulty. Symbolic Learning and Memento-Skills keep the main LLM fixed; Co-Harness spans all three forms but does not isolate coevolution from extra fine-tuning, improved trajectory data, or additional harness search. The open problem has moved from whether two or three forms can appear in one automated loop to whether cross-form credit assignment, compatibility, rollback, and validation can make the coupling reliably compound.

## Difficulties

The three forms have very different dynamics:

- **Distributed-parametric** updates via gradient descent or other numerical optimization. Needs differentiable or probe-derived signal and heavy training infrastructure; large updates cycle on days to weeks, though smaller add-on mechanisms can be faster.
- **Symbolic** scripts and validators can be mutated by LLMs or search, then checked against their reference by reading, tests, execution, or formal analysis. Large or obfuscated programs may lack an affordable reading route; symbolic membership alone fixes neither inspection cost nor update tempo.
- **Natural-language** artifacts are mutated by LLMs and evaluated by execution, use, or LLM-as-judge. Semantics stay [underspecified](./prompting-changes-failure-diagnosis-with-the-semantic-reference.md), so verification is softer.

A joint optimizer has to handle **pace mismatch** — either it runs at the slowest class's cadence, or classes coevolve asynchronously without diverging — and **cross-class credit assignment**: a deployment failure rarely says which class wants the update (prompt revision, tool extraction, memory promotion, weight update, retrieval change). Per-class methods sidestep both by fixing the class in advance. The machine-learning literature states a version of the second difficulty on its own terms: a survey of agentic reasoning lists as open "how to assign credit across tokens, tool calls, skills, and memory updates" ([Agentic Reasoning for Large Language Models, section 8.2](../sources/agentic-reasoning-for-llms-survey.ingest.md), verbatim). The survey's list mixes units of one trajectory with kinds of retained update, not representational forms, and it was not written as a test of this note. It shows the difficulty is recognized outside this framework; it does not corroborate the cross-form framing.

## Starting point

Coevolution is the right conceptual frame, but a three-way joint optimizer isn't the near-term plan. [The readable-artifact loop is the tractable unit for continual learning](./readable-artifact-loop-is-the-tractable-unit-for-continual-learning.md) argues for starting with readable natural-language artifacts plus readable scripts and validators, on the basis of their context coupling and bounded validation costs, not a readability guarantee attached to either form. That starting slice leaves two pressures toward distributed-parametric updates explicit: [the recurring cost of using retained experience](./one-case-for-continued-weight-updates-rests-on-the-recurring-cost-of.md) across consumption paths, and whether fixed-weight loops [can form needed new concepts in localized forms](./questions/does-llm-guidance-speed-up-the-search-for-new-concepts.md#who-supplied-the-distinction).

---

Relevant Notes:

- [Deployed systems can learn from feedback with fixed model weights](./deployed-systems-can-learn-from-feedback-with-fixed-model-weights.md) — grounds: revising a readable artifact in response to use can change later behavior without updating weights
- [Axes of artifact analysis](./axes-of-artifact-analysis.md) — grounds: distinguishes representational form from storage substrate and behavioral authority
- [The readable-artifact loop is the tractable unit for continual learning](./readable-artifact-loop-is-the-tractable-unit-for-continual-learning.md) — extends: readable natural-language artifacts and readable scripts or validators are the tractable first slice where changes have bounded validation costs
- [In-context learning presupposes context engineering](./in-context-learning-presupposes-context-engineering.md) — extends: the context-engineering buildout is itself part of the joint loop
- [Codification and relaxing navigate the bitter lesson boundary](./codification-and-relaxing-navigate-the-bitter-lesson-boundary.md) — mechanism: code extraction and replacement with a more general procedure are two ways the choice of representational form changes
- [Ingest: Meta-Harness: End-to-End Optimization of Model Harnesses](https://yoonholee.com/meta-harness/paper.pdf) — evidenced-by: raw execution traces outperform scores-only or summarized feedback in automated harness search
- [Ingest: Agentic Reasoning for Large Language Models](../sources/agentic-reasoning-for-llms-survey.ingest.md) — evidenced-by: bounds the claim; section 8.2 names credit assignment across tokens, tool calls, skills and memory updates as an open problem, an independent statement of the difficulty that was not produced as a test of the cross-form framing
- [Verbalizable Representations Form a Global Workspace in Language Models](../sources/verbalizable-representations-global-workspace-llms.ingest.md) — evidenced-by: counterfactual-reflection fine-tuning on 10,000 constitution-grounded natural-language reflection turns changes later behavior without reflection text at evaluation; targeted J-space ablation nearly removes the fabrication-honesty gain but only partially reverses the deception-benchmark gain, supporting a bounded natural-language-to-parametric path rather than general coevolution
