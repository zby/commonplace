---
description: "How LLM programs run: what instructions mean, where scope is enforced, who schedules bounded calls and how state survives interruption."
type: types/tag-readme.md
---

# Computational model

Assign this tag to explanations or comparisons of how bounded LLM calls interpret instructions, how scope and state work, or how a system orchestrates calls. Include limits of these mechanisms and all members of the child tag prompt-semantics. Merely using a model or tools is insufficient. What knowledge reaches a call, how components are arranged and how systems learn are neighboring questions. Use both tags when both subjects receive substantive treatment.

Start small with [the agent as a tool loop](../theory/agent-is-a-tool-loop.md): prompt, available actions and stopping condition. For the formal account, the [bounded-context orchestration model](../theory/bounded-context-orchestration-model.md) describes closed-world workflows with explicit state and symbolic control. The scheduler selects independent calls and waits for the batch to finish. The [select/call lemma](../theory/any-symbolic-program-with-llm-calls-is-a-select-call-program.md) gives the conditions for rewriting a program in this form and what the conversion preserves.

## What does the model interpret?

- [Instructions and data](../theory/llm-context-interprets-instructions-and-content-through-one-medium.md) — why shared text makes extension easy but quoted content can still steer behavior.
- [Scope](../theory/llm-context-is-composed-without-scoping.md) — restricting what enters a call need not keep a rule local within it.
- [Code as text or operation](../theory/code-complements-weight-prompt-with-symbolic-operations.md) — distinguish who wrote a snippet from whether the model reads it or a runtime executes it.
- [One interface for prompts and code](../theory/a-unified-interface-lets-programmers-choose-prompts-or-code.md) — what changes in input strictness and execution even when callers keep the same name.

## How much work does an instruction leave to the call?

- [Writing styles](../theory/writing-styles-are-strategies-for-managing-underspecification.md) — five ways context files narrow the range of interpretations.
- [Indirection](../theory/model-resolved-indirection-adds-interpretation-work-to-llm-execution.md) — when to spell out a value depends on whether code or the model resolves the reference.
- [Frontloading](../theory/frontloading-spares-execution-context.md) — compute known inputs before the call and insert the results to save context.
- [Local materialization](../theory/local-materialization-should-outperform-distant-declarations.md) — would it help to render a canonical fact beside each use instead of declaring it once at a distance? An untested conjecture.

## What should run together?

- [Context efficiency](../theory/context-efficiency-is-the-central-design-concern-in-agent-systems.md) — what one call can handle versus what all calls cost.
- [Retrieval or reasoning?](../theory/access-burden-and-transformation-burden-are-distinct-query-dimensions.md) — would the work still be difficult with exactly the right inputs?
- [Decomposition](../theory/decomposition-heuristics-for-bounded-context-scheduling.md) — separate selection from joint judgment, choose extracts or full inputs and save reusable results.
- [The heaviest branch](../theory/feasibility-is-the-heaviest-forks-net-load.md) — after delegation, check the largest remaining load, including complexity and interference.
- [Coordination guarantees](../theory/agent-orchestration-needs-coordination-guarantees-not-just.md) — distinguish contamination, disagreement across agents and errors amplified by combining results.

## Who decides what runs next?

- [Trace a bad step](../theory/agent-runtime-analysis-should-separate-scheduling-context-state.md) — did the system choose the wrong action, assemble the wrong inputs or rely on incorrect external state?
- [What does a completed step guarantee?](../theory/a-comparison-map-for-agent-orchestration.md) — when composing skills or comparing runtimes, distinguish who schedules each call, what the next step receives and what the caller can infer from completion. Reusing a strategy differs from resuming a run.
- [Statechart or program?](../theory/statecharts-and-programs-differ-in-what-they-show-not-compute.md) — which makes fixed reactions, recursion or data-dependent branching easier to see?
- [Scheduling in conversation](../theory/llm-mediated-schedulers-are-a-degraded-variant-of-the-clean-model.md) — what summarizing, saving state externally and moving control into code each recover.
- [Host language as scheduler](../theory/the-practical-scheduler-is-the-host-language.md) — compose loops that return to the caller and take different tools and stop conditions per call.
- [Claude Code dynamic workflows](../agentic-systems/reviews/claude-code-dynamic-workflows.md) — which decisions a model-written JavaScript program controls and which the harness keeps.

## What survives between calls or across restarts?

- [Session history](../theory/session-history-should-not-be-the-default-next-context.md) — keeping a transcript need not mean loading it into the next call.
- [Context operations](../theory/context-operation-interface-bounds-context-policy.md) — can the interface even assemble the desired view of stored state, regardless of policy?
- [Runtime-owned loop](../notes/can-a-runtime-own-the-loop-while-user-code-orchestrates-llm-calls.md) — why replaying ordinary user code to recover orchestration requires programming restrictions.
- [Replay journals](../theory/what-replay-recovery-demands-depends-on-journal-keys-and-mediation.md) — when an unrecorded input risks a wrong result rather than extra work. Check call matching and which channels the runtime controls.
- [Changing code mid-run](../theory/workflow-compatibility-across-implementation-changes.md) — keep old code, preserve replay, migrate state or restart? Account for effects already produced.

## Did execution follow the plan?

- [Three-way diagnosis](../theory/llm-output-deviation-requires-three-way-diagnosis.md) — distinguish specification gaps, interpreter errors and variation across runs.
- [Scheduler bookkeeping](../theory/scheduler-llm-separation-exploits-an-error-correction-asymmetry.md) — when enforcing transitions in code might cost less than checking and repairing model decisions.
- [OpenProse](../theory/specification-level-separation-recovers-scoping-before-it-recovers.md) — how a model-interpreted workflow can isolate calls without enforcing bookkeeping rules in code.
- [Success by fallback](../theory/final-task-success-does-not-establish-intended-path-health.md) — what to record when a workaround could produce the same result.

## Related Tags

- [Prompt semantics](./prompt-semantics-README.md) — child tag; keep computational-model on every member. Does English or an adopted model package fix meaning? What evidence supports predictions?
- [Context engineering](./context-engineering-README.md) — routing and loading knowledge for each call.
- [Architecture](./architecture-README.md) — how components divide responsibility.
- [Learning theory](./learning-theory-README.md) — how systems learn and improve.
- [LLM reliability](./llm-reliability-README.md) — detecting and correcting deviations from requirements.

---

Agent Notes:
- 2026-03-10: the Scheduling & Orchestration cluster plus the Multi-Agent Aggregation note formed the core of a paper-outline workshop presenting the scheduling model for an academic audience; that workshop was local scratch, not a durable citation target.
