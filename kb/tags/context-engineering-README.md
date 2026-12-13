---
description: "Context engineering: what to load into a model call, why usable context can shrink even when everything fits, and how to divide work across calls."
type: types/tag-readme.md
---

# Context engineering

[Context engineering](../theory/definitions/context-engineering.md) asks how the right knowledge reaches the right model call under limits on what that call can use. Assign this tag when the artifact examines how those limits shape retrieval, loading, scoping, scheduling or maintenance. Decisions about what to store qualify when they address what a later call needs to load. Storing records or mentioning a prompt is not enough.

## Everything fits. Why did performance drop?

- [Soft degradation before the hard cap](../theory/soft-degradation-often-binds-before-the-hard-cap-when-evidence-fits.md) — distinguish volume, interference and complexity. Material can fit in the window yet be hard to use together.
- [Context efficiency](../theory/context-efficiency-is-the-central-design-concern-in-agent-systems.md) — separate what one call can handle from the total cost of all calls.
- [Instructions without local scope](../theory/llm-context-is-composed-without-scoping.md) — why a name or instruction intended for one passage can affect another.

## The knowledge was there. Why didn't the agent use it?

- [Storage, retrieval and activation](../theory/knowledge-storage-does-not-imply-contextual-activation.md) — check whether the information existed, reached the call and changed the decision.
- [Following a link versus searching](../theory/link-following-and-search-impose-different-metadata-requirements.md) — what a search result needs to say when the reader lacks the surrounding text that explains a link.
- [Choosing a method](../theory/capable-agents-need-methodology-selection.md) — when several relevant approaches conflict, decide which one governs the task.
- [Using a short cue](../theory/a-compact-cue-can-activate-a-methodology-already-in-model-weights.md) — when a model already knows a method, a reminder can save space at the cost of precise control.

## What should each call receive?

- [What belongs in AGENTS.md?](../theory/agents-md-should-be-organized-as-a-control-plane.md) — weigh how often an instruction applies against the cost of missing it.
- [Rule-based selection](../theory/rule-based-context-selection-needs-a-pre-existing-signal.md) — can the system recognize the relevant case before loading the material that would reveal it?
- [Limits of the available operations](../theory/context-operation-interface-bounds-context-policy.md) — distinguish choosing the wrong inputs from lacking a way to load the right combination.
- [Frontloading](../theory/frontloading-spares-execution-context.md) — compute known instruction inputs in advance rather than making each call derive them.
- [Deterministic write-context assembly](../reference/proposals/deterministic-write-context-assembly.md) — a proposal for code to supply an author's fixed inputs. [ADR 092](../reference/adr/092-write-briefs-are-optional-sidecars-named-by-a-validated-pointer.md) specifies how to keep a document's particular commission in a companion brief.

## Would a shorter version save work?

- [Access costs for humans and agents](../theory/design-for-the-first-time-human-except-on-access-cost.md) — why a page that people skim cheaply can be costly for an agent that must load it all.
- [Smallest readable unit](../theory/addressability-grain-sets-a-matched-selective-read-floor.md) — for a question answered by one passage, compare what each route must load, not whole documents.
- [When a summary adds a step](../theory/an-insufficient-summary-precedes-the-source-rather-than-replacing.md) — if the reader must still check the source, count only the work the summary removes.
- [Splitting documentation by audience](../theory/opposed-recompute-factors-do-not-decide-documentation-segmentation.md) — when one audience reads more often and another saves more per read, assess both savings and the cost of maintaining separate versions.
- [Rechecking retained results](../theory/checking-retained-results-trades-cost-against-reliance-risk.md) — balance the cost of checking against the risk of acting on stale or wrong information.

## How should work cross calls?

- [Work too large for one window](../theory/semantic-sub-goals-that-exceed-one-context-window-become-scheduling.md) — divide a judgment into smaller ones and schedule how their results will be combined.
- [The busiest worker](../theory/feasibility-is-the-heaviest-forks-net-load.md) — check whether the largest remaining load actually fell after splitting the task.
- [Focus versus prioritization](../theory/context-isolation-for-focus-conflicts-with-global-prioritization.md) — isolated workers can lose sight of competing tasks when setting priorities.
- [Session history](../theory/session-history-should-not-be-the-default-next-context.md) — keeping a record does not mean replaying it. [Active work state](../theory/active-work-state-is-not-retrospective-memory-or-chat-history.md) identifies what a successor needs to resume unfinished work and recognize completion.

## Related Tags

- [Agent memory](./agent-memory-README.md) — what persists across sessions and under whose authority. Both tags can apply when retention affects what reaches a later call.
- [Computational model](./computational-model-README.md) — how the system interprets instructions, maintains state and schedules calls.
- [Continual learning](./continual-learning-README.md) — how experience changes later behavior, including through updates to the material agents load.
