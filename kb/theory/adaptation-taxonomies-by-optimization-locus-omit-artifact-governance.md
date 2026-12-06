---
description: "Adaptation taxonomies keyed to optimization locus and signal source (A1/A2/T1/T2, S_{k+1} ← U(S_k, τ_k, F_k)) omit substrate, form, lineage and authority; the gap is decisive chiefly for weakly verified readable artifacts"
type: types/note.md
brief: adaptation-taxonomies-by-optimization-locus-omit-artifact-governance.brief.md
traits: [title-as-claim, has-external-sources]
tags: [agent-memory, learning-theory, context-engineering, artifact-analysis]
---

# Adaptation taxonomies by optimization locus omit artifact governance

A taxonomy that classifies agent adaptation by optimization locus (which component is updated) and signal source (which feedback drives the update) does not classify the learned result by artifact governance. Artifact governance here means the four fields of [artifact analysis](./axes-of-artifact-analysis.md): [storage substrate](./definitions/storage-substrate.md), [representational form](./definitions/representational-form.md), [lineage](./definitions/lineage.md) and [behavioral authority](./definitions/behavioral-authority.md). The two classifications are orthogonal. Locus and signal say where optimization happens and what drives it. The artifact fields say what makes learned material trusted, activated, maintained and retired. One locus-and-signal label is compatible with many positions on the artifact fields, so the label cannot settle governance.

The omission is decisive chiefly under a condition: the signal is weak or open-ended, and the retained material is readable and behavior-shaping. Under a strong verifiable oracle, the signal already governs part of acceptance and validation.

## One label, many artifacts

[Adaptation of Agentic AI](../sources/adaptation-of-agentic-ai-survey-post-training-memory-skills.ingest.md) organizes its field "along two axes—locus of optimization (agent vs. tool) and signal source (execution-grounded vs. output-evaluated)" ([source](../sources/adaptation-of-agentic-ai-survey-post-training-memory-skills.ingest.md), verbatim). A1/A2 update the agent; T1/T2 update tools. In T2, "The agent remains fixed while its tools are adapted using signals derived from the agent’s outputs" ([source](../sources/adaptation-of-agentic-ai-survey-post-training-memory-skills.ingest.md), verbatim), and the label covers "reward-driven retriever tuning, adaptive rerankers, search subagents, and memory-update modules trained to better support the frozen agent" ([source](../sources/adaptation-of-agentic-ai-survey-post-training-memory-skills.ingest.md), verbatim). The abstract adds skill libraries: "T2 (agent-supervised) uses the agent’s outputs to train memory systems, skill libraries, or lightweight subagents" ([source](../sources/adaptation-of-agentic-ai-survey-post-training-memory-skills.ingest.md), verbatim).

Those T2 members can differ on substrate, form and authority. A tuned retriever is distributed-parametric and acts by ranking. A skill-library entry is natural-language or mixed, and acts as invoked instruction. They can also differ in what invalidates them and in who may override them. The survey concedes the flattening risk: it labels memory by its dominant adaptation form and flags boundary cases "to avoid flattening the important architectural differences among memory forms" ([source](../sources/adaptation-of-agentic-ai-survey-post-training-memory-skills.ingest.md), verbatim). Its memory design space adds axes such as "storage modality (parametric vs. explicit vs. latent)" ([source](../sources/adaptation-of-agentic-ai-survey-post-training-memory-skills.ingest.md), verbatim) and "update policy (append-only, reflective, RL-optimized)" ([source](../sources/adaptation-of-agentic-ai-survey-post-training-memory-skills.ingest.md), verbatim). The quoted list partly covers substrate and form but has no axis for lineage or behavioral authority.

[Agentic Reasoning for Large Language Models](../sources/agentic-reasoning-for-llms-survey.ingest.md) uses a general meta-update rule `S_{k+1} ← U(S_k, τ_k, F_k)`. "Let Sk denote the evolvable system state (e.g., explicit memories, tool libraries, or code)" ([source](../sources/agentic-reasoning-for-llms-survey.ingest.md), verbatim), "where Fk represents environmental feedback (rewards, execution errors)" ([source](../sources/agentic-reasoning-for-llms-survey.ingest.md), verbatim). The rule maps state, trajectory and feedback to new state. It has no term for validating, authorizing or retiring a write; any such step must be folded into `U` or `F_k`.

## When the omission is load-bearing

Governance asks who may trust, edit, promote, activate, override or retire a learned artifact. A strong verifiable oracle answers part of this. In the adaptation survey, "verifiable execution metrics (A1/T1) produce dense, per-step feedback" ([source](../sources/adaptation-of-agentic-ai-survey-post-training-memory-skills.ingest.md), verbatim). Its counterfactual evaluation, "systematically varying one component (e.g., replacing the adapted tool with a baseline) while holding others fixed, to isolate marginal contributions" ([source](../sources/adaptation-of-agentic-ai-survey-post-training-memory-skills.ingest.md), verbatim), can decide whether an adapted component is retained. This matches [evaluate memory by effects](../notes/checklist-for-agentic-memory-systems.md#evaluate-memory-by-effects). [Designing a Memory System for LLM-Based Agents](./designing-agent-memory-systems.md) draws the same boundary for memory management: relax into learned policy where feedback is good, and keep artifact-side control where feedback is weak.

When feedback is weak or open-ended, a downstream gain does not show that a readable rule is correct, what it was derived from, when it must refresh, or with what force it should load. Consider a rule extracted from traces of work under a written project procedure and saved as a skill that improves a benchmark. A later change to that written procedure makes the rule stale. Even the benchmark gain does not record that dependency. Its label, "T2, output-signaled", records neither the dependency nor the rule's instruction force. Those questions are the obligations in [make authority explicit](../notes/checklist-for-agentic-memory-systems.md#make-authority-explicit), [keep compiled views aligned](../notes/checklist-for-agentic-memory-systems.md#keep-compiled-views-aligned), [promote only when future value exceeds maintenance cost](../notes/checklist-for-agentic-memory-systems.md#promote-only-when-value-exceeds-cost) and [retire, redact, supersede, and relax memory](../notes/checklist-for-agentic-memory-systems.md#retire-redact-supersede-relax). A locus-and-signal label cannot discharge them because it does not record the fields they depend on.

## The gap is in the frameworks, not the literature

Both surveys catalogue governance. The adaptation survey cites Xu and Yan on "the security/governance problems that arise once skills become executable, shareable artifacts rather than passive memories" ([source](../sources/adaptation-of-agentic-ai-survey-post-training-memory-skills.ingest.md), verbatim). The agentic-reasoning survey reports SEDM's "verifiable write admission (via reproducible replay)" ([source](../sources/agentic-reasoning-for-llms-survey.ingest.md), verbatim) and Collaborative Memory, where "Every entry carries immutable provenance (source agent, accessed resources, timestamp)" ([source](../sources/agentic-reasoning-for-llms-survey.ingest.md), verbatim). It names as an open problem "governance frameworks that jointly address model-level alignment, agent-level policies, and ecosystem-level interactions" ([source](../sources/agentic-reasoning-for-llms-survey.ingest.md), verbatim).

Governed writes therefore exist in the catalogued literature. The general classification frameworks, A1/A2/T1/T2 and the update rule, have no slot that would sort them. SEDM's replay admission is itself an oracle-based gate, consistent with the oracle condition above.

## Using both axes

Use a locus-and-signal taxonomy to decide where learning should happen and which signal can drive it. Use the artifact fields to decide how the result is trusted, activated, maintained and retired. Do not read an optimization taxonomy as a memory-system architecture. The adaptation survey and the memory requirements map in [Designing a Memory System for LLM-Based Agents](./designing-agent-memory-systems.md) are compatible in treating memory as an adaptation surface rather than a passive store.

## Scope

- **Oracle strength.** Where code execution, proofs or counterfactual and dynamics-aware evaluation verify updates, signal-driven acceptance covers part of retention and validation. The artifact fields still classify the result, but they decide less.
- **Parametric A1/A2 updates.** When the learned result is model weights, governance runs through training and evaluation gates and checkpoint lineage. Claim-level provenance for readable artifacts does not apply. The claim's load-bearing part concerns readable retained artifacts.
- **Non-independent cases.** The two surveys share authors (Jiaxuan You and Heng Ji appear on both author lists). They are not independent observations and do not show that adaptation surveys in general omit governance. The claim rests on the argument that a locus-and-signal label does not fix the four fields; the surveys are where it was abstracted from.
- **Refutation.** A locus-and-signal taxonomy whose labels determine substrate, form, lineage and authority for every member would refute the claim.

---

Relevant Notes:

- [Axes of artifact analysis](./axes-of-artifact-analysis.md) — grounds: the four fields that locus-and-signal labels leave unclassified
- [Designing a Memory System for LLM-Based Agents](./designing-agent-memory-systems.md) — contrasts: asks what justifies governing a learned artifact as memory, where adaptation taxonomies ask where optimization happens and which signal drives it
- [Make authority explicit](../notes/checklist-for-agentic-memory-systems.md#make-authority-explicit) — extends: who may write, promote, activate, enforce, revise or retire memory
- [Keep lineage and compiled views from drifting](../notes/checklist-for-agentic-memory-systems.md#keep-compiled-views-aligned) — extends: source-of-truth and derivation rules that a T1/T2 label does not record
- [Promote only when future value exceeds maintenance cost](../notes/checklist-for-agentic-memory-systems.md#promote-only-when-value-exceeds-cost) — extends: promotion decisions the signal does not settle under weak verification
- [Retire, redact, supersede, and relax memory](../notes/checklist-for-agentic-memory-systems.md#retire-redact-supersede-relax) — extends: retirement paths absent from locus-and-signal classification
- [Evaluate memory by effects](../notes/checklist-for-agentic-memory-systems.md#evaluate-memory-by-effects) — extends: the survey's component-counterfactual evaluation is effect-based evaluation
- [Ingest: Adaptation of Agentic AI](../sources/adaptation-of-agentic-ai-survey-post-training-memory-skills.ingest.md) — abstracted-from: the A1/A2/T1/T2 taxonomy this claim generalizes from
- [Ingest: Agentic Reasoning for Large Language Models](../sources/agentic-reasoning-for-llms-survey.ingest.md) — evidenced-by: bounds the claim; its general update rule has no governance step while its multi-agent memory section reports governed writes; shares authors with the adaptation survey, so it is not an independent case
