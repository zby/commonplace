---
description: "Under replay recovery, how the journal matches calls and which channels the runtime mediates decide whether unrecorded input is a correctness hazard or a cost, who must prevent it, and whether the price is restriction, overhead or repeated work"
type: types/note.md
traits: [title-as-claim, has-external-sources, has-comparison]
tags: [computational-model]
---

# What replay recovery demands depends on journal keys and mediation

Some runtimes recover a run by re-executing its program against a journal of recorded call results. What that demands of the program is not one fixed determinism rule. Two independent design choices set it:

1. **Matching.** The journal answers a re-executed call either by the call's position in the sequence or by a key derived from the call: its content, the prefix of calls before it, or an explicit identity.
2. **Mediation.** The runtime mediates some of the program's channels to the outside, at some layer. It may mediate none and state the rule to the author. It may run the program in a restricted sub-environment that it or a library installs. Or it may mediate at a lower layer under unmodified code, such as the operating-system or hypervisor boundary.

For a given replay design, the two choices predict three things. They predict whether input the journal never recorded is a correctness hazard or only a cost. They predict who carries the obligation to prevent it. And they predict the currency the design pays in: restriction of what code can run, overhead and serialized execution, or repeated work.

The **runtime** is the system that owns the call loop, keeps the journal and performs recovery. A **channel** (clock, randomness, files, network, subprocesses, native code, scheduling, shared memory) is **mediated** when every use of it passes through the runtime, which can record it, replay it or refuse it.

## Replay is the select/call conversion at run time

Replay against a journal is the run-time form of the conversion in [any barrier-delimited symbolic program with LLM calls is a batched select/call program](./any-symbolic-program-with-llm-calls-is-a-select-call-program.md):

- `select` runs the program against the journal until it blocks on calls the journal does not answer;
- `call_all` dispatches those calls;
- `transition` appends their results to the journal;
- `K` is the program reference, the run inputs and the journal.

Recovery stores no intermediate state. It rebuilds that state by re-executing the program and substituting recorded results. It therefore inherits the lemma's limit: the conversion preserves the LLM-call projection only when `K_total` holds every transition-relevant value. A clock reading, a random draw, a file's contents, a network response or the completion order of concurrent calls is transition-relevant when it can change which call comes next or what that call asks. If such a value lies outside `K` and differs on re-execution, the program can issue a different call or take a different branch.

## Position matching needs faithful reproduction

Under position matching, the journal answers the n-th call with the n-th recorded result. That is correct only if re-execution reproduces the recorded call sequence. Every transition-relevant value the program reads between calls must therefore come from the run inputs, a recorded result or the program's own state. Call this the **determinism rule**.

Under position matching a violation is a correctness hazard. If divergence changes what the runtime checks at a position, such as the call's kind, replay stops with an error. If divergence changes only what it does not check, the program receives the result recorded for a different call. Temporal's concept page, for example, describes matching a scheduled Activity by type and ID without comparing arguments ([Temporal Workflow Definition](../sources/temporal-workflow-definition.ingest.md)). Either way, the runtime sees only divergence that reaches the call sequence.

## Key matching turns divergence into repeated work

Under key matching, a re-executed call hits when its key is in the journal, and a miss executes the call live. Divergence that changes a call's key therefore costs a repeated call instead of a wrong result. For those divergences the determinism rule is no longer a correctness requirement. It becomes a cost: the more unrecorded input changes between runs, the more work recovery repeats.

Key matching has limits of its own:

- **Control-flow-only divergence is not caught.** A branch that skips a call, or acts differently on a hit, leaves every issued key valid.
- **An incomplete key returns stale results.** A key that omits an input the result depends on returns the old result after that input changes. Identical calls deliberately repeated, such as two samples of one prompt, share a key and are conflated unless the key also carries an occurrence index, which brings position back.
- **A hit is not semantic compatibility.** After a program edit, a hit shows that the call is unchanged, not that the revised program means the same by its result.

## Mediation moves the obligation only for the channels mediated

Each channel stands in one of three positions:

- **Mediated.** The runtime intercepts every use, records the request and the answer, and returns the recorded answer on replay. The author need not know. Removing the channel, so that every use fails, is a limiting case: no value is read, at the cost of the capability.
- **Offered.** The runtime provides a recording substitute, such as a clock function, but the direct channel stays reachable. The rule becomes "use the substitute", and the author must follow it.
- **Unmediated.** The runtime does not see the channel. Its reads fall under the determinism rule, or, under key matching, under its cost.

A runtime takes the obligation off the author for the channels it mediates and for no others. Mediation can be placed in two ways, which pay in different currencies.

**Restricting what the program can reach.** The program runs in an environment whose only outward interfaces are ones the runtime implements. Code that needs a channel the runtime does not implement cannot run there. A library embedded in a general-purpose host language can install such a sub-environment for the code it loads, so being a library does not by itself leave the rule with the author. Whatever escape hatches the sub-environment leaves open stay with the author.

**Mediating at a lower layer.** An operating-system or hypervisor layer intercepts the boundary under unmodified code. The code can reach everything it could before, and its reads are recorded. The design pays instead in run-time overhead, logging volume, serialized or single-processor execution, platform requirements and, when replay serves recovery, delayed output. Nondeterminism below the intercepted boundary, such as shared-memory interleaving or nondeterministic instructions, is not an outward channel. It still has to be removed by serializing, trapping or patching.

This qualifies [the practical scheduler is the host language](./the-practical-scheduler-is-the-host-language.md). That note lets ordinary host code play `select` and `K` until the run must outlive its process, and its Scope section lists what replay then requires. Once `K` is reified by replay, direct-style host code stays *ordinary* only in three cases. An author may accept the determinism rule. The runtime may mediate the code's channels by restriction or at a lower layer. Or a key-matched journal may absorb divergence as repeated work.

## The fixed-program condition depends on matching

Under position matching, the condition is strict. An edit that adds, removes or reorders a call before the end of the journal shifts every later position, so the program must stay fixed while its journal is in use. Mediation does not relax this, because it removes nondeterministic inputs, not program change.

Under key matching, the condition relaxes into a cache rule, and which calls hit depends on the key. Under content keys, edited calls miss and run live, and unedited calls hit. Under prefix keys, calls before the first edited call hit. That call and every later call miss, edited or not, because each later key includes the edited call. Either way this is not a compatibility guarantee, for the reason given above: a hit does not show that the revised program reads the result the same way. The options for a run whose program changes are in [workflow compatibility across implementation changes](./workflow-compatibility-across-implementation-changes.md).

## External state stays outside every record

A journal replays decisions, not the world they changed. A request sent but not recorded before a crash is sent again, and only a receiver that deduplicates closes that window. No choice of matching or mediation changes this; see [non-LLM effects need separate semantics](./any-symbolic-program-with-llm-calls-is-a-select-call-program.md#non-llm-effects-need-separate-semantics).

## Applying the claim

The cases below supply initial conditions for the claim. They are vendor statements, a design paper and design records, not tests of it.

- **Golem: restriction, position matching, strict fixed program.** "There are no determinism rules because a WebAssembly instance reaches the outside world only through host calls, and Golem journals every one" ([Golem 1.6 overview](../sources/golem-cloud-whats-this-golem-cloud-thing-about.ingest.md), verbatim). The post adds that "even the order in which concurrent calls complete is journaled" ([Golem 1.6 overview](../sources/golem-cloud-whats-this-golem-cloud-thing-about.ingest.md), verbatim). The price is restriction: "No agent, in any language, can spawn host processes or load native libraries" ([Golem 1.6 overview](../sources/golem-cloud-whats-this-golem-cloud-thing-about.ingest.md), verbatim), and on its JavaScript engine "packages that need native C++ addons don’t" work ([Golem 1.6 overview](../sources/golem-cloud-whats-this-golem-cloud-thing-about.ingest.md), verbatim). The post implies position matching without stating it. The fixed-program condition stays strict: "an automatic update whose code diverges from the recorded history fails safely" ([Golem 1.6 overview](../sources/golem-cloud-whats-this-golem-cloud-thing-about.ingest.md), verbatim).
- **Temporal's concept page: the author carries the rule, with offered channels and position matching.** Workflow code must make "the same Workflow API calls in the same sequence, given the same input" ([Temporal Workflow Definition](../sources/temporal-workflow-definition.ingest.md), verbatim). Time and randomness are offered: when the SDK's APIs are used, "the results are stored as part of the Event History" ([Temporal Workflow Definition](../sources/temporal-workflow-definition.ingest.md), verbatim). The TypeScript walkthrough compares re-executed Commands with the recorded sequence ([Temporal Event History walkthrough](../sources/temporal-event-history-typescript.ingest.md)). On a mismatch "the Workflow Execution returns a *non-deterministic* error" ([Temporal Workflow Definition](../sources/temporal-workflow-definition.ingest.md), verbatim). Programs stay fixed by keeping Workers "tied to specific code revisions" ([Temporal Workflow Definition](../sources/temporal-workflow-definition.ingest.md), verbatim), or change only through patching that makes sure "your code changes are compatible across versions of your Workflow" ([Temporal Workflow Definition](../sources/temporal-workflow-definition.ingest.md), verbatim).
- **Temporal's TypeScript SDK: a library-installed sub-environment, partly mediating.** "Workflows run in a deterministic sandboxed environment" ([Temporal TypeScript workflow basics](../sources/temporal-typescript-workflow-basics.ingest.md), verbatim). Inside it, "functions like `Math.random()`, `Date`, and `setTimeout()` are replaced by deterministic versions" ([Temporal TypeScript workflow basics](../sources/temporal-typescript-workflow-basics.ingest.md), verbatim), and Workflow code may import only packages that do not reference Node.js or DOM APIs. The page does not name the isolation mechanism or say how such a reference is rejected. Escape hatches stay with the author: the `ignoreModules` list exempts a module, for use only when "you are certain that those APIs are not used at runtime" ([Temporal TypeScript workflow basics](../sources/temporal-typescript-workflow-basics.ingest.md), verbatim), and "branching on replay status breaks determinism" ([Temporal TypeScript workflow basics](../sources/temporal-typescript-workflow-basics.ingest.md), verbatim).
- **Claude Code dynamic workflows: removed channels, prefix keys, residual author obligations.** The orchestration script has no filesystem, shell or Node APIs, and `Date.now()`, `Math.random()` and argless `new Date()` throw ([review](../agentic-systems/reviews/claude-code-dynamic-workflows.md)). Each `agent()` result is journaled under its call prefix, and resume replays the unchanged prefix from cache and runs edited or new calls live, so most divergence costs repeated calls. The script is not replay-safe without author discipline. `pipeline` has no barrier between stages, so the order in which stages proceed depends on completion order, and the review describes no record of that order. The shared `budget` exposes `spent()` and `remaining()` reads that the script can branch on, and the review describes no record of them either. Both can change control flow without changing any key. The sub-agents edit files, and the journal records each agent's result, not its file changes.
- **Commonplace's Workjig workflows: content keys, unmediated host code, pinned ambient state.** Analysis and review workflows are Python functions over a journal of answered calls. Each answer is keyed by the prompt, the digests of the supplied inputs, the output names and the profile ([ADR 118](../reference/adr/118-analyses-run-as-a-workflow-over-headless-harnesses.md)), and Workjig journals results under content keys that tolerate edits ([ADR 119](../reference/adr/119-analysis-workers-launch-through-workjig.md)). ADR 119 states the key's gap itself: it cannot show that ambient files, tools or configuration stayed unchanged. So the run pins its prepared worktree, and "a changed environment is a new run" ([ADR 118](../reference/adr/118-analyses-run-as-a-workflow-over-headless-harnesses.md)). An edited note opens a new review run ([ADR 127](../reference/adr/127-review-runs-as-workflows-over-result-files.md)). Nothing mediates the Python between calls. Its determinism is a convention, and the content keys turn most breaches into repeated calls.
- **VMware FT: lower-layer mediation used for recovery.** The hypervisor "is able to capture all the necessary information" about nondeterministic operations ([VMware FT](../sources/vmware-ft-practical-fault-tolerant-vms.ingest.md), verbatim), and the paper claims it is "able to provide fault tolerance for any" x86 operating system and application ([VMware FT](../sources/vmware-ft-practical-fault-tolerant-vms.ingest.md), verbatim). A backup replays the primary's log and takes over on failure. The costs are those of lower-layer mediation. Measured performance ratios are 0.94 to 0.99, with logging bandwidth up to 18 Mbit/s: "SPECJbb2005 0.98 1.5 Mbits/sec MS-SQL DVD Store 0.94 18 Mbits/sec" ([VMware FT](../sources/vmware-ft-practical-fault-tolerant-vms.ingest.md), verbatim). Output waits: the primary may not send "an output to the external world, until the backup VM has received and acknowledged the log" ([VMware FT](../sources/vmware-ft-practical-fault-tolerant-vms.ingest.md), verbatim). The product supports "only uni-processor VMs." ([VMware FT](../sources/vmware-ft-practical-fault-tolerant-vms.ingest.md), verbatim), because on a multiprocessor nearly every access to "shared memory can be a non-deterministic operation." ([VMware FT](../sources/vmware-ft-practical-fault-tolerant-vms.ingest.md), verbatim). External state stays outside the record: "We cannot guarantee that all outputs are produced exactly once in a failover situation." ([VMware FT](../sources/vmware-ft-practical-fault-tolerant-vms.ingest.md), verbatim).
- **rr: lower-layer mediation during replay for debugging, not recovery.** rr records unmodified Linux programs at the system-call boundary and replays them for debugging. Its replay never resumes live execution, so it shows only that a lower layer can carry the rule during replay. The costs are of the lower-layer kind. It works only "if the CPU and operating system meet certain non-obvious constraints" ([rr](../sources/rr-record-replay-deployability.ingest.md), verbatim). It removes data races "by running only one thread at a time" ([rr](../sources/rr-record-replay-deployability.ingest.md), verbatim). Shared memory below its boundary is switched off: "We avoid the first three problems by automatically disabling use of shared memory with PulseAudio and X" ([rr](../sources/rr-record-replay-deployability.ingest.md), verbatim). On low-parallelism workloads, "Excluding make, RR’s recording slowdown is less than a factor of two." ([rr](../sources/rr-record-replay-deployability.ingest.md), verbatim).

## Predictions

Each prediction forbids an outcome that a new replay system could show.

1. **Position matching with unmediated channels puts the rule on the author.** A position-matched replay runtime that lets code read a channel it does not mediate will state a determinism rule and fail at replay, by error or wrong result, when code reads a transition-relevant value through that channel and the value differs on re-execution. A position-matched runtime that mediates nothing at a lower layer and still correctly replays programs whose direct clock or file reads change a later call and differ between runs would refute this.
2. **Claiming no author-side rule costs restriction, lower-layer overhead or repeated work.** A replay runtime that claims no author-side rule will restrict the channels its code can reach, mediate at a lower layer and pay in overhead, serialized execution or platform requirements, or match by key and pay in repeated calls. Key matching supports the claim only for divergence that changes a key; for divergence that changes control flow alone, a key-matched runtime still needs restriction or lower-layer mediation. A position-matched runtime that makes the claim while running unrestricted multithreaded native code on stock hardware, with no lower-layer interception and no measurable overhead, would refute this. So would a key-matched runtime that makes the claim, restricts and intercepts nothing, and still correctly replays programs whose unrecorded input changes control flow without changing any key.
3. **Under partial mediation, at least the unmediated channels escape replay.** Inputs read and effects made through a channel the runtime does not mediate are not reproduced by replay. Other things may escape too, such as nondeterminism below a lower-layer boundary. A system that faithfully replays a channel outside its mediation, without author discipline, would refute this.

## Scope

- **Replay only.** The claim concerns recovery by re-executing the program against recorded results. Capturing a live continuation (serializing stack and heap, or a memory snapshot) restores state without re-running the code. It needs serializable language state instead of this rule, and that trade-off is not analysed here. When a snapshot only shortens replay, the claim applies to the replayed tail.
- **Mediating channels is not sufficient.** The instructions executed inside the environment must also be deterministic. Nondeterministic instructions and shared-memory interleaving need their own treatment even when every outward channel is mediated, as VMware FT's uni-processor restriction shows.
- **Matching kinds can mix.** A journal may match by position and check a key at each position, or key by prefix. Its behaviour follows the part that decides a hit: position-checked journals keep the correctness hazard for whatever the check omits.
- **Completion order is an input.** For concurrent calls, the order in which results arrive is a value the program may read, so it falls under the rule or its cost. Golem states that it journals this order, and VMware FT fixes interrupt delivery to an instruction position. How an agent-call journal should encode and replay completion order is left open.

## Open Questions

- How should a journal represent the completion order of concurrent calls so that code reacting to it replays faithfully, and can a key-matched journal do so without reintroducing position?
- Can a runtime declare the set of channels it mediates, so an author knows exactly which reads remain their responsibility?

---

Relevant Notes:

- [Any barrier-delimited symbolic program with LLM calls is a batched select/call program](./any-symbolic-program-with-llm-calls-is-a-select-call-program.md) — grounds: replay rebuilds `K_total` by re-execution, and the call-projection limit is why unrecorded transition-relevant inputs break position matching
- [The practical scheduler is the host language, not a reified select](./the-practical-scheduler-is-the-host-language.md) — extends: says who carries the replay requirements its Scope section lists, and in what currency moving them off the author pays
- [Workflow compatibility across implementation changes](./workflow-compatibility-across-implementation-changes.md) — extends: develops the pin, replay-compatible, migrate and restart options for the fixed-program condition, which is strict under position matching and a cache rule under key matching
- [Golem 1.6 overview post](../sources/golem-cloud-whats-this-golem-cloud-thing-about.ingest.md) — abstracted-from: a restricted environment with every host call journaled and a strict fixed-program condition
- [Temporal Workflow Definition](../sources/temporal-workflow-definition.ingest.md) — abstracted-from: the author-side rule with offered recording APIs, divergence errors at replay, code-revision pinning and compatible patching
- [Temporal Event History walkthrough](../sources/temporal-event-history-typescript.ingest.md) — abstracted-from: position matching of re-executed Commands against the recorded sequence
- [Temporal TypeScript workflow basics](../sources/temporal-typescript-workflow-basics.ingest.md) — abstracted-from: a library-installed sandbox that mediates some channels and leaves escape hatches to the author
- [Claude Code dynamic workflows](../agentic-systems/reviews/claude-code-dynamic-workflows.md) — abstracted-from: removed script channels, prefix-keyed replay and unmediated sub-agent file edits
- [ADR 118 — Analyses run as a workflow over headless harnesses](../reference/adr/118-analyses-run-as-a-workflow-over-headless-harnesses.md) — abstracted-from: content-keyed answers with a pinned worktree standing in for what the key omits
- [ADR 119 — Analysis workers launch through Workjig](../reference/adr/119-analysis-workers-launch-through-workjig.md) — abstracted-from: content keys that tolerate edits and cannot see ambient state
- [ADR 127 — Review runs as workflows over result files](../reference/adr/127-review-runs-as-workflows-over-result-files.md) — abstracted-from: replay of answered calls, with an edited note opening a new run
- [VMware FT](../sources/vmware-ft-practical-fault-tolerant-vms.ingest.md) — abstracted-from: hypervisor-level mediation of unmodified guests used for recovery, paid in overhead, output delay and a uni-processor restriction
- [rr record and replay](../sources/rr-record-replay-deployability.ingest.md) — abstracted-from: system-call-level mediation of unmodified programs during replay for debugging, paid in serialized scheduling, disabled shared memory and platform constraints
