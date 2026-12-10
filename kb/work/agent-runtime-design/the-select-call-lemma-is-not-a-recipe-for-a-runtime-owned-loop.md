# The Select/Call Lemma Is Not a Recipe for a Runtime-Owned Loop

## Status

Workshop residue, 2026-12-10. The argument that stood here was promoted the same day:

- [Can a runtime own the loop while user code orchestrates LLM calls?](../../notes/can-a-runtime-own-the-loop-while-user-code-orchestrates-llm-calls.md) is the reply to the recurring idea: the three obstacles, what Temporal and Golem show, and what it means for a builder.
- [What replay recovery demands depends on journal keys and mediation](../../theory/what-replay-recovery-demands-depends-on-journal-keys-and-mediation.md) carries the explanation: how the journal matches calls and which channels the runtime mediates set what replay demands and what it costs.

This file keeps what those notes do not carry: details that only the Claude Code review supports, one untraced observation, the bearing on this workshop, and the open questions.

## Claude Code details left out of the reply

The reply cannot link [the Claude Code dynamic-workflows review](../../agentic-systems/reviews/claude-code-dynamic-workflows.md), because the notes collection does not authorise that destination. Two details therefore stayed here:

- **Barriers.** Claude Code's `pipeline` runs each item through all stages with no barrier between stages, and its tool contract makes pipelining the default. A shipped system thus already works outside the barrier-delimited class the lemma covers.
- **Edit tolerance.** Its resume replays the unchanged prefix and runs edited or new calls live. This is the same cache-rule tolerance that Workjig's content keys give ([ADR 119](../../reference/adr/119-analysis-workers-launch-through-workjig.md)), and it carries the same limit: a hit shows the call is unchanged, not that the revised program means the same thing by its result.

## Untraced observation

Python cannot enforce the determinism rule. The analysis workflow code reads the wall clock in places (for example `src/commonplace/lib/agentic_analysis/opening.py`). Nobody has traced whether any such value reaches a call's content or control flow. With a content-keyed journal, nondeterminism that changes call content becomes a cache miss: the run pays to execute the call again but does not read a wrong result. Nondeterminism that changes only control flow is not caught this way.

## Bearing on the workshop

The [protected-waist thesis](./runtime-minimality-is-a-protected-waist-not-a-small-feature-list.md) puts continuation recovery in the protected runtime and wants every execution strategy above it to vary. If continuation recovery is implemented by replay, the runtime imposes the determinism rule on every program in the execution plane, including model-authored ones. That is a semantic commitment of the waist, and it should be counted as one. The [dynamic-extension pilot](./dynamic-extension-mechanism-pilot.md) records the related split between session journaling and artifact persistence; the journal also constrains what the journaled program may do.

## Open questions

- When is capturing a live continuation (serializable coroutines or stack snapshots) cheaper than imposing replay determinism? Capture avoids the determinism rule but needs serializable language state and still does not restore the world.
- Can a runtime derive stable call identity without the author's help when identical calls are deliberately repeated?
- How do Temporal and Golem encode and replay the completion order of concurrent calls? Golem's [1.6 post](../../sources/golem-cloud-whats-this-golem-cloud-thing-about.ingest.md) says the order is journaled but not how; Temporal's [Event History walkthrough](../../sources/temporal-event-history-typescript.ingest.md) uses only sequential examples. The TypeScript SDK's concurrency guide is the likely next source.
- Is a per-run isolated workspace (worktree snapshot or overlay), or a durable agent file system such as Golem's, a sufficient way to bring sub-agent effects inside the journal's replay rule, or only a way to detect divergence?
