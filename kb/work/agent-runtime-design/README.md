# Workshop: Agent Runtime Design

## Question

What must an agent runtime provide to turn bounded model calls into governable, long-lived work? Which state, effects, guarantees, and control operations belong to the runtime, and which must it expose to a CLI, TUI, API client, or host application?

## Why this workshop exists

The agent-memory work established a useful sequence: start from what future work needs, derive requirements and boundaries, and only then turn the stable comparison lens into a review type and writing workflow. Its durable results are [Designing a Memory System for LLM-Based Agents](../../theory/designing-agent-memory-systems.md) and the [Checklist for Agentic Memory Systems](../../notes/checklist-for-agentic-memory-systems.md). Its first typed output, the [agent-memory-system review type](../../agent-memory-systems/types/agent-memory-system-review.md) with a review-writing skill, is now historical: the skill was retired in commit `6b550e269`, and memory analysis runs as the [memory analyst job](../../agentic-system-analyses/instructions/analyse-agentic-system/jobs/analyse-memory.md) of [`analyse-agentic-system`](../../agentic-system-analyses/instructions/analyse-agentic-system/SKILL.md), producing a [memory report](../../agentic-system-analyses/types/agentic-system-memory-report.md) inside each analysis set. The sequence still holds; its typed end point moved from a public review to a member of an analysis set.

Agent-runtime coverage has reached the point where the same move is useful. [`kb/agentic-system-analyses/`](../../agentic-system-analyses/README.md) holds code-grounded analyses of execution loops, orchestration APIs, context assembly, sub-agent coordination, permission boundaries, durable state, recovery, and self-modification. Each set includes a [runtime report](../../agentic-system-analyses/types/agentic-system-runtime-report.md), so the analyses now share a descriptive runtime contract. They do not share a requirements-derived account of what a runtime must provide.

This workshop develops that account. First it must determine what work an agent runtime is responsible for, distinguish the runtime from its clients and surrounding application, and identify which differences support fair comparison across unlike systems.

## Status review, 2026-12-07

At the operator's direction, the workshop was checked against its background notes and the current KB. The question and working boundary stand. Three things changed around it:

- **The review method was absorbed.** Target classification, the evidence states, the guarantee-strength vocabulary, alternate-path tracing, forcing cases and the guarantee ledger now live in [`analyse-agentic-system`](../../agentic-system-analyses/instructions/analyse-agentic-system/SKILL.md), its [runtime job](../../agentic-system-analyses/instructions/analyse-agentic-system/jobs/trace-runtime.md), the [boundary type](../../agentic-system-analyses/types/agentic-system-boundary.md) and the [analysis records](../../agentic-system-analyses/instructions/agentic-analysis-records.md). Some of that wording entered the method from this workshop in August. Under ADR 102 the analysis collection owns the method; changes go through its [method-maintenance procedure](../../agentic-system-analyses/instructions/maintain-analysis-method.md), which forbids using workshops as execution inputs. The planned `agent-runtime-review` type and writing skill are therefore moot.
- **What remains this workshop's own is normative theory.** The requirements map (common floor, conditional bundles, externalization), the [protected-waist account of runtime minimality](./runtime-minimality-is-a-protected-waist-not-a-small-feature-list.md), the [approval protocol](./capabilities-are-the-clean-interface-for-user-approval.md), extension horizons, and the runtime/client role map. The analysis method is descriptive and makes none of these claims.
- **Pilot evidence aged.** Retained analyses at newer revisions now exist for Exo, Swamp, Fractal, Tendril and Agno. The Exo analysis contradicts the pilot's approval finding; see the dated notes in the [Pi–Swamp–Exo pilot](./review-protocol-pilot-pi-swamp-exo.md) and the [requirements map](./agent-runtime-requirements-map.md). No retained analysis exists yet for core Pi, llm-do, PydanticAI, DSPy or Claude Code dynamic workflows, so those pilot findings stand on their own evidence.

Terminology: the convention below prefers **agent runtime**, but `kb/theory/` mostly says **harness** (76 files against 7), the more popular term. The operator decided on 2026-12-07 to tolerate the duplication for now: both terms name the same architectural object, and neither is registered.

## Working boundary

For this workshop, the **agent runtime** is the operational system that turns model judgments into situated work across time. Its starting decomposition separates [scheduling, context assembly, and external state and action services](../../theory/agent-runtime-analysis-should-separate-scheduling-context-state.md). That note treats them as analytical responsibilities, not mandatory module boundaries; this workshop's older files call them scheduler, context engine, and execution substrate. The split is a hypothesis to test rather than a fixed definition. Runtime policy, durable run state, delegation, recovery, and event protocols may require sharper treatment.

A **runtime client or interface** lets a person or application operate that system. It can configure and start work, project runtime state, carry steering and authority decisions back into execution, and expose interruption or recovery controls. A TUI, CLI, API callback, organizational policy service, or headless runner can play this role. Runtime and client may share one process without becoming the same architectural responsibility.

User approval is the forcing case for the boundary. An effect may remain pending until policy or a person grants or denies authority. The first working thesis is that [capability requests and scoped grants are the clean interface for this decision](./capabilities-are-the-clean-interface-for-user-approval.md). The runtime derives and enforces the request; a client presents an unresolved decision and returns the answer.

Approval also exposes a deeper runtime requirement: the dependent effect must remain blocked while the operational system either retains a continuation or ends with typed pending work that can be re-entered later without replaying the effect. The recent [recursive-agent architecture ingest](../../sources/jdegoes-recursive-agent-architecture-2081854216264392934.ingest.md) makes the durable case explicit through pending work, effect guarantees, recovery, and capability-bounded enforcement.

Memory-system internals are covered by the memory members of the [retained analyses](../../agentic-system-analyses/README.md), with [Agentic Systems](../../agentic-systems/README.md) as the entry point; [`kb/agent-memory-systems/`](../../agent-memory-systems/README.md) is historical and frozen. This workshop asks what runtime contract consumes memory and makes its consequential state or controls available. A builder or improvement plane that changes the runtime must also be distinguished from the runtime version currently executing work.

## Current working material

- [Question map](./question-map.md) — initial scenarios, pressure areas, comparison tests, and open questions.
- [Capabilities are the clean interface for user approval](./capabilities-are-the-clean-interface-for-user-approval.md) — first working thesis: capability requests, policy, scoped grants, correlated pending-decision resolution, and the bidirectional runtime-client protocol.
- [Runtime minimality is a protected waist, not a small feature list](./runtime-minimality-is-a-protected-waist-not-a-small-feature-list.md) — second working thesis: protect cross-cutting invariants while letting the model author run-local symbolic control programs, and reserve runtime self-modification for durable self-generated changes to the runtime's own organization.
- [Pi subprocess subagents expose an approval-routing choice](./pi-subprocess-subagents-expose-an-approval-routing-choice.md) — pinned baseline evidence: Pi assigns child tool allowlists but does not route child effect approvals to the parent UI, exposing operator attention and escalation as comparison questions rather than settled requirements.
- [Provisional agent-runtime review protocol](./agent-runtime-review-protocol.md) — code-grounded source-inspection procedure and fixed evidence-and-boundary spine, with conditional lenses for execution, authority, approval, delegation, dynamic extension, recovery, and control.
- [Review-protocol pilot: Pi, Swamp, and Exo](./review-protocol-pilot-pi-swamp-exo.md) — first test across a small coding runtime, a durable distributed automation plane, and a reflective self-modifying system.
- [Dynamic-extension mechanism pilot](./dynamic-extension-mechanism-pilot.md) — compares RLM programs, Claude Code's workflow subsystem, Tendril capabilities, and llm-do callables without treating those mechanisms as peer runtimes; separates artifact persistence from later activation.
- [Provisional agent-runtime requirements map](./agent-runtime-requirements-map.md) — derives mandatory review records, a candidate common floor, conditional requirement bundles, and externalization contracts from the first two pilots.
- [Code-grounded runtime pilot: Fractal and llm-do](./fractal-llm-do-code-grounded-runtime-pilot.md) — traces two runtime-facing systems with explicit externalized boundaries, tests the common-floor and approval requirements, and separates conversational continuity, process-local state, durable continuation, and later extension activation.
- [Code-grounded boundary pilot: PydanticAI and DSPy](./pydantic-ai-dspy-code-grounded-boundary-pilot.md) — tests an embedded inner runtime and a host-language computation library, broadens approval to terminal deferral and re-entry, and establishes target classification as a substantive review result.
- [The select/call lemma is not a recipe for a runtime-owned loop](./the-select-call-lemma-is-not-a-recipe-for-a-runtime-owned-loop.md) — residue of an argument promoted on 2026-12-10 to a [reply note](../../notes/can-a-runtime-own-the-loop-while-user-code-orchestrates-llm-calls.md) and a [theory note](../../theory/replay-recovery-puts-its-determinism-rule-on-the-environment-owner.md); keeps the open questions on completion order, call identity and sub-agent file effects, and the bearing on the protected waist.
- [Agentic-system analyses](../../agentic-system-analyses/README.md) — current code-grounded evidence base, with a runtime report per system; [Agentic Systems](../../agentic-systems/README.md) holds authored reviews and comparisons, including the empty [runtime comparison lens](../../agentic-systems/comparisons/runtime/README.md).
- [Agent runtime decomposition](../../theory/agent-runtime-analysis-should-separate-scheduling-context-state.md) — starting diagnostic split of responsibilities, not a fixed component model.
- [Bounded-context orchestration model](../../theory/bounded-context-orchestration-model.md) — conditional select/call normal form for closed-world workflows with shared barriers.
- [The practical scheduler is the host language](../../theory/the-practical-scheduler-is-the-host-language.md) — ordinary code carries `select` and run state; a runtime reifies the continuation only on lifetime or capacity mismatch.
- [Why a harness function is external predicts its fate across upgrades](../../theory/why-a-harness-function-is-external-predicts-its-fate-across-upgrades.md) — argues that the protected waist should stay stable across model upgrades: its functions sit outside the model for reasons capability gains do not remove, while capability compensation belongs in replaceable strategy.
- [Rediscovery costs on recurring tasks can justify gated code reuse](../../theory/rediscovery-costs-on-recurring-tasks-can-justify-gated-code-reuse.md) — conjecture on when promoting a run-local program into a durable capability pays.
- [Workflow compatibility across implementation changes](../../theory/workflow-compatibility-across-implementation-changes.md) — options for unfinished work when guest or runtime code changes: pin, replay, migrate, or restart.
- [Agent orchestration occupies a multi-dimensional design space](../../theory/a-comparison-map-for-agent-orchestration.md) — warning against ranking runtimes on one ladder.
- [Runtime structure determines governance control surfaces](../../theory/runtime-structure-determines-governance-control-surfaces.md) — starting account of how architecture constrains intervention and audit.
- [Your Old Agent Architecture Is Dead… Meet Its Replacement](../../sources/jdegoes-recursive-agent-architecture-2081854216264392934.ingest.md) — argument that approval and irreversible work require durable suspension and effect guarantees from the execution substrate.

## Possible graduated artifacts

The analysis may earn some or all of these artifacts:

- a synthesis note in `kb/theory/` explaining the agent-runtime boundary and the requirements that follow, including the protected-waist account;
- a small requirements inventory, split only where individual requirements are useful on their own, as theory claims or a `kb/notes/` checklist on the model of the memory checklist;
- method changes to the analysis runtime job, runtime report type or analysis records, made through the analysis collection's method-maintenance procedure, for fields the pilots showed to discriminate (for example approval resolution shape, extension horizon, or a role map);
- controlled fields for the [runtime comparison lens](../../agentic-systems/comparisons/runtime/README.md), with per-value evidence as in the memory-profile precedent (ADRs 093 and 107), if repeated fields prove useful.

These are possible outputs, not a required package. A code-grounded `agent-runtime-review` type and writing skill were planned here before 2026-12-07; they are superseded by the analysis workflow (see the status review). Do not add analysis fields until they discriminate real systems and change an architectural judgment.

## Working conventions

- Derive requirements from concrete work stories and observable failures, not feature catalogues.
- Keep unconditional requirements separate from scenario-dependent capabilities.
- Record separately what the runtime implements, what a client exposes, what policy decides, and what remains with the user or host application.
- Separate protected runtime mechanisms from extensible execution policies. Record authorship, persistence, and change target independently: generated ephemeral code, externally authored durable extensions, durable generated capabilities, and runtime self-modification are different cases.
- Make commit-pinned code inspection the primary evidence for runtime ownership, wiring, alternate paths, and enforcement claims. Use focused tests or first-hand operation for deployment behavior that static inspection cannot establish. Documentation-only and closed-source evidence may generate questions or support a mechanism analysis, but does not by itself validate the code-grounded review contract.
- Keep memory-system internals out of scope while recording the runtime-side memory contract.
- Treat current review headings as evidence about useful questions, not as a schema to preserve.
- Use **harness** only when preserving a source's own terminology; use **agent runtime** for the architectural object studied here.

## What closes the workshop

The workshop closes when it has:

1. a requirements map grounded in several materially different work stories and their failure modes;
2. a clear boundary among model, runtime, runtime client or interface, host application, memory subsystem, and builder or improvement plane;
3. requirements checked against heterogeneous systems, including at least one interactive runtime, one durable or distributed runtime, and one self-modifying or builder-oriented system. The pilots did this at older revisions; the retained analyses of Exo, Swamp and Fractal now allow a recheck at newer ones;
4. an explicit account of which requirements are general, conditional, or externalized;
5. durable conclusions promoted to the appropriate library collections.

If the conclusions include fields that discriminate real systems, propose them as analysis-method changes or runtime comparison fields rather than a separate review type. Then remove this workshop and its entry from the active-workshop index.
