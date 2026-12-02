---
description: "Why validity is not enough for promotion: route candidate memory across discard, inbox, notes, procedures, codified checks, or always-loaded policy by marginal retrieval/activation value against maintenance, consultation, and behavioral-risk cost"
type: types/note.md
brief: promote-only-when-value-exceeds-cost.brief.md
tags: [agent-memory, context-engineering, continual-learning, improvement-loop, self-improving-systems, learning-theory]
---

# Promote Only When Future Value Exceeds Maintenance Cost

Being true or useful once does not earn an observation a durable place in memory. Promotion creates ongoing obligations—review, update, invalidation, connection, retirement, and consistency with sources—plus recurring consultation and context cost. Promoting into a [system-definition artifact](../definitions/system-definition-artifact.md) (any retained artifact read with instruction, configuration, routing, validation, evaluation, or learning force) also adds behavioral risk because a wrong rule changes future actions. A promotion loop therefore needs a value gate separate from [validity](../choosing-what-to-learn-requires-both-validity-and-learning-value-gates.md).

A candidate memory should stay cheaper and less authoritative than durable artifacts until the **marginal future retrieval or activation value** promotion adds exceeds its net maintenance, consultation, and behavioral-risk cost—compared against keeping it as a candidate or discarding it. Leaving a candidate unpromoted is not free: triage backlogs grow, surrounding context decays, and unaddressed failures repeat. An observation inbox is the lightest candidate stage for capturing patterns, bugs, or ideas before the mechanism is understood, provided it is triaged so it does not become a second untrusted library.

Both value sources have failure modes that forecasts miss. **Retrieval** value counts only the margin over what a searchable inbox already provides (better framing, findability, and trust). **Activation** value exists only when promotion includes a delivery path that fires on the right occasion ([promotion selects for unreliable activation](../promotion-selects-for-unreliable-activation-and-the-regress-ends-only.md)). Expected value is also bounded by lifetime: workarounds for [measurable, widespread model failures](../measurable-widespread-model-failures-and-upstream-fixes.md) face a shorter useful horizon than local project conventions.

## Routing by Signal Profile

Higher authority, stricter conformance, source volatility, dependent count, and every-session context cost raise the value promotion requires. Use observable signals—recurrence, consequence of a miss, breadth, volatility, and determinism—to choose both fate and destination:

| Signal profile | Fate or destination | Why this bar applies |
|---|---|---|
| Low recurrence, low consequence, or value below holding cost | **Discard** | Prevents clutter and review drag when omission cost is small. |
| High volatility or mechanism still unclear | **Keep in candidate inbox**, or link to **existing domain work surfaces** (issues, tests, design docs) | Freezing fast-changing facts creates drift; existing project artifacts remain the true source of authority. |
| Explanatory value, low authority, uncertain future retrieval | **Explanatory note, ADR, source review, index, or negative-result record** (or provisional low-authority tier with a scheduled retirement review) | Low behavioral risk; main cost is keeping links and claims current. Non-use in a review window is evidence against retrieval value, not proof of zero value for rare items. |
| Recurring work pattern requiring judgment and an activation path | **Procedure, skill, runbook, or checklist** | Adds instruction authority and staleness risk; requires review before activation, weighed against the omission risk of leaving a known failure unaddressed. |
| Recurring, stable rule with a deterministic predicate | **[Codified](../definitions/codification.md) symbolic check** (schema, type contract, validator, test, linter, script, guardrail) | Removes reinterpretation and can yield negative net maintenance cost by replacing manual review, but wrong rules reject valid alternatives reliably. [Spec mining](../spec-mining-as-codification.md) uses recurrence (value) and stability (low churn and proxy-lock-in risk) as this gate. |
| Stable, compact rule with either high frequency *or* high consequence of a miss | **Always-loaded policy** | Spends context every session; rare safety rules qualify by consequence, not frequency. |

These destinations do not lie on one linear progression. [Constraining](../definitions/constraining.md)—committing choices that narrow or rank what a consumer treats as valid—has two regions, natural-language and codified, and retrieval aids such as indexes are not constraining unless they also narrow what a consumer treats as valid. A note can be the right permanent home; it need not be a waypoint toward a script.

For behavior-changing material, promote by updating the authoritative source artifact and render cues, prompt excerpts, checklists, or generated indexes from it (unless a surface is explicitly governed as the source itself). Writing directly into compiled views duplicates maintenance and lets copies drift ([Keep Lineage And Compiled Views From Drifting](./keep-compiled-views-aligned.md)).

## Scope

- Low-cost factual or preference memory (such as a user's preferred name or a local path) creates negligible obligations and passes this gate trivially.
- The gate fixes what to compare and which observable proxies govern the call, not a universal formula; the exact threshold for promoting or codifying a pattern remains domain-dependent.
- The rule governs memory-system artifacts; ordinary engineering tests and project records belong under [the substrate boundary](../designing-agent-memory-systems.md).

## Evaluation Questions

- Does triage choose among promote, keep as candidate, and discard—counting holding costs and triaging the inbox—rather than promoting every valid observation?
- Does the bar scale with destination authority, consultation/context cost, and behavioral risk (admitting rare, high-consequence rules to always-loaded policy while keeping volatile or unverified material out)?
- When activation value is claimed, does promotion pair the artifact with a delivery path and a retirement or review condition for unused or obsoleted items?
- Is behavior-changing material promoted into an authoritative source, with compiled views rendered from it rather than maintained as parallel copies?

---

Relevant Notes:

- [Choosing what to learn requires both validity and learning-value gates](../choosing-what-to-learn-requires-both-validity-and-learning-value-gates.md) — grounds: separates trustworthiness checks from system-relative learning value
- [Promotion selects for unreliable activation, and the regress ends only at an external trigger](../promotion-selects-for-unreliable-activation-and-the-regress-ends-only.md) — extends: specifies when activation value exists and why a delivery path needs a root trigger
- [Measurable, widespread model failures are candidates for upstream fixes](../measurable-widespread-model-failures-and-upstream-fixes.md) — extends: shortens the expected benefit horizon of workarounds for general model weaknesses
- [System-definition artifact](../definitions/system-definition-artifact.md) — defined-in: the high-authority artifact family whose promotion adds behavioral risk
- [Codification](../definitions/codification.md) — defined-in: the symbolic region of constraining behind deterministic check destinations
- [Constraining](../definitions/constraining.md) — defined-in: the two regions of constraining and the conditional exclusion of retrieval aids
- [Spec mining is codification's operational mechanism](../spec-mining-as-codification.md) — mechanism: moves recurring, stable patterns into codified checks
- [Keep Lineage And Compiled Views From Drifting](./keep-compiled-views-aligned.md) — extends: lineage and staleness rules for views rendered from a promoted source
- [Designing a Memory System for LLM-Based Agents](../designing-agent-memory-systems.md) — grounds: form and authority separation and the substrate-versus-memory boundary
