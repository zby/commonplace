---
description: "Survey mapping agentic adaptation across A1/A2 agent training, T1/T2 tool adaptation, memory, skills, and dynamics-aware evaluation"
source: https://arxiv.org/html/2512.16301v3
captured: "2026-04-27"
capture: web-fetch
genre: scientific-paper
snapshot_sha256: 93b8554304bd552cff1f26283e987a8be0a0a4017720c3b36af0058389587b85
ingested: "2026-06-09"
type: types/ingest-report.md
tags: [learning-theory, continual-learning, agent-memory, artifact-analysis, evaluation]
domains: [agentic-adaptation, learning-theory, agent-memory, evaluation-methodology]
---

# Ingest: Adaptation of Agentic AI

## Classification

ArXiv v3 survey/preprint with a formal taxonomy, extensive literature review, citations, comparative tables, and evaluation recommendations, but no new original experiment.
Author: Pengcheng Jiang, Jiacheng Lin, Zhiyi Shi, Zifeng Wang, Luxi He, Yichen Wu, Ming Zhong, Peiyang Song, Qizheng Zhang, Heng Wang, Xueqiang Xu, Hanwen Xu, Pengrui Han, Dylan Zhang, Jiashuo Sun, Chaoqi Yang, Kun Qian, Tian Wang, Changran Hu, Manling Li, Quanzheng Li, Hao Peng, Sheng Wang, Jingbo Shang, Chao Zhang, Jiaxuan You, Liyuan Liu, Pan Lu, Yu Zhang, Heng Ji, Yejin Choi, Dawn Song, Jimeng Sun, and Jiawei Han; the multi-institution author list includes established AI, ML, NLP, security, and data-mining researchers, so the paper is worth treating as a field-map signal rather than a single-system report.

## Summary

The paper surveys adaptation in agentic AI under a four-paradigm taxonomy: A1 adapts the agent from tool-execution feedback, A2 adapts the agent from final-output or holistic rewards, T1 trains agent-agnostic tools, and T2 adapts tools under supervision from a fixed agent. Its most relevant contribution for this KB is not any one method but the organizing frame: post-training, memory, skill libraries, retrievers, planners, subagents, and tool ecosystems are all adaptation surfaces. The survey also argues that evaluation must be paradigm-aware, component-counterfactual, and dynamics-aware, because endpoint success rates hide data efficiency, forgetting, co-adaptation instability, safety regression, and tool-vs-agent attribution.

## Quotes

> This survey studies these developments under a single notion of adaptation: improving an agent, its tools, or their interaction after pretraining. We organize the field with a four-paradigm framework spanning agent adaptation and tool adaptation. On the agent side, A1 (tool-execution-signaled) and A2 (agent-output-signaled) improve the agent itself through supervised fine-tuning, preference optimization, and reinforcement learning with verifiable rewards. On the tool side, T1 (agent-agnostic) provides reusable pre-trained modules any agent can call, while T2 (agent-supervised) uses the agent’s outputs to train memory systems, skill libraries, or lightweight subagents.
> --- `kb/sources/.snapshots/adaptation-of-agentic-ai-survey-post-training-memory-skills.md:44-55` @ `sha256:93b8554304bd552cff1f26283e987a8be0a0a4017720c3b36af0058389587b85` — Abstract

> Agent: the foundation models serving as orchestration and reasoning modules; Tool: callable components other than the agent model that operate independently, e.g., APIs, ML models, subagents, or memory.
> --- `kb/sources/.snapshots/adaptation-of-agentic-ai-survey-post-training-memory-skills.md:67-70` @ `sha256:93b8554304bd552cff1f26283e987a8be0a0a4017720c3b36af0058389587b85` — Figure 1 caption

> T2: Agent-Supervised Tool Adaptation (§3.2.4, §5.2): The agent remains fixed while its tools are adapted using signals derived from the agent’s outputs. This paradigm includes reward-driven retriever tuning, adaptive rerankers, search subagents, and memory-update modules trained to better support the frozen agent.
> --- `kb/sources/.snapshots/adaptation-of-agentic-ai-survey-post-training-memory-skills.md:144-149` @ `sha256:93b8554304bd552cff1f26283e987a8be0a0a4017720c3b36af0058389587b85` — Section 1, Introduction

> We adopt the convention that the dominant form of memory adaptation determines the paradigm label. For most external, non-parametric memory systems discussed in this survey, the T2 label applies: the frozen agent’s outputs supervise the evolution of the memory module. We flag boundary cases explicitly in §5 to avoid flattening the important architectural differences among memory forms.
> --- `kb/sources/.snapshots/adaptation-of-agentic-ai-survey-post-training-memory-skills.md:1392-1398` @ `sha256:93b8554304bd552cff1f26283e987a8be0a0a4017720c3b36af0058389587b85` — Section 3.2, Memory and the Adaptation Paradigms

> Together, these surveys establish that agentic memory is not a single mechanism but a design space with multiple axes: storage modality (parametric vs. explicit vs. latent), temporal scope (transient, session-level, persistent), content type (factual, experiential, working), abstraction level (cases, strategies, skills), and update policy (append-only, reflective, RL-optimized).
> --- `kb/sources/.snapshots/adaptation-of-agentic-ai-survey-post-training-memory-skills.md:3316-3323` @ `sha256:93b8554304bd552cff1f26283e987a8be0a0a4017720c3b36af0058389587b85` — Section 5.2, Memory and skills

> Xu and Yan [177] complement this procedural-memory view with a systems perspective: they emphasize progressive context loading, the role of SKILL.md and MCP as interface standards, and the security/governance problems that arise once skills become executable, shareable artifacts rather than passive memories.
> --- `kb/sources/.snapshots/adaptation-of-agentic-ai-survey-post-training-memory-skills.md:3334-3339` @ `sha256:93b8554304bd552cff1f26283e987a8be0a0a4017720c3b36af0058389587b85` — Section 5.2, Memory and skills

> The central methodological gap in current agentic evaluation is that many of the most consequential phenomena in agentic adaptation (abrupt phase transitions, reward-likelihood divergence, tool-use drift, and reward-hacking episodes) are dynamical in nature and invisible to any single-point measurement. Endpoint-equivalent methods can diverge sharply in stability, data requirements, and safety trajectories, as illustrated in the subsections below and in §7.5. The choice of signal type (§7.2) also shapes the observable dynamics: verifiable execution metrics (A1/T1) produce dense, per-step feedback that yields smooth learning curves, while holistic utility metrics (A2/T2) produce sparse, per-episode signals that can mask intermediate instabilities. We organize dynamics-aware evaluation along three axes: efficiency, generalization, and stability.
> --- `kb/sources/.snapshots/adaptation-of-agentic-ai-survey-post-training-memory-skills.md:4885-4898` @ `sha256:93b8554304bd552cff1f26283e987a8be0a0a4017720c3b36af0058389587b85` — Section 7.3, Dynamics-aware evaluation

> A rigorous approach to bridging this gap is counterfactual evaluation: systematically varying one component (e.g., replacing the adapted tool with a baseline) while holding others fixed, to isolate marginal contributions. Counterfactual evaluation is already standard in T2 evaluations: s3 reports the frozen generator’s accuracy with and without the adapted searcher [28], and QAgent [162] shows how switching from self-evaluation to frozen-generator evaluation corrects reward hacking.
> --- `kb/sources/.snapshots/adaptation-of-agentic-ai-survey-post-training-memory-skills.md:5391-5399` @ `sha256:93b8554304bd552cff1f26283e987a8be0a0a4017720c3b36af0058389587b85` — Section 7.5.2, Counterfactual evaluation

> This survey organized agentic AI adaptation around a single question: when the system underperforms, should we change the agent, the tool, or both—and what signal should drive that change? The resulting four-paradigm framework (A1/A2/T1/T2) structures a rapidly growing literature along two axes—locus of optimization (agent vs. tool) and signal source (execution-grounded vs. output-evaluated)—and grounds the abstract taxonomy in three concrete mechanisms: post-training, memory, and skills.
> --- `kb/sources/.snapshots/adaptation-of-agentic-ai-survey-post-training-memory-skills.md:6306-6314` @ `sha256:93b8554304bd552cff1f26283e987a8be0a0a4017720c3b36af0058389587b85` — Section 10, Conclusion

## Connections Found

The regenerated connect report (2026-06-09) confirms the source's primary landing zone has since been realized as a note. The prior report's recommended synthesis — that agentic adaptation taxonomies need an artifact-substrate axis — was written as [The adaptation survey corroborates memory requirements but misses artifact governance](../theory/adaptation-taxonomies-by-optimization-locus-omit-artifact-governance.md), which already authors an `evidenced-by` link back to this ingest report. No new synthesis note is required for that thread.

The wider cluster the report found is intact. The source **compares with** [Deployed systems can learn from feedback with fixed model weights](../theory/deployed-systems-can-learn-from-feedback-with-fixed-model-weights.md) and [Treat continual learning as substrate coevolution](../theory/treat-continual-learning-as-representational-form-coevolution.md): the paper gives a mainstream ML taxonomy for agent/tool optimization, while the KB gives an artifact-substrate and role taxonomy that better captures readable repo artifacts. It **evidences** [Memory management policy is learnable but oracle-dependent](../theory/memory-management-policy-is-learnable-but-oracle-dependent.md) and [Agent memory is a crosscutting concern, not a separable niche](../theory/agent-memory-is-a-crosscutting-concern-not-a-separable-niche.md) by classifying memory according to update mechanism rather than treating it as one pluggable subsystem. It **compares with** [Skills derive from methodology through distillation](../theory/skills-derive-from-methodology.md) and [Skills are instructions plus routing and execution policy](../theory/skills-are-instructions-plus-routing-and-execution-policy.md): the paper covers acquisition and reuse of skill libraries, while the KB covers methodology distillation and harness binding. It also **evidences** [The boundary of automation is the boundary of verification](../theory/the-boundary-of-automation-is-the-boundary-of-verification.md) and **extends** [Reliability dimensions map to oracle-hardening stages](../theory/reliability-dimensions-identify-different-verification-questions.md) with adaptation-specific evaluation requirements. The report also surfaces two `agent-memory-systems` cross-references — [What the matrix shows across 148 agent memory systems](../agent-memory-systems/agentic-memory-systems-comparative-review.md) and [Trace-learning techniques in related systems](../agent-memory-systems/trace-learning-techniques-in-related-systems.md) — whose mechanism-based classifications parallel the survey's T1/T2 split.

The source also **compares with** the later [Agentic Reasoning for Large Language Models](./agentic-reasoning-for-llms-survey.ingest.md) ingest on where adaptation happens. That survey shares two authors with this one and repeats the framing by optimization locus, but it treats memory as a self-evolution substrate rather than as a tool, and its multi-agent memory section reports governed write mechanisms that its general update rule has no step for.

The report's main non-actionable maintenance signal: `research/adaptation-agentic-ai-analysis.md` (since retired) is an extended analysis of this exact paper but cites only a bare external arXiv URL with no link to the local snapshot or ingest report, breaking local lineage tracking. It also carries thin frontmatter (only `type:`). Mentioned here as context; the citation/frontmatter fix belongs to a maintenance pass, not this ingest.

## Extractable Value

1. **Optimization locus and supervision signal are not enough; artifact substrate is the missing axis.** High reach. A1/A2/T1/T2 cleanly separates agent-vs-tool and execution-vs-output signals, but it hides whether the durable learned result lives in weights, external tools, memory stores, natural-language policies, or symbolic artifacts. This is exactly where the KB's substrate-coevolution frame adds value. [quick-win]

2. **Memory and skills are adaptation mechanisms, not side modules.** High reach. The survey's surprising useful move is to place adaptive memory, skill libraries, retrievers, and subagents inside the same adaptation map as post-training. This supports the KB claim that memory crosses storage, context engineering, and learning, while adding a broader literature vocabulary for tool-side adaptation. [quick-win]

3. **T2 names a common pattern: keep the agent fixed and adapt its environment.** High reach. The T2 category captures retriever tuning, search subagents, memory-update modules, and skill libraries trained from frozen-agent feedback. That maps cleanly onto many practical agent systems where changing the model is expensive but changing the surrounding artifacts or tools is cheap. [experiment]

4. **Adaptation evaluation needs component counterfactuals.** High reach. The paper's strongest evaluation prescription is to hold the agent fixed while swapping tools, or ablate tool use while holding the agent fixed, so gains can be attributed to the adapted component rather than endpoint task success. This sharpens the KB's oracle/evaluation notes with a concrete reporting standard. [quick-win]

5. **Endpoint metrics erase adaptation dynamics.** Medium-high reach. Data efficiency, retention-set performance, safety-performance trajectories, and co-adaptation stability are different questions from final accuracy. This extends reliability evaluation from static "does it work?" checks to "how did it learn, what did it forget, and what failure window appeared while learning?" [experiment]

6. **Skill libraries have two separable questions: how skills are acquired and how skills are invoked.** Medium reach. The survey focuses on acquisition routes -- demonstration, reflection, exploration, RL, and programmatic skill induction -- while the KB focuses on discovery, invocation, execution policy, and methodology provenance. Keeping those questions separate prevents "skill" from becoming a vague label. [quick-win]

7. **The simpler account is oracle strength plus modular update cost.** The four paradigms sound like a full taxonomy, but many trade-offs reduce to two simpler forces: where the strongest feedback signal exists, and which component can be updated cheaply without breaking the rest of the system. The taxonomy is useful when it preserves those mechanisms; it becomes easier to vary when used as field-labeling alone. [just-a-reference]

## Limitations (our opinion)

This is a survey, not a primary empirical result. Its comparative claims depend on heterogeneous papers with different backbones, tasks, budgets, and evaluation protocols. Treat the taxonomy and literature map as valuable; treat quantitative cross-paradigm comparisons as prompts for follow-up, not settled evidence.

The A1/A2/T1/T2 taxonomy under-describes readable artifact learning. It sees memory and skills, but mostly through ML/tool-adaptation categories. Commonplace's central mechanisms -- maintained notes, instructions, schemas, tests, indexes, and skills as repo artifacts -- fit awkwardly unless an additional artifact-substrate axis is added.

The central claim is moderately easy to vary. One could redraw the same literature by feedback granularity, training time vs deploy time, component ownership, or artifact inspectability and still recover many of the same recommendations. The hard-to-vary part is narrower: adaptation decisions depend on what signal is available, what component is cheap to update, and whether evaluation can attribute gains to that component.

The evaluation section is stronger as an agenda than as a solved method. Counterfactual component swaps assume components are approximately separable, but adapted agents may change behavior when tools change. Living benchmarks need generated tasks that remain solvable, discriminative, and non-degenerate; the paper acknowledges this but does not solve the verifier problem.

Safety discussion is necessarily fast-moving. The paper names unsafe exploration, reward hacking, safety regression, and parasitic tool adaptation, but these risks depend on current protocol ecosystems and threat models. Use it for risk categories, not for durable prevalence estimates.

## Recommended Next Action

The artifact-substrate synthesis recommended in the original report has been written ([The adaptation survey corroborates memory requirements but misses artifact governance](../theory/adaptation-taxonomies-by-optimization-locus-omit-artifact-governance.md)), so that thread is closed. The one remaining unrealized synthesis worth one focused note is the evaluation thread: **"Adaptation evaluation must be component-counterfactual and dynamics-aware"**, connecting [Reliability dimensions map to oracle-hardening stages](../theory/reliability-dimensions-identify-different-verification-questions.md), [Evaluate memory by effects](../notes/checklist-for-agentic-memory-systems.md#evaluate-memory-by-effects), and [Memory management policy is learnable but oracle-dependent](../theory/memory-management-policy-is-learnable-but-oracle-dependent.md). It would argue that endpoint success rates hide data efficiency, forgetting, co-adaptation instability, and tool-vs-agent attribution, so KB-relevant evaluation needs component-counterfactual swaps and dynamics-aware trajectories rather than static "does it work?" checks. This is the highest-value extractable item (#4 and #5) not yet captured as a standalone note.
