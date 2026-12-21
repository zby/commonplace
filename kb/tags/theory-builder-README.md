---
description: "How systems act on stated theories, criticize their assumptions and revise them. How to tell whether a theory guided a decision or helped the system learn."
type: types/tag-readme.md
---

# Theory builder

After a failure, did the agent reconsider an assumption or just try another option? The [four-condition framework](../theory/definitions/theory-builder.md) tests whether a system acts on theories it states in natural or formal language, locates those statements, criticizes what they say and lets the result shape the next round. Whether it improves is a separate question.

Use this tag for substantive work on these systems, their theories, how they criticize them and what it means to understand a program. This is a child of [self-improving systems](./self-improving-systems-README.md). Keep both tags.

Whether criticism of stated theories always operates through a [proposal-selection loop](../theory/a-proposal-selection-loop-requires-search-evaluation-and-retention.md) remains open. For the research program on how systems search for proposals, evaluate them and retain changes, start with [improvement loop](./improvement-loop-README.md).

## What can a critic point to?

- [Tentative theory](../theory/definitions/tentative-theory.md) — even a theory that has survived every test remains open to criticism. [Addressable theory](../theory/definitions/addressable-theory.md) asks a different question: can you revise one assumption without rewriting the rest?
- [How expensive is revision?](../theory/prototype-standing-is-revision-cost-binding-plus-lost-investment.md) — count what depends on the current theory and what investment a change would discard, regardless of how the theory is written.
- [Missing rationale or retention in weights alone?](../theory/evidence/missing-rationale-does-not-exclude-a-builder-weights-do-across-runs.md) — compare three external reports. When an agent keeps reasons, [misleading reasons](../theory/revision-guided-by-rationale-needs-faithfulness-not-just-legibility.md) can send the next repair to the wrong premise.
- [Popperian KB practices](../theory/mechanistic-constraints-make-popperian-kb-recommendations-actionable.md) — record what would refute a claim, check contradictions and preserve rejected interpretations. For precedents, distinguish [criticism, self-representation and persistent editing](../theory/theory-building-has-distinct-precedents.md).

## Two explanations fit. What would distinguish them?

- [Competing causal theories](../theory/competing-causal-theories-can-guide-distinguishing-experiments.md) — choose an experiment where accounts of the same observations predict different outcomes. For limits on how much search you can afford, see [models of search cost](../theory/cost-sensitive-formalisms-for-tentative-theory-search.md).
- [Assess explanatory-reach](../theory/assessing-explanatory-reach-requires-form-matched-tests-of-mechanism.md) — does the mechanism answer questions beyond the original case? Compare [formal proofs and causal tests](../theory/formal-systems-assess-explanatory-reach-through-causal-and-proof.md) with [testing a learned world model's predictions under different actions](../theory/world-models-assess-explanatory-reach-through-action-conditioned.md).
- [Which theory will transfer?](../theory/selecting-theories-by-explanatory-reach-should-beat-source-fit.md) — a conjecture that choosing by explanatory-reach can beat choosing by fit to the original evidence or by coding cost.

## The agent cited the theory. Did it matter?

- [A citation at the decision point](../theory/citing-retained-theory-at-the-decision-point-is-a-mediation-trace.md) is evidence the agent consulted the theory, not that it used it well. [Withhold or replace the text](../theory/retained-theory-intervention-isolates-one-explicit-surface.md) to test its contribution without assuming it was the only place the idea survived.
- [Truth, test record and fit](../theory/a-claims-test-record-does-not-determine-its-fit-in-a-working-theory.md) — a claim can [help a system choose what to try](../theory/system-use-selects-theory-fit-without-a-fixed-oracle.md) when no fixed check settles the issue. [Usefulness is not an independent test](../theory/system-use-provides-evidence-of-theory-fit-not-an-independent-test.md) of the claim.
- [Disconnected evidence](../theory/disconnected-witnesses-do-not-establish-a-causal-path-through-theory.md) — do the examples of use, criticism and later revision belong to the same sequence of decisions? [Even a connected sequence](../theory/a-complete-theory-path-does-not-establish-improved-capacity.md) need not show improved capacity.
- [Commonplace's research program](../articles/what-should-one-generation-of-ai-agents-leave-for-the-next.md) asks what later work gains from inherited knowledge. One proposed payoff: after conditions change, [revising a theory may take fewer observations than starting over](../theory/revising-retained-theory-should-take-fewer-samples-than-reconstruction.md).

## Does the coding agent understand the project?

- [Naur's human-only conclusion](../theory/naur-equates-machine-execution-with-formulated-criteria.md) — what would rule out computational understanding? When feedback is delayed, look for [coherent search across retries](../theory/program-theory-sustains-search-under-delayed-feedback.md), not just a correct first patch.
- [A new request or an existing responsibility?](../theory/project-theory-relates-new-demands-to-existing-organization.md) — check how the agent relates the demand to the current design before it builds a parallel implementation.
- [How project history could steer search](../theory/natural-language-project-state-specializes-search-heuristics.md) — the model may already know how to search but lack the project's assumptions and failed attempts. In [one Commonplace revision](../theory/evidence/commonplace-revision-used-theory-guided-computational-search.md), theory guided the agent's search while a human judged overall fit.
- [Building an object and a theory of it](../theory/open-ended-construction-builds-an-object-and-a-theory-of-it.md) — what must a builder discover about the object's organization? Compare [retracting an explanation with undoing a design commitment](../theory/theory-and-capacity-building-make-the-same-kind-of-commitment.md).
- [When the procedure runs out](../theory/theory-and-methodology-form-a-two-layer-execution-system.md) — why the underlying theory may still be needed during execution. Compare [coordinating factory development](../theory/addressable-theory-can-coordinate-heterogeneous-factory-development.md) with [learning from production by revising the theory](../theory/open-ended-theory-learning-and-factory-learning-close-the-same.md).

## Related Tags

- [Software factory](./software-factory-README.md) — how a team builds and changes production machinery for a family of products.
- [Reflection](./reflection-README.md) — when the system can inspect and revise its own methods.
- [Warranted autonomy](./warranted-autonomy-README.md) — which of the builder's decisions a program can take over from a person.
- [Continual learning](./continual-learning-README.md) — learning across experiences without necessarily criticizing stated theories.
