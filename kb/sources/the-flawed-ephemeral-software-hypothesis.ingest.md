---
description: Essay distinguishing vibe coding from true software ephemerality, arguing that state, integration, interface stability, and auditability keep important systems anchored to durable artifact stacks.
source: https://www.blackhc.net/essays/future_of_software/
captured: "2026-03-19"
capture: web-fetch
genre: conceptual-essay
snapshot_sha256: 569727d9440d06e70abc00f016bec7c1c628b2c10148bf129172372d09fabaca
ingested: "2026-03-19"
type: types/ingest-report.md
tags: [learning-theory, artifact-analysis]
domains: [software-engineering, agent-systems, verification, artifact-durability]
---

# Ingest: The Flawed Ephemeral Software Hypothesis

## Classification
Kirsch is arguing for a framing, not reporting a built system or presenting original empirical results. The essay's contribution is conceptual decomposition: vibe coding vs ephemeral software, ambiguity vs formal semantics, and malleability vs disposability.
Author: Andreas Kirsch is an ML researcher/practitioner writing from inside the current agentic-coding discourse. The signal here is not privileged data so much as a technically literate attempt to cash out hype claims in software-engineering mechanisms.

## Summary

Kirsch argues that AI coding tools make software easier to generate and modify, but do not make important software disposable. His core thesis is that code generation has never been the dominant bottleneck in mature systems; the hard part is discovering correct behavior under real-world ambiguity, edge cases, state migrations, integration quirks, interface expectations, and audit requirements. On this view, the future is not "ephemeral software" regenerated from prompts with high trust, but "malleable software": code and surrounding artifacts become cheaper to update together, while durable stacks of code, tests, specs, logs, schemas, and operational memory grow rather than disappear.

## Quotes

> Durable artifacts proliferate rather than disappear: code, version history, tests, schemas, specs, audit trails, logs, and postmortems all become more important.
> --- `kb/sources/.snapshots/the-flawed-ephemeral-software-hypothesis.md` @ `sha256:569727d9440d06e70abc00f016bec7c1c628b2c10148bf129172372d09fabaca` — Section "Core Thesis"

> Edge cases emerge from real usage, bad data, and strange environmental interactions. This knowledge accumulates only after deployment. Regeneration reintroduces novelty, so teams must rediscover or preserve those lessons somehow. If robust regeneration uses logs, incident histories, tests, canaries, and production memory, the system has already become more durable than "ephemeral."
> --- `kb/sources/.snapshots/the-flawed-ephemeral-software-hypothesis.md` @ `sha256:569727d9440d06e70abc00f016bec7c1c628b2c10148bf129172372d09fabaca` — Section "Structural Barriers", "1. Edge Cases"

> Real systems carry backward-compatibility constraints, migrations, hidden API quirks, and implicit module dependencies. Regenerated code must still work against old state and external systems.
> --- `kb/sources/.snapshots/the-flawed-ephemeral-software-hypothesis.md` @ `sha256:569727d9440d06e70abc00f016bec7c1c628b2c10148bf129172372d09fabaca` — Section "Structural Barriers", "2. State, Data, and Integration Surfaces"

> Systems with serious stakes also require traceable artifacts for compliance, incident response, and liability. As requirements become more critical, the specification layer must become more formal, pushing it back toward code-like artifacts.
> --- `kb/sources/.snapshots/the-flawed-ephemeral-software-hypothesis.md` @ `sha256:569727d9440d06e70abc00f016bec7c1c628b2c10148bf129172372d09fabaca` — Section "Structural Barriers", "4. Ambiguity, Determinism, and Auditability"

## Connections Found

`/connect` found a tight learning-theory cluster rather than a broad "AI coding" cluster. The strongest connection is to [prompting-changes-failure-diagnosis-with-the-semantic-reference](../theory/prompting-changes-failure-diagnosis-with-the-semantic-reference.md), because Kirsch's decisive objection to ephemerality is exactly that natural-language specifications remain underspecified and each regeneration is a fresh interpretation, not a deterministic rebuild. It also extends [learning from feedback with fixed model weights](../theory/deployed-systems-can-learn-from-feedback-with-fixed-model-weights.md): Kirsch's "malleable software" describes changes to a working system, with durable artifact stacks rather than prompt tweaks as the adaptation substrate.

The essay also sharpens [ephemeral-computation-prevents-accumulation](../theory/rediscovery-costs-on-recurring-tasks-can-justify-gated-code-reuse.md) by naming where ephemerality stops working in practice: state, integration surfaces, interface stability, and auditability. It grounds [codification](../theory/definitions/codification.md) in practitioner language by arguing that code remains the source of truth because formal executable semantics are where ambiguity finally gets resolved. Finally, it supports the seedling note [the-boundary-of-automation-is-the-boundary-of-verification](../theory/the-boundary-of-automation-is-the-boundary-of-verification.md): Kirsch's economic argument is that cheap generation just moves cost into validation, integration testing, incident response, and trust maintenance.

## Extractable Value

1. **Concrete threshold variables for when ephemerality breaks**: state, integration surfaces, interface stability, and auditability are a better boundary test than vague "important software" language. This is high-reach because it explains *why* disposability fails across domains, not just *where* Kirsch thinks it fails. [quick-win]
2. **A two-axis decomposition of "ephemerality"**: regeneration frequency and artifact durability separate "we rewrite code more often" from "the codebase stops mattering." This is a cleaner analytical frame than treating all AI-assisted generation as evidence for disposability. [quick-win]
3. **"Malleable software" as a name for a system that remains cheap to change**: the KB already has the mechanism, but Kirsch supplies a more legible phrase for the system-level outcome: persistent artifact stacks with radically cheaper modification. [quick-win]
4. **Falsifiable indicators for the ephemerality hypothesis**: accepted prompt/spec-only audit regimes in regulated domains, median deployed code age collapsing to hours/days, and falling persisted-artifact volume per service are concrete measurements we could actually watch. This is better than arguing from vibes or startup rhetoric. [experiment]
5. **A stakeholder-friendly compiler/rewrite rebuttal**: Kirsch packages the formal-semantics argument and the historical rewrite argument in a way that transfers beyond LLM discourse. Useful when explaining why "just regenerate it" fails even if model capability improves. [just-a-reference]
6. **A useful separation between cheap generation and cheap trust**: the essay makes explicit that AI can commoditize code production while leaving trust-maintenance workflows expensive. That distinction transfers beyond software to any artifact domain with verification costs. [deep-dive]

## Limitations (our opinion)

This is a strong conceptual essay, but it is still mostly an argument by mechanism and analogy rather than by hard evidence. The essay cites market signals, rewrite history, and a few quality studies, but it does not present direct evidence on the thing it is really predicting: whether persisted engineering artifact stacks actually grow or shrink under heavy AI use. Its falsification section is good because it names the missing measurements; the current essay does not supply them.

The essay is also somewhat too code-centric for our framework. Kirsch says "code remains the source of truth," but our stronger version is closer to [learning from feedback with fixed model weights](../theory/deployed-systems-can-learn-from-feedback-with-fixed-model-weights.md): important systems stabilize through *artifact stacks*, not code alone. Tests, schemas, rollout policies, runbooks, audit logs, and operational traces are part of the durable layer too. This matters because his conclusion is directionally right, but "code remains central" is weaker than "durable inspectable artifacts remain central."

Finally, the essay may under-model hybrid futures. [Prompting changes failure diagnosis with the semantic reference](../theory/prompting-changes-failure-diagnosis-with-the-semantic-reference.md) and [ephemeral-computation-prevents-accumulation](../theory/rediscovery-costs-on-recurring-tasks-can-justify-gated-code-reuse.md) together suggest a more varied picture than "ephemeral" versus "not ephemeral": many systems will likely combine ephemeral local regeneration with durable surrounding artifacts. Kirsch acknowledges this, but the polemical frame pushes him toward a binary rejection of ephemerality where the more accurate conclusion is probably substrate-splitting: ephemeral where verification is cheap and stakes are low, durable where ambiguity and consequence accumulate.

## Recommended Next Action

Done — Kirsch's malleable software thesis is covered in the Related Work section of [learning from feedback with fixed model weights](../theory/deployed-systems-can-learn-from-feedback-with-fixed-model-weights.md).
