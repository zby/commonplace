---
description: "Why a replay-based runtime lifts the no-unrecorded-input rule from authors only by mediating every outside channel, why one embedded in an unmediated host language must state the rule instead, and what each costs"
type: types/note.md
traits: [title-as-claim, has-external-sources]
tags: [computational-model]
---

# What replay recovery demands depends on journal keys and mediation

Some runtimes recover a run by re-executing its program against a journal of recorded call results. Re-execution reaches the same calls only if every value the program reads between calls comes from the run's inputs, a recorded result, or its own state. Call this the **determinism rule**. Someone has to guarantee it, and only a party that controls a channel through which the program reads from or acts on the outside world can guarantee anything about that channel. The rule therefore falls on whoever owns the execution environment.

A runtime can spare the program's author the rule only by mediating every interaction the program has with the outside, so that every nondeterministic input becomes a recorded call. A runtime embedded as a library in an unmediated host language cannot do that. It must state the rule to the author, detect divergence at replay, and keep the program fixed. The rule can be moved but not removed. Moving it from the author to the host costs a restricted execution environment.

Three terms carry the argument:

- The **runtime** is the system that owns the call loop, keeps the journal and performs recovery.
- The **execution environment** is the interpreter or machine that runs the program, together with every interface through which the program reaches anything outside its own state.
- A **channel** (clock, randomness, files, network, subprocesses, native code, scheduling) is **mediated** when every use of it passes through the runtime, which can record it, replay it or refuse it.

## Why replay needs the rule

Replay against a journal is the run-time form of the conversion in [any barrier-delimited symbolic program with LLM calls is a batched select/call program](./any-symbolic-program-with-llm-calls-is-a-select-call-program.md):

- `select` runs the program against the journal until it blocks on calls the journal does not answer;
- `call_all` dispatches those calls;
- `transition` appends their results to the journal;
- `K` is the program reference, the run inputs and the journal.

The program's intermediate state is not stored. Recovery rebuilds it by re-executing the program and substituting recorded results.

That reconstruction inherits the lemma's limits. The lemma preserves only the LLM-call projection, and only when `K_total` contains every transition-relevant value. Some values the program reads are neither run inputs nor recorded results: a clock reading, a random draw, a file's contents, an environment variable, a network response, or the order in which concurrent calls completed. Each such value is transition-relevant state missing from `K`. If it differs on re-execution, the program can issue a call the journal never recorded or take a branch the live run did not take. From that point the journal no longer lines up with the program. Being code is not enough, because [code that reads a changing database is not deterministic merely because it is code](./llm-code-boundaries-are-natural-checkpoints.md).

The lemma lists three ways to handle an independently mutable environment: mediate it, checkpoint it, or represent it by recorded events. Under replay recovery the first and third are the same move, because a mediated channel is one whose uses become recorded events. Checkpointing state instead of re-executing is a different recovery mechanism; see Scope.

## Who can guarantee the rule

The rule constrains what the program reads through its channels. Each channel can be in one of three positions:

- **Mediated.** The runtime intercepts every use, records the request and the answer, and returns the recorded answer on replay. The read becomes a recorded call, and the author never needs to know. Removing the channel is a limiting case: if the runtime makes every use fail, the rule also holds, at the cost of the capability.
- **Offered.** The runtime provides a recording substitute, such as a clock function or a wrapper that records an operation's result, but the host language still exposes the direct channel. The rule becomes "use the substitute", and the author must follow it.
- **Unmediated.** The runtime does not see the channel. The rule falls on the author entirely.

A runtime lifts the rule from the author for exactly the channels it mediates. To lift it entirely, the runtime must mediate every channel, so the program must have no channel the runtime does not control. That is a property of the execution environment, not of the runtime's API. It holds when the environment's only outward interface is one the runtime implements, such as the host imports of a WebAssembly instance or a sandboxed interpreter without file, process or native-library access.

A runtime embedded as a library in a general-purpose host language cannot meet that condition. The host gives the program direct access to the clock, the file system, threads and native code, and the library is not on those paths. Three things remain available to it:

1. **State the rule** to the author, and offer recording substitutes for common channels.
2. **Detect divergence at replay** by comparing each call the re-executed program issues with the journal, either by sequence position or by a content key. Detection sees only divergence that reaches the call sequence. Divergence that changes only non-call effects or the final result goes undetected. Under position matching a mismatched call is an error. Under content keys it is a cache miss: the run pays to execute the call again but does not read a wrong result.
3. **Keep the program fixed** while its journal is in use, because a changed program is another source of divergence the runtime cannot rule out. The options for a run whose program does change are in [workflow compatibility across implementation changes](./workflow-compatibility-across-implementation-changes.md).

## Moved, not removed

Under both placements the rule says the same thing: no unrecorded input between calls. What changes is where it is enforced. In one case it is the author's discipline; in the other it is the environment's interface. Mediating the whole environment narrows what can run. Code that needs a channel the runtime does not implement, such as a native extension, a subprocess or an unported language runtime, cannot run inside it. The trade is between an obligation on the author and a restriction on the environment. No placement makes arbitrary host-language code safe to replay for free.

The fixed-program condition survives both placements. Mediation removes nondeterministic inputs; it does not stop the program from changing.

This qualifies [the practical scheduler is the host language](./the-practical-scheduler-is-the-host-language.md). That note lets ordinary host code play `select` and `K` until the run must outlive its process. Its Scope section lists what replay then requires. This note adds who carries those requirements. Once `K` is reified by replay, the source can stay in direct style. It stays *ordinary* host code only for an author who accepts the determinism rule, or inside an environment restricted enough that the runtime carries the rule.

## Applying the claim

Four systems supply the conditions to which the claim is applied. They are vendor statements and design records, not tests.

- **Golem** places the rule on the host. Its overview post says "There are no determinism rules because a WebAssembly instance reaches the outside world only through host calls, and Golem journals every one" ([Golem 1.6 overview](../sources/golem-cloud-whats-this-golem-cloud-thing-about.ingest.md), verbatim). The environment pays for this. "No agent, in any language, can spawn host processes or load native libraries" ([Golem 1.6 overview](../sources/golem-cloud-whats-this-golem-cloud-thing-about.ingest.md), verbatim). The JavaScript agents run on a QuickJS-based engine where "packages that need native C++ addons don’t" work ([Golem 1.6 overview](../sources/golem-cloud-whats-this-golem-cloud-thing-about.ingest.md), verbatim). "There is no Python SDK in Golem 1.6" ([Golem 1.6 overview](../sources/golem-cloud-whats-this-golem-cloud-thing-about.ingest.md), verbatim). The fixed-program condition remains: "an automatic update whose code diverges from the recorded history fails safely" ([Golem 1.6 overview](../sources/golem-cloud-whats-this-golem-cloud-thing-about.ingest.md), verbatim).
- **Temporal's Workflow Definition page** places the rule on the author. The author must ensure that the code "makes the same Workflow API calls in the same sequence, given the same input" ([Temporal Workflow Definition](../sources/temporal-workflow-definition.ingest.md), verbatim). Time and random numbers are offered channels: when the SDK's APIs for them are used, "the results are stored as part of the Event History" ([Temporal Workflow Definition](../sources/temporal-workflow-definition.ingest.md), verbatim). Divergence is detected at replay, where a mismatched Command means "the Workflow Execution returns a *non-deterministic* error" ([Temporal Workflow Definition](../sources/temporal-workflow-definition.ingest.md), verbatim). Programs stay fixed by keeping Workers "tied to specific code revisions" ([Temporal Workflow Definition](../sources/temporal-workflow-definition.ingest.md), verbatim) or by patching. The page does not say whether a particular Temporal SDK also restricts its environment, so this case shows the author-side placement as the page describes it, not as every SDK implements it.
- **Claude Code dynamic workflows** remove channels from the orchestration script. The script has no filesystem, shell or Node APIs, and `Date.now()`, `Math.random()` and argless `new Date()` throw ([review](../agentic-systems/reviews/claude-code-dynamic-workflows.md)). The script is therefore replay-safe without author discipline. The sub-agents it calls run in `acceptEdits` mode and edit files. That channel is outside the script's mediation, and the journal records each agent's result, not the file changes it made.
- **Commonplace's analysis and review workflows** are Python functions over a journal of answered calls. The analysis run pins its prepared worktree, and "a changed environment is a new run" ([ADR 118](../reference/adr/118-analyses-run-as-a-workflow-over-headless-harnesses.md)). An edited note opens a new review run rather than replaying the old one ([ADR 127](../reference/adr/127-review-runs-as-workflows-over-result-files.md)). The determinism of the Python code between calls is a convention that nothing enforces.

## Predictions

The claim forbids the following, so each prediction can be checked against a new system:

1. **A replay-based workflow library in an unsandboxed host language will not carry the rule for its authors.** Expect a stated rule, recording substitutes, a divergence check and some form of version pinning. A library that recovers by replay, runs unrestricted host code, and correctly replays programs that read the clock or the file system directly would refute the claim.
2. **A runtime that claims no author-side determinism rule will restrict its execution environment** by removed APIs, a sandbox, or a compilation target with a closed interface. A runtime that makes that claim while running unrestricted native code would refute the claim, unless its recovery turns out not to be replay.
3. **Under partial mediation, the effects that escape replay are exactly those that pass through unmediated channels.** In Claude Code's design these are the sub-agents' file edits. A system in which a channel outside the runtime's mediation is nonetheless replayed faithfully would refute this.

## Scope

- **Replay only.** The claim concerns recovery by re-executing the program against recorded results. Capturing a live continuation (serializing stack and heap, or a memory snapshot) restores state without re-running the code, so it does not need this rule; it needs serializable language state instead. That trade-off is not analysed here. When a snapshot is used only to shorten replay, the rule still applies to the replayed tail.
- **Mediating channels is necessary, not sufficient.** The instructions executed inside the environment must also be deterministic. A sandbox that records every outside read but executes nondeterministic instructions internally does not meet the rule.
- **External state stays outside the claim.** A journal replays decisions, not the world they changed, and a request sent but not recorded before a crash is resent. Only an idempotent receiver closes that window. Mediating every channel does not change this. [Non-LLM effects need separate semantics](./any-symbolic-program-with-llm-calls-is-a-select-call-program.md#non-llm-effects-need-separate-semantics).
- **Completion order counts as an input.** For concurrent calls, the order in which results arrive is a value the program may read, so it falls under the rule. How a journal should encode completion order and replay it is left open here.

## Open Questions

- How should a journal represent the completion order of concurrent calls so that code reacting to it replays faithfully?
- Can a runtime declare the set of channels it mediates, so an author knows exactly which reads remain their responsibility?

---

Relevant Notes:

- [Any barrier-delimited symbolic program with LLM calls is a batched select/call program](./any-symbolic-program-with-llm-calls-is-a-select-call-program.md) — grounds: replay rebuilds `K_total` by re-execution, and the lemma's call-projection limit is why unrecorded inputs break alignment
- [The practical scheduler is the host language, not a reified select](./the-practical-scheduler-is-the-host-language.md) — extends: its Scope section lists what replay requires once `K` is reified; this note assigns those requirements to the author or the environment owner
- [Bounded-context orchestration model](./bounded-context-orchestration-model.md) — grounds: the select/call loop that a replay journal reconstructs at run time
- [LLM↔code boundaries are natural checkpoints](./llm-code-boundaries-are-natural-checkpoints.md) — grounds: replay needs the state and external dependencies behind a result, not just the visible arguments
- [Workflow compatibility across implementation changes](./workflow-compatibility-across-implementation-changes.md) — extends: develops the pin, replay-compatible, migrate and restart options for the fixed-program condition that both placements leave in force
- [Golem 1.6 overview post](../sources/golem-cloud-whats-this-golem-cloud-thing-about.ingest.md) — abstracted-from: the host-side placement and the restricted environment that pays for it
- [Temporal Workflow Definition](../sources/temporal-workflow-definition.ingest.md) — abstracted-from: the author-side placement with offered recording APIs, divergence errors at replay and code-revision pinning
- [Claude Code dynamic workflows](../agentic-systems/reviews/claude-code-dynamic-workflows.md) — abstracted-from: removed channels in the script and unmediated sub-agent file edits, the partial-mediation case
- [ADR 118 — Analyses run as a workflow over headless harnesses](../reference/adr/118-analyses-run-as-a-workflow-over-headless-harnesses.md) — abstracted-from: a Python runtime that pins its environment and treats a changed environment as a new run
- [ADR 127 — Review runs as workflows over result files](../reference/adr/127-review-runs-as-workflows-over-result-files.md) — abstracted-from: replay of answered calls with determinism left to convention
