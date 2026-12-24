---
description: "Commonplace’s research question, system boundary and practical objective. How to distinguish progress by the whole system from the contributions of retained knowledge, model upgrades and human experience."
type: types/note.md
tags: [self-improving-systems, learning-theory]
---

# The declared Commonplace frame

This note states [which people and components count as Commonplace](#the-boundary) when we assess self-improvement, reflectivity or autonomy. A claim about the [whole system](../theory/definitions/self-improving-system.md) need not hold for its agents alone. Cite this frame when using it. If an analysis draws a different boundary, state what changes.

## Research focus

How can a community of bounded agents sustain open-ended intellectual progress? In particular, how can each generation build on earlier achievements once the accumulated work exceeds what any one agent can reconstruct?

What each agent needs to understand to contribute must fit within that agent’s capacity. A larger team can divide the prerequisites among more agents. Our conjecture is that a community can also turn earlier achievements into starting points that [reduce what its members need to understand](../theory/abstraction-can-remove-prerequisites-for-the-next-advance.md) to make the next advance, often enough to keep the frontier within reach.

Whether progress can also continue on a fixed total budget is a harder, separate question. The cost of using and maintaining earlier work must then leave room for new work.

Our essay [*The forgetful scientists*](../articles/can-fixed-weight-ai-agents-sustain-open-ended-progress.md) explores the first of four untested hypotheses:

- Agents can repeatedly [reduce what their successors need to understand](../theory/abstraction-can-remove-prerequisites-for-the-next-advance.md) to make the next advance.
- For recurring decisions, organizing and maintaining knowledge can cost less than [reinterpreting searchable history](../theory/raw-accumulation-does-not-create-usable-memory.md) each time.
- When an assumption changes but the underlying relationship holds, agents that retain an explanation need [fewer new observations on average](../theory/revising-retained-theory-should-take-fewer-samples-than-reconstruction.md) to recover their earlier performance.
- An investigation can improve the methods agents use, making [later investigations more productive](../theory/compounding-is-tested-in-later-improvement-not-by-the-accepting-metric.md).

Holding model weights fixed lets us study what changes to shared knowledge, tools and procedures can accomplish without a model upgrade. Today the operator helps decide which changes to propose, which to reject and how to retain the results. Whether agents can take over those decisions and sustain improvement on other work remains open.

### Why this scope?

Commonplace investigates open-ended learning in [localized forms](../theory/definitions/representational-form.md#applying-the-labels): natural-language claims and instructions that people or agents interpret, and formal-symbolic rules that software applies. A retained change counts as [learning](./vocabulary-collisions/learning.md) when it changes later behavior. Whether it improves the work depends on [the practical objective](#what-commonplace-chooses-to-count). An installation can serve as a knowledge base without doing its own learning.

We study how agents learn about their subject and how they organize knowledge for [uses they cannot anticipate](../theory/rules-can-support-questions-we-have-not-yet-thought-to-ask.md). We can identify the form of a rule before we know which questions someone will ask about it. [Decomposition-based answerability](../theory/definitions/decomposition-based-answerability.md) assesses whether someone can answer a *stated* question from the parts and their interactions within a budget. It cannot define the scope of an inquiry whose future questions we cannot list.

Our [agent memory research](../agentic-systems/topics/memory.md) examines what it costs to find, use, check and revise retained knowledge. A stated rule can be easy to find even when tracing its interactions with other rules exceeds [what a model can reliably handle in one call](../theory/soft-degradation-often-binds-before-the-hard-cap-when-evidence-fits.md).

## The boundary

**Inside:** the repository and its operative artifacts; the software and agents that consume them — commands, validators, the review store, harness-loaded agents; and designated maintainers acting in their established improvement roles.

**Outside:** arbitrary contributors, readers, and advisers; the model provider and its weights; inference infrastructure; hosting.

If an outside adviser supplies the diagnosis a repair depends on, the adviser remains outside this frame. Credit the diagnosis to the adviser; the repair is not evidence that Commonplace diagnosed the problem unaided. An assessment of the [whole software house](../theory/definitions/software-house.md) counts that same person inside while they fill the required production role.

## The partition

Within the frame, the repository, commands, validators, review store, and agents are the computational components; designated maintainers are the human components. The partition reports actor allocation and nothing else — it changes neither membership nor reflectivity.

## What Commonplace chooses to count

**Commonplace's objective is more useful and better-warranted knowledge work for the human judgment spent.** This is a practical commitment about the work we value, not a claim that every project should adopt it. Automating a task is not, by itself, a gain.

Its terms can pull apart: stricter checks can raise warrant while consuming more human judgment. The objective therefore bounds which measures are compatible rather than collapsing them into one score. A validator that finds a note the old search missed shows a gain. Whether that gain is worth its upkeep is a weighing for the people who rely on the index and those who maintain it. The objective tells us what to weigh; it does not calculate the answer.

## Interpreting evidence of progress

A change can serve our practical objective while requiring more computation. That result does not establish that progress can continue on a fixed budget. To assess cumulative progress, identify the earlier work each advance depended on and what the agents making it had to understand. Report which resources stayed fixed and which grew. Count preparation, failed attempts and upkeep as well as the final step.

The operator retains experience across sessions. **Holding the time spent on human assistance constant does not hold its contribution constant.** In the same ten minutes, an experienced operator might recognize a recurring failure and suggest the decisive test where a newcomer would only report a symptom.

Credit that diagnosis to the operator inside the system boundary. To attribute the gain to the shared record, ask what the agents could recover from it without the operator’s hint. If the operator also noticed the problem, [testing the agents on a problem already pointed out to them](../theory/removing-the-operator-can-hide-missed-problems.md) leaves that contribution untested.

## Using the frame

- Any membership, reflectivity, closure, or allocation claim about Commonplace is read against this frame unless the claim declares a different one. The frame fixes who and what. Each assessment names its horizon and the objective relevant to that claim; a local acceptance criterion need not be [the program objective](#what-commonplace-chooses-to-count).
- Provider models and weights sit outside, so Commonplace has no reflective coverage of their distributed-parametric form under this frame. Requested model bindings are localized configuration inside the boundary: the repository makes the request explicit and revisable, providing a possible selection-control surface over an external dependency when the harness honors it. The [six-path audit](../reports/retained/six-commonplace-paths-establish-broad-addressability-not-completeness.md#requested-model-bindings-are-not-realized-bindings) shows that requested-to-realized binding is not currently trustworthy.
- Computational-closure readings under this frame count human dependencies only. How a hosted model's dependence on outside inference infrastructure should read is addressed separately in [the closure note](../theory/methodological-and-computational-closure-track-different-changes.md).

---

Relevant Notes:

- [Self-improving system](../theory/definitions/self-improving-system.md) — defined-in: the frame-indexed predicate whose ellipsis this declaration discharges for Commonplace
- [Reflective system](../theory/definitions/reflective-system.md) — defined-in: the boundary-parametric criterion assessed against this frame
- [Commonplace as a reflective self-improving system](../theory/evidence/commonplace-as-a-reflective-system.md) — see-also: the classification and worked trace assessed under this frame
- [Methodological and computational closure track different changes](../theory/methodological-and-computational-closure-track-different-changes.md) — rests-on: the allocation and closure readings that require a declared frame to be well-formed
