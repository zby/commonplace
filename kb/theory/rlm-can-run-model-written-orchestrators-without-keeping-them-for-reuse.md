---
description: "Model-authored REPL orchestrators move inner sub-agent bookkeeping out of context without custom per-task orchestration code, but forfeit direct reuse across queries when the REPL discards state after each run"
type: types/note.md
traits: [has-external-sources, title-as-claim]
tags: [computational-model, learning-theory, context-engineering, agent-memory]
---

# RLM can run model-written orchestrators without keeping them for reuse

Recursive Language Models (RLMs) have the LLM write and execute orchestration code in a REPL that can invoke fresh sub-agent calls (schematically, a primitive such as `recursive_llm(query, context)`). In practitioner walkthroughs such as [@neural_avb](../sources/recursive-language-models-what-finally-gave-me-the-aha-moment.ingest.md), "A language model interacts with arbitrarily long prompts through an external programmable environment or an REPL" ([@neural_avb](../sources/recursive-language-models-what-finally-gave-me-the-aha-moment.ingest.md), verbatim), "can recursively invoke sub-agents to complete smaller subtasks" ([@neural_avb](../sources/recursive-language-models-what-finally-gave-me-the-aha-moment.ingest.md), verbatim), and keeps sub-agent outputs out of parent context by default because each response "gets returned as symbols or variables inside the parent's REPL" ([@neural_avb](../sources/recursive-language-models-what-finally-gave-me-the-aha-moment.ingest.md), verbatim) unless the parent explicitly prints or reads them. Within a run, "python variables persist across different REPL execution calls" ([@neural_avb](../sources/recursive-language-models-what-finally-gave-me-the-aha-moment.ingest.md), verbatim), while post-return lifecycle is left unspecified by that walkthrough: this note's ephemerality trade-off applies specifically to RLM implementations that tear down their REPL after each query without a promotion path. When a model-authored inner REPL program keeps its transition-relevant state explicit in variables and executes independent calls within a batch (or singleton sequential calls), that inner program instantiates the [symbolic scheduler model](./bounded-context-orchestration-model.md):

| Model component | Inner RLM program counterpart |
|---|---|
| Symbolic state K | Python REPL namespace (explicit variables) |
| Bounded LLM call | Recursive sub-agent primitive (e.g., `recursive_llm(query, context)`) |
| Inner scheduler | The code the LLM writes |
| `select` + prompt constructor | The LLM's decomposition logic expressed as code |

## What RLM gets right

RLM has two layers of orchestration. The outer layer is still a conversation-mediated tool loop: it calls the model, the model requests code execution, and the loop runs it in the REPL and feeds truncated output back. Inside the REPL, the model writes its own inner orchestrators — symbolic compositions of [agents](./agent-is-a-tool-loop.md) via recursive sub-agent calls.

The key move is that for the inner loop, the model *writes* the orchestrator rather than *being* it. A standard tool loop consults the model at each step: "what should we do next?" RLM has the model emit a batch or sequential loop as code — e.g., `results = [recursive_llm("summarize", chunk) for chunk in chunks]` (singleton batches executed sequentially) — so those inner dispatch decisions are authored by the model once and executed on a symbolic substrate. Bookkeeping for that inner orchestration lives in Python variables and the REPL stack rather than in conversation history, avoiding the [degraded scheduler](./llm-mediated-schedulers-are-a-degraded-variant-of-the-clean-model.md) failure mode for the delegated loop even while the outer tool loop remains conversation-mediated.

The model-authored orchestrators are structurally similar to what a programmer would write by hand — the symbolic orchestration over sub-agents that the [computational-model](../tags/computational-model-README.md) argument calls for. The practical appeal of RLM is how it packs this into the tool-loop model: once the runtime supplies a REPL and recursive sub-call primitive, the task author can delegate per-query dispatch logic to model-written code rather than authoring custom per-task orchestration code.

[Scheduler placement does not determine whether the strategy is reusable](./a-comparison-map-for-agent-orchestration.md#scheduler-placement-does-not-determine-whether-the-strategy-is-reusable). The two orchestration layers above establish where execution happens within a run. Reuse depends on what that implementation retains afterward.

## Ephemerality

In an RLM implementation that tears down its REPL after each query without a promotion path, the orchestrators are [ephemeral](./rediscovery-costs-on-recurring-tasks-can-justify-gated-code-reuse.md). A brilliant decomposition strategy discovered for one query is gone before the next query arrives. In the framework this KB develops elsewhere — [learning through retained artifacts](./deployed-systems-can-learn-from-feedback-with-fixed-model-weights.md), [codification](./codification-and-relaxing-navigate-the-bitter-lesson-boundary.md), [spec mining](./spec-mining-as-codification.md) — learning happens through the repo: generated artifacts enter version control, get tested, and become reusable infrastructure. An RLM implementation opts out of direct orchestrator reuse when it discards its generated code after each run. The [comparison of RLM, λ-RLM, Tendril, and llm-do](./rlm-tendril-and-llm-do-place-symbolic-work-at-different-persistence.md) establishes the REPL mechanism within an execution. Classifying any implementation as ephemeral requires evidence of what it retains after the response returns.

This is a genuine trade-off, not a deficiency. The repo-as-learning-substrate approach carries real costs (approval complexity, maintenance burden, the risk of [codifying vision features](./codification-and-relaxing-navigate-the-bitter-lesson-boundary.md)). Discarding generated orchestrators avoids much of that burden. If the REPL is restricted to pure computation with no side effects, the approval problem becomes much simpler because the generated code is not directly changing the world; the remaining concerns are mostly about cost, resource use, and output quality rather than side effects. And it's possible that accumulation will come through other paths: improved model capabilities that make re-derivation cheap, decomposition strategies learned in weights rather than repo artifacts, or mining the ephemeral code from execution logs — an out-of-band process could gather the generated orchestrators together with their prompts and results, and abstract recurring patterns into reusable knowledge.

---

Relevant Notes:

- [Ingest: Recursive Language Models - what finally gave me the 'aha' moment](../sources/recursive-language-models-what-finally-gave-me-the-aha-moment.ingest.md) — abstracted-from: concrete practitioner walkthrough of the REPL mechanism, within-run variable persistence, recursive sub-agent calls, symbolic variable return, and scaffold-level truncation; leaves post-return lifecycle and exact sub-call API unspecified
- [Bounded-context orchestration model](./bounded-context-orchestration-model.md) — grounds: the select/call loop with explicit state update that RLM's code expresses
- [LLM-mediated schedulers are a degraded variant of the clean model](./llm-mediated-schedulers-are-a-degraded-variant-of-the-clean-model.md) — contrasts: what happens when the LLM is the scheduler instead of writing it
- [Rediscovery costs on recurring tasks can justify gated code reuse](./rediscovery-costs-on-recurring-tasks-can-justify-gated-code-reuse.md) — mechanism: states the rediscovery and regression bet when generated scheduler code is discarded without a gated promotion path
