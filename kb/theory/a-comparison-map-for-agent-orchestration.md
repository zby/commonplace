---
description: "Six questions for comparing agent runtimes, including how to distinguish rerunning a strategy from resuming a task and seeing completion from receiving a handoff."
type: types/note.md
traits: [has-comparison, has-external-sources]
tags: [computational-model]
---

# A comparison map for agent orchestration

Suppose two runtimes both execute model-written code outside the chat. Can tomorrow's task reuse today's script? Can an interrupted task resume after its third worker finishes? Knowing where the code ran answers neither question. To compare the runtimes, distinguish where decisions execute, how work is divided, what persists, how workers communicate, what that communication guarantees, and what the caller gets back.

## Scheduler placement

**What chooses the next call?** In a conversation, the model may read a result and choose the next tool. In a [symbolic scheduler](./bounded-context-orchestration-model.md), code can branch on explicit state without consulting the model again. Identify the loop being compared: in [RLM](./rlm-can-run-model-written-orchestrators-without-keeping-them-for-reuse.md), an outer conversation can ask a REPL to run a program whose inner loop dispatches sub-agents. The model wrote that loop; it need not decide each iteration in conversation.

## Persistence horizon

### Scheduler placement does not determine whether the strategy is reusable

In [Claude Code dynamic workflows](../agentic-systems/reviews/claude-code-dynamic-workflows.md#promotion-path), a background runtime executes a model-written script. The operator can leave it as a one-off or save that same script as a command for later tasks. Saving changes what the next task can invoke, not where the scheduler runs.

**Rerunning is not resuming.** Suppose a script asks five reviewers to inspect five files. Saving the script lets you apply that procedure to five *different* files tomorrow. Resuming today's review after the third result requires knowing which three calls finished and what they returned. In the [reviewed runtime](../agentic-systems/reviews/claude-code-dynamic-workflows.md#the-api-surface), a session-local journal supplies cached call results; saving the command does not preserve that journal across sessions. Conversely, a runtime could checkpoint the three results for this task without offering the procedure as a command for the next one.

**A runnable script need not be worth keeping.** If the five-file review is a one-off and its strategy never fits another task, the saved command remains runnable but saves no future work. If the same review recurs weekly, the strategy may repay the cost of checking and maintaining it. That is the [economic argument for selective retention](./orchestration-strategies-and-run-state-have-opposite-persistence.md), not a condition for identifying what the runtime can keep.

When a source documents variables surviving between REPL calls but stops at response return, record *post-return retention unknown*, not *discarded*. The [RLM and λ-RLM comparison](./rlm-tendril-and-llm-do-place-symbolic-work-at-different-persistence.md) makes that distinction for both systems.

## Decomposition-policy artifact

**What tells the scheduler how to divide the task?** A playbook might say “assign one reviewer per file”; a script might implement the split as a loop; a trained model might select that split without being given the playbook. These are different [ways of encoding a policy](./definitions/representational-form.md). How the policy was acquired is a separate question: instructions written by an operator and instructions distilled from unsuccessful runs can both be consumed as text. For an example of a change in encoding, [Multi-Agent Self-Supervision](../sources/sakana-mass-multi-agent-self-supervision.ingest.md) trains searched workflows into the orchestrator and evaluates it without supplying the workflow text.

## Coordination form

**What does one worker receive from another?** To revise a failed check, a caller can continue the original conversation, including its false starts, or start a fresh call with the failing case and a revised prompt. Both routes convey feedback. They spend context differently, as the [comparison of conversation and prompt refinement](./conversation-vs-prompt-refinement-in-agent-to-agent-coordination.md) explains. Other forms include forking a context or writing to a shared store.

## Coordination guarantee

**What may a worker safely conclude from a signal?** In [Tracecraft's step protocol](../agentic-system-analyses/retained/arrmlet--tracecraft/runtime.md#rt-rte-step-control), completion status and handoff are separate writes. A waiter can see “complete” before it can read the handoff. The store provides a communication channel; it does not guarantee that the two records become visible together. [Coordination guarantees](./agent-orchestration-needs-coordination-guarantees-not-just.md) distinguish this visibility problem from others, such as keeping one worker's context out of another's or adjudicating conflicting answers.

## Boundary-return artifact

**What can the caller do with the result?** A reviewer might return a transcript, a list of failing files, or a runnable check. A caller deciding which files to reopen can use the list directly. A caller investigating *why* the reviewer dismissed a finding may need the transcript. A caller testing tomorrow's revision needs the check or enough information to reconstruct it. All three workers could have used the same scheduler and communication channel.

## Scope

These questions distinguish choices that a single label such as “code-driven” leaves unresolved. They do not imply that every combination is feasible or equally useful. For example, a fresh prompt can omit earlier attempts only if someone selects the information the next worker still needs.
