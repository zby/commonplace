---
description: "Self-improving systems: what changes besides the product, how feedback shapes later behavior, who judges a change and whether one improvement makes the next easier."
type: types/tag-readme.md
---

# Self-improving systems

A compiler that optimizes a program changes its product. A compiler pipeline that uses results to rewrite its own optimizer can change how it works next time. A [self-improving system](../theory/definitions/self-improving-system.md) makes changes to its own [behavior-determining organization](../theory/definitions/behavior-determining-organization.md) in response to evidence about an improvement objective. The changes must affect later operation, but they can turn out badly.

Use this tag for substantive work on whether or how systems make such changes: definitions, mechanisms, limits and evidence of improvement. Ordinary automation alone doesn't qualify. This is a child of [learning theory](./learning-theory-README.md). Members keep both tags. The parent also covers learning when someone else changes the learner.

## Which child area fits?

Work that meets any of these five child areas' inclusion rules also qualifies, including definitions, boundary cases and evaluation questions. No separate claim of self-improvement is needed.

- [Improvement loop](./improvement-loop-README.md) — who proposes alternatives, who can say no and what makes an accepted change stick? Compare [a proposal-selection loop](../theory/a-proposal-selection-loop-requires-search-evaluation-and-retention.md) with direct updates that need no separate acceptance decision.
- [Reflection](./reflection-README.md) — how does the system inspect and revise itself through a representation of its own workings? [Locating a specific rule to challenge](../theory/reflection-buys-addressability.md) is different from adjusting behavior indirectly.
- [Warranted autonomy](./warranted-autonomy-README.md) — which human decisions can we justify handing over to a program? [Removing an approval wait](../theory/removing-approval-waits-can-leave-required-human-evaluation-in-place.md) may leave the need for human judgment intact.
- [Software factory](./software-factory-README.md) — what production machinery can a family of products share? [Building a factory](../theory/factory-construction-does-not-establish-knowledge-acquisition.md) doesn't show that the builder learned how to produce that family.
- [Theory builder](./theory-builder-README.md) — how can a system state, criticize and revise the theories it uses? This earlier account is due for revision. For the current account of how changes are selected, start with the improvement loop.

## What changed besides the answer?

- [Ten boundary cases](../theory/the-self-improving-system-definition-classifies-its-boundary-cases.md) — does the answer change if you count the trainer or operator as part of the system? Specify the boundary, time horizon and objective before judging.
- [Operative change](../theory/definitions/operative-change.md) — saving a fix isn't enough. What later decision depends on it? [Feedback with frozen model weights](../theory/deployed-systems-can-learn-from-feedback-with-fixed-model-weights.md) can change a prompt, rule or tool instead.
- [Compound Engineering](../agentic-systems/reviews/compound-engineering-plugin.md) — separate a better product, more project knowledge and changes to the agent's own instructions.
- [Commonplace's declared boundary](../reference/commonplace-declared-frame.md) — which people and tools count? Trace [where proposed changes come from](../reference/case-studies/where-change-candidates-come-from-in-commonplace.md) and [how a tag guide influenced its own revision](../theory/evidence/tag-readme-trace-observed-causal-connection.md).

## What if the score improves but the work gets worse?

- [State the objective](../theory/self-improvement-is-relative-to-a-declared-objective.md) — better at what, and for whom? Ask [what the evidence says about that objective](../theory/definitions/evidence-bearing-on-an-improvement-objective.md), whether it comes from a reward, test, error or judgment.
- [Check the target as well as the result](../theory/a-proximate-target-is-checked-for-achievement-not-for-warrant.md) — a test can accurately measure progress toward the wrong target. What connects that target to the goal?
- [Single-loop and double-loop learning](../theory/definitions/single-loop-and-double-loop-learning.md) — can the system change the criterion it uses to accept proposals? [Changing the goal itself](../theory/revising-an-improvement-objective-is-licensed-from-outside-it.md) requires a standard outside both the old goal and the new one.
- [An accepted edit is not a general rule](../theory/an-accepted-edit-verifies-the-change-not-the-rule.md) — what else would justify turning one user's correction into standing instructions?

## Did the system get better at improving?

- [Accumulation](../theory/accumulation-counts-dependence-through-the-retained-result.md) — does later work rely on the retained result, or only on evidence the earlier work produced?
- [Accumulation versus compounding](../theory/improvements-can-accumulate-without-compounding.md) — keeping earlier gains is one claim. Would the next improvement have cost more or achieved less without them? [Look at later productivity](../theory/compounding-is-tested-in-later-improvement-not-by-the-accepting-metric.md), not just the score that won acceptance.
- [Waiting for Gödel](../sources/waiting-for-godel-self-improving-agents.ingest.md) — an experiment compares agents as editors on the same target. Doing better on a task after self-editing doesn't establish that the agent became a better editor.
- [Investing in the learning machinery](../theory/an-optimal-long-run-learning-strategy-invests-in-its-own-machinery.md) — when can a lasting change repay the effort diverted from learning now? A [gain that closes off further changes](../theory/an-improvement-can-close-the-path-to-further-improvement.md) can cost the system its next opportunity.

## Compare real systems

- [Thirteen contrasting systems](../theory/evidence/real-self-improving-systems-occupy-combinations-no-rung-captures.md) — compare what carries forward, what the system can inspect and who does the work without putting all three on one scale.
- [Six redesign paths](../theory/evidence/six-reported-self-improvement-paths-expose-bounded-redesign-surfaces.md) — separate what the system actually changed from what it could edit. Compare [Exo](../agentic-systems/reviews/exo.md), a rewritable executor over a protected base, with [Autogenesis](../agentic-systems/reviews/autogenesis.md), which versions changes and supports rollback.
- [Agno AgentOS](../agentic-systems/reviews/agno-agentos.md) — coordinating agents doesn't make the coordinator a learner. [AI Agents in Depth](../agentic-systems/reviews/ai-agent-book.md) distinguishes accepting a change from demonstrating that it took effect in production.

## Related Tags

- [Continual learning](./continual-learning-README.md) — how systems adapt across successive experiences, including through human maintenance.
- [Robust comparison](./robust-comparison-README.md) — how to compare two versions when several measures of improvement are defensible.
- [Computational model](./computational-model-README.md) — how instructions, state and control flow shape execution across model calls.
