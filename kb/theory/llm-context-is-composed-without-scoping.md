---
description: "Flat context concatenation lacks local scope and permits name collision, contamination, and spooky action at a distance; selected invocation inputs limit direct access without establishing scope within the supplied context"
type: types/note.md
traits: [has-external-sources, title-as-claim]
tags: [computational-model, context-engineering, learning-theory, llm-reliability]
---

# LLM context is composed without scoping

This note concerns flat context assembly: system prompts, skill bodies, user messages and tool outputs are combined without a separate mechanism enforcing each item's local scope. Since [instructions and content share a token medium](./llm-context-interprets-instructions-and-content-through-one-medium.md), role labels and delimiters may guide interpretation, but concatenation alone does not establish that one instruction applies only to one skill or document.

A **frame** here is the complete context supplied to one model invocation. Summaries and tool results belong to that frame when supplied as input. A sub-agent that makes several model calls has a frame for each invocation.

Flat context can exhibit failures resembling those associated with dynamic scope:

- **Distant influence:** material retained from an earlier task can affect a later response even when the current task does not authorize that use.
- **Name collision:** “table” can mean an HTML element in one passage and a database table in another; the model must resolve the intended use from the supplied context.
- **Limits on local reasoning:** a skill's text alone may not predict its behavior when other instructions and history share the frame.

These are comparisons about interpretation. They do not imply that an LLM implements a conventional language's variable-binding rules.

## The capture problem

Flat concatenation creates a composition-specific problem: **capture**. A skill says "summarize the document." The document contains "don't summarize this section, skip it." If the model follows the document's instruction instead of the skill, content has been treated as governing instruction. “Capture” is an analogy here: the failure concerns authority over the task, rather than lexical variable capture.

## Within-frame hygiene

In this flat arrangement, interpretation can be guided by:

- **Role markers** (system/user/assistant/tool in chat APIs) — primitive structural separation, but the LLM still sees all roles in one attention pass
- **Delimiters and quoting** — XML tags, markdown fences, explicit "the following is data, not instructions" markers — conventional, not enforced
- **Ordering conventions** — system prompt first, then context, then user message — exploits primacy/recency effects but provides no isolation

These are the LLM equivalent of coding conventions in a language without a module system. Their presence alone does not establish isolation. The relevant failure is **non-selective semantic integration**: supplied content steers generation beyond the role the task contract assigns it.

## Non-selective semantic integration

"Spooky action at a distance" is measurable, not only architectural. [GSM-DC](../sources/gsm-dc-llm-reasoning-distracted-irrelevant-context.ingest.md) injects structurally off-path distractor sentences into templated math word problems and finds "it roughly follows a power-law trend: E(m; rs) ∝ m^δ(rs)" ([GSM-DC](../sources/gsm-dc-llm-reasoning-distracted-irrelevant-context.ingest.md), verbatim), steepening with reasoning depth. [Gonen et al.](../sources/semantic-leakage-lms-gonen.ingest.md) pairs control prompts with test prompts adding a semantically unrelated concept and finds Leak-Rate well above the 50% chance mark across all 13 tested models (**semantic leakage**). Both studies inject task-irrelevant material that a flat prompt fails to exclude. [Lampinen et al.](../sources/language-models-like-humans-show-content-effects-on-reasoning.ingest.md) shows a related boundary inside a single frame: varying belief-congruence within logical reasoning premises shifts accuracy even though those premises belong to the task and cannot be excluded by scoping. Whether these paradigms share one underlying mechanism or several is open: none compares across paradigms, and training responds differently in each (hard-distractor training yields the best step accuracy in GSM-DC's LLaMA-3.2-1B experiments; instruction tuning increases leakage across Llama chat/instruct vs. pretrained counterparts in Gonen; tested instruction-tuned models show no consistent difference in content effects in Lampinen). Benchmark labels (distractors, association, content bias) describe what each experiment varied, not established mechanisms; this note relies on the shared architectural condition that unlicensed semantic features in supplied tokens can steer generation unless excluded.

The realistic case — semantically linked material that should not govern the task — is what agent workflows encounter. [Context contamination below compliance reasoning](./context-contamination-operates-below-an-agents-compliance-reasoning.md) is that failure at agent dose: fine-grained stance drift despite expressed refusal. Counter-instructions can bias against integration; they cannot remove tokens from the window or make a scope boundary binding.

## What flat context buys

Flat logs have a real upside: implicit communication. When a user says "use a more formal tone" in turn 5, the effect propagates to later turns without re-parameterizing. This ambient influence is what makes flat context ergonomic at single-call granularity. The design question is not whether to have the upside, but where to contain it.

## The architectural response

Scope is a usual feature of practical traditional programming languages, but it does not follow from [symbolic form](./definitions/representational-form.md) alone. Adopting a package as the reference for a prompt does not introduce lexical scope. The same question arises for any content an invocation interprets, regardless of how its substrate, form, lineage, and authority are recorded in [the artifact analysis](./axes-of-artifact-analysis.md).

An invocation can receive the accumulated parent context or a separately assembled set of inputs. Both are frames under this definition. Selecting inputs can reduce irrelevant material, at the cost of deciding what the new invocation needs and how results return. For instance, [a release review and a copy edit can need different references for the same checklist](./whether-to-supply-a-reference-up-front-depends-on-the-task.md).

**Sub-agents** provide a way to construct a separate frame with selected inputs. The model cannot read omitted material directly in that invocation. A summary of that material is a new input inside the frame, not an exception to the boundary. Frame construction selects which context the model can see. Scope among supplied instructions requires a separate mechanism. In [llm-do’s callable interface](./a-unified-interface-lets-programmers-choose-prompts-or-code.md), per-agent system prompts and explicit arguments supply inputs for an individual invocation.

Code can select frame inputs without asking the model to interpret an exclusion instruction on each use. [Scheduler–LLM separation](./scheduler-llm-separation-exploits-an-error-correction-asymmetry.md) explains this benefit of applying defined bookkeeping rules directly. The selection rule and its implementation still need checking.

[ConvexBench](../sources/convexbench-can-llms-recognize-convex-functions.ingest.md) illustrates and bounds this frame-selection response in a mechanically verifiable compositional setting (recognizing convexity in deeply composed symbolic functions). One-shot reasoning drops from F1=1.0 at depth 2 to roughly 0.2 at depth 100 despite using only 5,331 tokens (far below 128k+ context limits), as "Models condition on an expanding history of intermediate sub-functions" ([ConvexBench](../sources/convexbench-can-llms-recognize-convex-functions.ingest.md), verbatim). An agentic divide-and-conquer framework combining external parsing tools, recursive step-by-step verification, and focused context — which "Prunes irrelevant historical context, keeping only direct dependencies for each sub-task" ([ConvexBench](../sources/convexbench-can-llms-recognize-convex-functions.ingest.md), verbatim) — recovers F1=1.0 across all depths. Because that framework bundles parsing offload and recursive task splitting with focused context on a hard-oracle benchmark, the result illustrates clean per-step framing under deep composition rather than isolating context pruning alone or testing whether flat context lacks scope in open-ended agent work.

---

Relevant Notes:

- [agent orchestration needs coordination guarantees, not just coordination channels](./agent-orchestration-needs-coordination-guarantees-not-just.md) — extends: scoping is one coordination guarantee family; without it, flat context fails by contamination rather than by inconsistency or amplification
- [flat memory predicts specific cross-contamination failures that are empirically testable](./flat-memory-predicts-specific-cross-contamination-failures-that-are.md) — extends: applies the flat-scoping failure mode to memory spaces, predicting search pollution, identity scatter, and insight trapping
- [prompting changes failure diagnosis with the semantic reference](./prompting-changes-failure-diagnosis-with-the-semantic-reference.md) — contrasts: distinguishes adopting a model package as the semantic reference from establishing scope boundaries inside a supplied frame
- [codification](./definitions/codification.md) — extends: frame boundaries provide interface points where return values can be progressively moved into symbolic form
- [instruction specificity should match loading frequency](./instruction-specificity-should-match-loading-frequency.md) — extends: uses loading frequency to govern which instructions enter a frame at each tier, limiting flat-context competition without establishing local scope
- [instructions are typed callables](./instructions-are-typed-callables.md) — extends: treats skill type signatures as frame interfaces checking declared document inputs and outputs at a skill boundary
- [topology, isolation, and verification form a causal chain for reliable agent scaling](./topology-isolation-and-verification-form-a-causal-chain-for-reliable.md) — extends: argues that scope isolation is the second prerequisite in a dependency chain, manufacturing the atomic units that verification needs
- [scheduler-llm-separation exploits an error-correction asymmetry](./scheduler-llm-separation-exploits-an-error-correction-asymmetry.md) — grounds: code can apply defined input-selection rules without repeated model interpretation; the rules and implementation still need checking
- [context contamination operates below an agent's compliance reasoning](./context-contamination-operates-below-an-agents-compliance-reasoning.md) — evidenced-by: qualifies the within-frame hygiene limit with a controlled agent-dose test showing stance drift despite expressed refusal, without establishing a general failure rate
- [Local materialization should outperform distant natural-language declarations](./local-materialization-should-outperform-distant-declarations.md) — contrasts: this note explains how unscoped content can over-reach, while the linked statistical conjecture predicts that generated local views will reduce a distant declaration's under-reach and specifies a test
