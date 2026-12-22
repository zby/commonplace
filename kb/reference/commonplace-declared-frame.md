---
description: "The declared boundary and program objective under which Commonplace's self-improvement, reflectivity, and allocation attributions are assessed — what is inside, what is outside, what counts as progress, and how to cite or depart from it"
type: types/note.md
tags: [self-improving-systems, learning-theory]
---

# The declared Commonplace frame

Self-improvement, reflectivity, and autonomy attributions are frame-indexed: the bearer is a bounded system, not a substrate, so an attribution is elliptical until its boundary is named — the semantics is stated in the [self-improving system definition's Provenance](../theory/definitions/self-improving-system.md). This note is the single citable declaration of Commonplace's own frame. Applications cite it instead of re-deriving the boundary; an analysis that needs a different boundary declares its own frame explicitly and names the departure, rather than silently drifting from this one.

## Research focus

Commonplace investigates open-ended learning in [localized forms](../theory/definitions/representational-form.md#applying-the-labels). People, agents or programs use retained natural-language claims and instructions or apply formal-symbolic rules. A retained change counts as [learning](./vocabulary-collisions/learning.md) when it changes later behavior. Whether it improves the work depends on [the objective below](#what-commonplace-chooses-to-count).

We study how agents learn about their subject and how they choose representations for [uses they cannot anticipate](../theory/rules-can-support-questions-we-have-not-yet-thought-to-ask.md). Our [agent memory research](../agentic-systems/topics/memory.md) examines what it costs to find, use, check and revise retained knowledge. Identifying a stated rule can be easy even when establishing its interactions with other rules exceeds the available resources. [How much a model can reliably use in one call](../theory/soft-degradation-often-binds-before-the-hard-cap-when-evidence-fits.md) is one constraint.

We define this focus by form because form is known before the questions are. [Decomposition-based answerability](../theory/definitions/decomposition-based-answerability.md) needs a stated question. It can assess a particular use, but it cannot bound open-ended learning, whose questions cannot be listed in advance.

An installation can serve as a knowledge base without doing its own learning. The research question concerns systems that do learn.

Today the operator helps decide which changes to propose, which to reject and how to retain the results. Those decisions count toward the human contribution inside this frame. Whether agents with fixed model weights can take over those decisions and sustain improvement on other work remains open.

## The boundary

**Inside:** the repository and its operative artifacts; the software and agents that consume them — commands, validators, the review store, harness-loaded agents; and designated maintainers acting in their established improvement roles.

**Outside:** arbitrary contributors, readers, and advisers; the model provider and its weights; inference infrastructure; hosting.

If an outside adviser supplies the diagnosis a repair depends on, the adviser remains outside this frame. Credit the diagnosis to the adviser; the repair is not evidence that Commonplace diagnosed the problem unaided. An assessment of the [whole software house](../theory/definitions/software-house.md) counts that same person inside while they fill the required production role.

## The partition

Within the frame, the repository, commands, validators, review store, and agents are the computational components; designated maintainers are the human components. The partition reports actor allocation and nothing else — it changes neither membership nor reflectivity.

## What Commonplace chooses to count

**Commonplace's objective is more useful and better-warranted knowledge work for the human judgment spent.** This is a practical commitment about the work we value, not a claim that every project should adopt it. Automating a task is not, by itself, a gain.

Its terms can pull apart: stricter checks can raise warrant while consuming more human judgment. The objective therefore bounds which measures are compatible rather than collapsing them into one score. A validator that finds a note the old search missed shows a gain. Whether that gain is worth its upkeep is a weighing for the people who rely on the index and those who maintain it. The objective tells us what to weigh; it does not calculate the answer.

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
