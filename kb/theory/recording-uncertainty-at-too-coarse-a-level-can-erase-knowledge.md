---
description: "How to preserve local findings when a broader question is unresolved, and when an agent needs searchable findings rather than a link to the inspection report."
type: types/note.md
traits: [title-as-claim]
tags: [claims-and-grounding, kb-maintenance, agent-memory, learning-theory]
---

# Keeping only a correct verdict can erase settled findings

An inspector can be certain about one entrance and correctly report *unknown* for the building. If that verdict replaces the inspection findings, a later agent cannot distinguish an entrance known to have stairs from one known to be step-free. Even a definite verdict can hide the difference: knowing that not every room is accessible doesn’t tell us whether the lobby is.

## Two incomplete inspections

A town wants to list libraries where every public room can be reached from the street without stairs. Each library has two entrances, front and side. An inspector checks the way from the pavement through each front entrance to the lobby. She hasn’t checked the side entrances or the upper floors.

At North Library the front route is step-free. At South Library the only way through the front entrance involves stairs. For both libraries the answer to the town’s question is *unknown*. South’s side entrance might provide a step-free route to every floor.

A wheelchair user asks which library the inspector found to have step-free access to the lobby through the front entrance. The inspector can answer: North does and South doesn’t. An agent with only the town’s list cannot answer for either. Adding *one of two entrances inspected* would still leave the records indistinguishable.

The inspector checked the same fraction of entrances at each library. **Which questions she can answer depends on what she found, not just how much she checked.**

| Question about routes to the lobby | North | South |
|---|---|---|
| Does at least one entrance offer a step-free route? | Yes, the front | Unknown |
| Does every entrance offer a step-free route? | Unknown | No, the front doesn’t |

One example settles *at least one*. One counterexample defeats *every*. For the two remaining answers the inspector needs information about the side entrances. Suppose she finds both entrances at North step-free. Inferring *all* from those two inspections depends on knowing that North has no third entrance.

## What a system-wide label leaves out

In [Commonplace](../reference/README.md), a project on agent-operated knowledge bases, we compared who decides which content enters an agent’s memory. We call that decision *admission*. A system-wide list of labels such as *automatic, manual* can look complete even when some routes into memory remain unexamined. Replacing the list with *unknown* would discard the positive findings. We chose to [record findings, evidence and gaps for each mechanism](../reference/adr/107-classify-memory-by-scoped-findings.md).

For example, the agent memory tool [cass_memory_system](../agentic-systems/comparisons/memory/agent-memory-landscape.md#admission-human-decisions-model-proposals-and-software-gates-differ) can save information automatically. A person decides whether to add a proposed batch to a blocklist. Who controls some other additions remains unresolved. The inspected code thus settles both questions: at least one route is automatic, but not every route is. Even a reliable pair of labels wouldn’t tell a successor where the human decision occurs or which routes still need investigation.

The gap between finding one route and accounting for all of them mattered across the systems we studied. In the [November 2026 comparison](../agentic-systems/comparisons/memory/agent-memory-landscape.md#strong-existence-counts-by-axis), 221 of 225 analyses grounded in source code traced at least one automatic route in the code. Only three reported complete coverage of admission within the scope examined. Counting systems with *only* automatic admission would require both a complete inventory and [strong evidence about each route](../agentic-systems/comparisons/memory/agent-memory-landscape.md#complete-value-distributions-remain-withheld). The comparison therefore withheld that estimate.

## Which distinctions are worth keeping?

When later questions are hard to anticipate and repeating the inspection would be costly, keeping the findings may be cheaper than reconstructing them. Broader verdicts can then be derived where the evidence permits. Keep what was checked, when and on what evidence. A sign promising step-free access is different from a walk through the entrance. Record whether the inventory is complete, how we know and what remains unresolved. *Not visited* calls for an inspection. *Visited, but the door was locked* suggests arranging access first. Neither establishes that there are stairs.

Keeping a finding and making it separately searchable are different decisions. For a visitor asking about one library, *unknown; front entrance inspected, see report* may suffice if the agent can open the report. An agent screening every building for step-free front entrances might have to open hundreds of reports. An index by entrance is worth maintaining when the work and errors it saves justify the cost of keeping it current.

Before discarding the reports in favor of a summary, [compare two investigations that would yield the same summary](./sound-abstractions-withhold-answers-while-idealizations-accept-errors.md). Would their findings lead to different answers on a question a successor is likely to face? A single such question exposes a loss. Failing to think of one doesn’t establish that the summary will suffice for unforeseen uses.

## Scope

If the findings survive in an accessible report, the loss is confined to the summary. If the only use is to publish the town’s list once and no one will revisit the decision, keeping more than the verdict may serve no purpose.

Finer records cannot create [support the evidence does not provide](./theory-warrant-tracked-at-the-finest-granularity-evidence-licenses.md). If a visitor reports reaching the lobby without stairs but cannot remember which entrance they used, the record can establish that a step-free route existed without identifying one. A form that accepts findings only about named entrances would lose knowledge too.
