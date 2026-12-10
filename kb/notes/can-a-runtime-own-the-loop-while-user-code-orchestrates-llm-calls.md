---
description: "Reply to the proposal that an agent runtime should own the select/call loop like an operating system while workflow authors write direct-style LLM orchestration; says which restrictions replay imposes and who carries them"
type: types/note.md
traits: [has-comparison, has-external-sources]
tags: [computational-model]
---

# Can a runtime own the loop while user code orchestrates LLM calls?

The proposal: the agent runtime (the harness) should work like an operating system. It owns the single select/call loop. User code is written in direct style, as if it orchestrated LLM calls itself, with ordinary loops, branches and `agent()` calls. The select/call conversion lemma says any such program is a select/call program, so the runtime can do the conversion.

**Short answer: yes, but only for a restricted programming model, and the lemma does not supply the implementation.** The lemma shows that a qualifying program *has* a select/call form. It does not show that a runtime can extract that form behind code whose author ignores it. A runtime that does this by replay imposes three obligations: no unrecorded input between calls, a discipline for call identity and completion order, and a fixed program for the life of the run's record. Someone has to carry the first obligation. Either the author carries it, or the runtime carries it by owning the whole execution environment.

## What the idea gets right

Replay against a journal is the run-time form of the conversion in [any barrier-delimited symbolic program with LLM calls is a batched select/call program](../theory/any-symbolic-program-with-llm-calls-is-a-select-call-program.md):

- `select` runs the user program against the journal until it blocks on calls the journal does not answer;
- the runtime dispatches those calls;
- `transition` appends their results to the journal;
- the run state `K` is the program reference, the run inputs and the journal.

The source stays in direct style even when the run must outlive its process, through approval waits, crashes and restarts. Durable-execution frameworks such as Temporal and Golem work this way, and so do Claude Code dynamic workflows and Commonplace's Python workflows on Workjig. This also fits [the practical scheduler is the host language](../theory/the-practical-scheduler-is-the-host-language.md): host code keeps `select` and `K` latent, and the runtime reifies them only when the run outlives its process.

## Why the lemma is not the recipe

The lemma is an analytic result about the **LLM-call projection**: the same complete call specifications in the same barrier order. Each obstacle below is one of its own stated limits, met at run time. [Replay recovery puts its determinism rule on the environment owner](../theory/what-replay-recovery-demands-depends-on-journal-keys-and-mediation.md) gives the full argument.

**Effects and determinism between calls.** The lemma does not preserve non-LLM effects. Replay re-executes the code between calls, so that code must rebuild the same intermediate state. A clock read, a random draw, a file read that feeds the next prompt, or a network response that differs on replay can make the program issue a call the journal never recorded. A sub-agent that edits files is worse: the journal returns its cached result, but the files show whatever happened since. A journal replays decisions, not the world they changed.

**Call identity and completion order.** The lemma covers barrier-delimited batches. It excludes staggered overlap without a common barrier, which is the normal shape of a pipeline. Replay can still work if the journal is keyed by call identity rather than batch position, but two requirements follow. First, on replay every cached result resolves at once, in a different order from the live run. Code that reacts to completion order, such as first-finished-wins or `as_completed` loops, then takes a different path unless that order is also recorded. Second, call identity needs a definition. Position keys break when completion order varies. Content keys conflate deliberately repeated identical calls, such as sampling one prompt several times, unless the key carries a discriminator.

**Code changes mid-run.** The lemma assumes a fixed interpreter. A journal is valid only against the program that produced it, including prompt templates, instruction files and the runtime version. Content-keyed journals tolerate edits as a side effect: an unchanged call hits and an edited call misses. That is a cache rule, not a compatibility argument. A hit shows that the call is unchanged, not that the revised program means the same thing by its result. If a revision moves a source check before drafting, a cached draft can hit although the new prerequisite never ran. [Workflow compatibility across implementation changes](../theory/workflow-compatibility-across-implementation-changes.md) gives the real options: pin, keep replay compatibility, migrate, or restart.

## What durable-execution frameworks show

The following are vendor statements, not observed behaviour.

- **Temporal puts the determinism rule on the author.** Workflow code must make "the same Workflow API calls in the same sequence, given the same input". Non-deterministic work, including LLM calls, goes in Activities, whose results are recorded. Time and randomness come through SDK APIs that record their values. A mismatch at replay raises a non-determinism error ([Temporal Workflow Definition](../sources/temporal-workflow-definition.ingest.md)).
- **Golem moves the rule to the host.** It journals every host call: clock, randomness, HTTP, calls to other agents and tools. Its stated argument is that a WebAssembly instance reaches the outside world only through host calls, so authors get no determinism rules ([Golem 1.6 overview](../sources/golem-cloud-whats-this-golem-cloud-thing-about.ingest.md)). The price is a restricted environment. JavaScript agents run on a QuickJS-based engine, packages needing native C++ addons do not work, no agent can spawn host processes or load native libraries, and Golem 1.6 has no Python SDK.

Both keep the fixed-program condition. Temporal pins Workers to code revisions or requires patched code to stay replay-compatible. Golem keeps agents on their creation version by default, and an automatic update whose replay diverges from the recorded history fails and reverts ([Golem v1.5 agents](../sources/golem-cloud-v1-5-concepts-agents.ingest.md)). External state stays outside the record. Golem states that a request sent but not recorded before a crash is resent, and the only closure it offers is an idempotency key that the receiver honours ([Golem v1.5 reliability](../sources/golem-cloud-v1-5-concepts-reliability.ingest.md)). The Temporal pages read here do not cover that case.

Claude Code dynamic workflows take a middle position. Their orchestration script has no filesystem, shell or Node APIs, and clock and random calls throw. That makes the script replay-safe without author discipline. Their sub-agents still edit files, and the journal records each agent's result, not its file changes ([replay recovery note](../theory/what-replay-recovery-demands-depends-on-journal-keys-and-mediation.md#applying-the-claim)).

## What this means for someone building it

A workflow library in an unsandboxed host language cannot spare its authors the determinism rule. Workjig in Python is such a library, because Python gives the program direct access to the clock, files, threads and native code, and the library is not on those paths. It can do what Temporal does. It can state the rule and offer recording substitutes. It can detect divergence at replay; Workjig journals results under content keys, so divergence that changes a call's content becomes a cache miss ([ADR 119](../reference/adr/119-analysis-workers-launch-through-workjig.md)). And it can pin the program and environment. Commonplace's analysis workflow treats "a changed environment" as "a new run" ([ADR 118](../reference/adr/118-analyses-run-as-a-workflow-over-headless-harnesses.md)), and an edited note opens a new review run ([ADR 127](../reference/adr/127-review-runs-as-workflows-over-result-files.md)).

Sparing the author the rule requires owning the execution environment, as Golem does, and accepting that most existing code will not run there. In either design, sub-agents that edit files remain outside the journal. Review workflows avoid that problem rather than solving it. Workers write only captured output files in the run directory, and the single external effect is applied once, after approval ([ADR 127](../reference/adr/127-review-runs-as-workflows-over-result-files.md)).

## What is unsettled

Neither the Temporal nor the Golem pages say how the completion order of concurrent calls is encoded and replayed. Golem says the order is journaled, but not how. It is also open whether a durable agent file system, such as Golem's agent files kept beside the journal, can make sub-agent file effects replay-consistent or only detect divergence.

---

Relevant Notes:

- [Replay recovery puts its determinism rule on the environment owner](../theory/what-replay-recovery-demands-depends-on-journal-keys-and-mediation.md) — see-also: the full argument for why the rule falls on whoever owns the execution environment, with predictions and scope
- [Any barrier-delimited symbolic program with LLM calls is a batched select/call program](../theory/any-symbolic-program-with-llm-calls-is-a-select-call-program.md) — see-also: the conversion lemma, whose call-projection, barrier and fixed-interpreter limits are the three obstacles
- [The practical scheduler is the host language, not a reified select](../theory/the-practical-scheduler-is-the-host-language.md) — see-also: why host code keeps `select` and `K` latent, and what replay requires once they are reified
- [Workflow compatibility across implementation changes](../theory/workflow-compatibility-across-implementation-changes.md) — see-also: pin, replay-compatible, migrate and restart options for a run whose program changes
- [Bounded-context orchestration model](../theory/bounded-context-orchestration-model.md) — see-also: the select/call loop that a replay journal reconstructs
- [Temporal Workflow Definition](../sources/temporal-workflow-definition.ingest.md) — evidenced-by: author-side determinism rule, Activities, recorded time and randomness, divergence errors, Worker Versioning and patching
- [Temporal Event History walkthrough, TypeScript](../sources/temporal-event-history-typescript.ingest.md) — evidenced-by: position-based matching of Commands to Events, with no account of concurrent completion order
- [Golem 1.6 overview post](../sources/golem-cloud-whats-this-golem-cloud-thing-about.ingest.md) — evidenced-by: host-call journaling as the stated reason authors get no determinism rules, and the restricted environment that pays for it
- [Golem v1.5 agents](../sources/golem-cloud-v1-5-concepts-agents.ingest.md) — evidenced-by: version pinning by default and divergence-checked replay updates that revert on failure
- [Golem v1.5 reliability](../sources/golem-cloud-v1-5-concepts-reliability.ingest.md) — evidenced-by: at-least-once for the external request in flight, closed only by receiver-honoured idempotency keys
- [ADR 118 — Analyses run as a workflow over headless harnesses](../reference/adr/118-analyses-run-as-a-workflow-over-headless-harnesses.md) — evidenced-by: pinned worktree; a changed environment is a new run
- [ADR 119 — Analysis workers launch through Workjig](../reference/adr/119-analysis-workers-launch-through-workjig.md) — evidenced-by: Workjig journals results under content keys, so an edited call misses and an unedited one hits
- [ADR 127 — Review runs as workflows over result files](../reference/adr/127-review-runs-as-workflows-over-result-files.md) — evidenced-by: replay of answered calls, a new run for an edited note, and effects confined to run records
