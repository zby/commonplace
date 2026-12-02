---
description: "Behavior-changing memory must activate before relevant actions rather than waiting for explicit retrospective search"
type: types/note.md
brief: activate-behavior-changing-memory.brief.md
traits: [has-external-sources]
tags: [agent-memory, context-engineering, learning-theory, evaluation]
---

# Activate Behavior-Changing Memory Before The Mistake

The system must not merely answer "what do we know?" It must sometimes answer an unasked question: "what past lesson applies to the action I am about to take?"

[Storing past incidents does not ensure their lessons guide later reviews](../fixed-review-rules-must-identify-when-incident-lessons-apply.md). A stored correction only matters operationally if it fires before the agent repeats the corrected behavior.

## Methods

- Always-loaded instructions for stable, high-frequency, low-cost constraints.
- On-reference loading when a document, source, issue, or artifact is explicitly mentioned.
- On-invoke loading through skills, tools, or workflows that carry their own instructions.
- On-situation loading through typed cues that match proposed actions, task domains, risk markers, or decision spaces.
- Checklists, tests, scripts, lint rules, approval gates, or runtime guardrails when the lesson can be moved from natural-language toward symbolic enforcement.

Typed cue indexes provide the on-situation loading form of this family. A cue can carry a trigger condition, lesson, source pointer, behavioral authority, consequence weight, and placement target. Matching can use rules, embeddings, action classifiers, or LLM relevance judgments. The choice depends on consequence, false-positive tolerance, and cost.

## Behavioral Faithfulness

A cue that fires and enters context has not succeeded unless it changes downstream action in the intended direction. High-authority behavior-shaping material needs evidence that it earns its context budget: WITH/WITHOUT comparisons, perturbation tests, post-action trace audits, or other checks against behavior. [Large Language Model Agents are not Always Faithful Self-Evolvers](../../sources/llm-agents-are-not-always-faithful-self-evolvers.ingest.md) is the cautionary example: under causal perturbation, agents "consistently depend on raw experience" but "often disregard or misinterpret condensed experience, even when it is the only experience provided." Written or compressed memory can therefore be present in context without driving behavior.

Synapptic, a system that builds a user profile with guard instructions for an assistant, illustrates two gaps in such testing. It [tests responses with and without profile instructions](../../agentic-system-analyses/retained/appcuarium--synapptic/epistemic.md#epi-rte-benchmark-judgment) and records model-specific verdicts. Its default batch comparison tests a whole profile, not the contribution of each guard. Nor does an exclusion verdict by itself remove a guard from the text integration publishes: the module documentation claims that excluded guards are left out, but the inspected code [sends the combined saved narratives to the assistant's writers unchanged](../../agentic-system-analyses/retained/appcuarium--synapptic/runtime.md#rt-clm-target-filtering). In general terms: test individual behavior-shaping items, not only the bundle that contains them, and test the context the agent actually receives, not the intended configuration.

## Documentation-specific candidates remain hypotheses

Under this KB's [memory boundary](../knowledge-storage-does-not-imply-contextual-activation.md), system documentation is not read-back: it arrives with the system rather than accumulating from its use. Documentation intended to change agent behavior still faces the same delivery and uptake gates as behavior-changing memory. Gao and Chen's [coding-agent trace study](../../sources/from-agent-behaviour-to-agent-friendly-documentation.ingest.md) motivates two candidates. Self-contained documents with locally retrievable structure may reduce dependence on cross-document navigation. Runnable examples, doctests, and schema contracts may turn a prose expectation into an executable specification or check.

Neither candidate is a demonstrated activation technique. The first targets delivery: the study observed repeated reading but no `Follow-reference` event under its trace definition. The second targets verification and measurement: after observing no explicit documentation-based validation sequence, the authors explicitly present executable documentation as a hypothesis for intervention studies. Both still require a comparison showing that the implemented documentation-and-delivery package changes behavior in the intended direction.

## Evaluation Questions

- Does relevant behavior-changing memory activate before the risky action?
- Is activation scoped enough to avoid wasting context?
- Does the system test whether fired memory actually changes behavior?
- Are high-priority cues demoted when they are redundant, harmful, stale, or too noisy?

---

Relevant Notes:

- [Knowledge storage does not imply contextual activation](../knowledge-storage-does-not-imply-contextual-activation.md) - distinguishes storage from effective activation
- [Large Language Model Agents are not Always Faithful Self-Evolvers](../../sources/llm-agents-are-not-always-faithful-self-evolvers.ingest.md) - evidenced-by: causal-intervention warning that visible memory can fail to drive behavior
