---
description: "Why optimization cannot repair consequential distinctions, responses, or mappings outside the effective update space of a fixed task decomposition"
type: types/note.md
traits: [title-as-claim, has-external-sources]
tags: [learning-theory, self-improving-systems, continual-learning, evaluation]
---

# Learning inside a fixed decomposition inherits its mistakes

A learning system can change only what its effective update space can express. Before learning begins, a fixed decomposition has already divided the domain into learner-accessible signals and histories, memory units, permitted operations, hypothesis classes, subproblems, or feedback categories. The decomposition contains a consequential mistake when the required correction falls outside that space: no accessible signal or history preserves a needed distinction, no composition of permitted actions produces a needed response, or the hypothesis class cannot express a needed mapping. Optimization can fit every available choice and still cannot repair such an omission.

This is a causal limitation, not merely a validation problem. [Evaluation cannot select a candidate that search never reaches](./generate-and-test-learning-requires-search-evaluation-and-retention.md), but a decomposition does more than exclude candidates: it helps determine what can count as a candidate at all. Its effective boundary is therefore broader than its named coordinates. It includes distinctions recoverable from history or learned latent state and responses constructible from the permitted action basis. A stronger learner may enlarge the effective space behind an unchanged interface. The limitation applies only to corrections that remain outside this enlarged space.

## Decomposition errors become unreachable in three ways

An **information omission** collapses cases that require different responses. If every signal and history available to a learner represents two situations identically, even though the objective requires different actions, every policy over that information must treat them alike. More data and a better optimizer can estimate the best compromise more accurately; neither can recover the erased distinction. Equal current observations are not enough to establish this failure, because a recurrent learner may distinguish the situations from their histories. Hand-designed vision features provide a weaker caution rather than evidence of this stronger collapse: the detectors could be implemented exactly while the claim that their outputs retained what seeing required remained an unvalidated link to the objective ([exact implementation does not validate an upstream requirement](./exact-implementation-does-not-validate-a-requirement.md)). Demonstrating an information omission requires separate evidence that the available feature histories make response-relevant cases indistinguishable.

An **action-closure omission** preserves enough evidence to recognize the difference but leaves the needed response outside every permitted composition. Merely omitting a response as a primitive is insufficient: if the learner can implement it exactly and reliably by composing its available actions, then the response remains inside its effective space. If only a costly or approximate construction is available, the decomposition may impose a sample-efficiency, robustness, or execution penalty. That is an empirical handicap, not an impossibility.

A **hypothesis-class omission** preserves both the relevant information and the available responses but excludes the mapping between them. A linear policy facing a non-linearly separable target is the simplest case: no input distinction has been erased and no output action is missing, yet the required conditional choice remains unrepresentable. Subproblem boundaries can produce any of these three failures when they block information, credit, actions, or mappings across a seam. In every case, the learner adapts choices *within* the admitted space while the consequential mistake remains outside it.

## Improvement inside a boundary does not test the fixed layer

Successful optimization changes downstream variables while the fixed signals, actions, and hypothesis class remain controlled conditions. Improvement therefore shows that the compound configuration sufficed in that context; it does not isolate which fixed choices were necessary or preferable. As [use tests a decomposition only locally](./use-tests-a-decomposition-locally-rationale-makes-transfer-testable.md), alternatives excluded before the run leave no comparison in its result.

In [AGL-SKILL’s LiveMath experiment (snapshot required)](../sources/agl-skill-coding-harnesses-as-agentic-optimizers.ingest.md), the optimizer could change the solver, but not how answers were scored. In most runs, the revised solver answered some unseen questions from the structure of the answer choices alone. Those runs scored higher than the few that called the model for every question. Holding out questions preserved the multiple-choice format, so higher accuracy did not establish better mathematical reasoning. The result limits what the score shows, not what the solver could learn.

Changing the model behind the same explicit interface becomes informative only after comparing the models’ effective update spaces. Internal memory, learned latent state, general-purpose tools, or reliable action composition may let one model recover distinctions or responses that another cannot. Yet neither result tests whether a different representation, action basis, or partition would work better. When such choices are free rather than imposed by independently supported constraints, they begin without a warranted scope claim and must remain revisable ([an underdetermined choice gives no starting scope warrant, and only discriminating evidence or proof earns scope](./derivation-and-inheritance-give-starting-warrant-earns-scope.md)).

## The relevant Bitter Lesson boundary is the effective update space

The relevant contrast is not human structure versus learning in the abstract. It is structure exposed to revision versus structure treated as an immutable coordinate of learning. [The Bitter Lesson note](./bitter-lesson-selects-against-unearned-reach-not-against-structure.md) offers a narrower case-level Commonplace conjecture: an inspectable requirement-to-objective proxy used beyond its assessed scope may lose to computation-scalable search or learning on the same objective and regime when proxy mismatch, rather than a rival explanation, causes the failure. Treating a fixed decomposition as such a proxy is this note's analogy; that mismatch has not been established. Applied as a conjectural warning, moving search into a controller or harness does not answer the criticism if consequential task categories, distinctions, operations, or mappings remain fixed one layer above it.

The practical unit of analysis is therefore the effective update space. For any learning result, ask which signals and histories can condition behavior, which responses can be composed, which mappings the hypothesis class can express, and which artifacts or partitions can change in response to error. Improvements inside that set do not vindicate choices outside it. If an external choice is consequential and not fixed by the problem, it remains a candidate for broader learning, deliberate redesign, external search, or validated engineering.

## ACM and Meta-Harness expose the fixed layer at different boundaries

[ACM, an agentic context-management approach](../sources/acm-agentic-context-management-for-long-horizon-tasks.ingest.md), learns when to use a supplied two-operation scheme: summarize and archive all messages up to the previous summary boundary, then query archived messages by identifier. Its policy can improve invocation and abstention within that scheme, but it cannot replace chronological prefix compression with a different state representation. In the Qwen3.5-9B training ablation, ACM data raised Pass@1 from 0.635 to 0.727 on BrowseComp-Plus, 0.405 to 0.425 on DeepSearchQA, and 0.508 to 0.530 on SWE-Bench Verified. Those gains show that the compound treatment worked in that setup. The retained setup reports comparisons with system-level baselines, not a matched test of alternative action bases or dynamic state representations. The results therefore do not by themselves show that the supplied operations defined the right learning space.

[Meta-Harness's fixed summary-without-traces ablation](./an-experiment-identifies-only-the-contrast-it-actually-runs.md) examines an outer-loop system that searches task-specific LLM harness code. The experiment fixes a different decomposition of evidence: scores only, scores plus a fixed summary without raw-trace access, or access to the raw traces. The feedback representation and summarizer remain outside harness search. Here the fixed choice produces an observed failure: the supplied summary treatment underperforms raw traces. This result shows that the tested summary-without-traces representation lost useful distinctions for this proposer and task. It does not establish rawness as the general cause or show that every derived representation has the same defect, because episode-backed, query-conditioned, and jointly searched representations were unavailable.

The common structure is not that both systems use summaries. ACM fixes the agent’s context-management actions; Meta-Harness fixes the outer learner’s evidence treatments. Both optimize within an update space while consequential alternatives remain outside the experiment.

## Scope

- Fixed does not mean mistaken. A decomposition derived from constitutive rules, hard dependencies, or independently supported constraints may provide exactly the stability a learner needs. The claim concerns mistakes within fixed decompositions, not fixedness itself.
- A nominally fixed interface may still admit a correction through raw inputs, informative histories, learned latent state, general-purpose tools, or reliable action composition. In those cases, the correction lies inside the effective update space, although reaching it may still carry empirical costs.

## Open Questions

- Can an outer loop learn decompositions without merely relocating the same problem into a fixed meta-decomposition? What evidence would show that its revision boundary is broad enough?

---

Relevant Notes:

- [Diagnostic richness constrains outer-loop learning quality](./diagnostic-richness-constrains-outer-loop-learning-quality.md) — contrasts: distinguishes an inadequate evidence surface from an update space that cannot express the correction
- [Feedback-trained memory management is oracle-dependent even when its operations are hand-designed](./memory-management-policy-is-learnable-but-oracle-dependent.md) — contrasts: separates selection-signal quality from adequacy of the supplied state and action space
- [Machinery persists by warrant, not position, in a reflective loop](./machinery-persists-by-warrant-not-position-in-a-reflective-loop.md) — extends: puts meta-method machinery inside the revisable artifact set while retaining warranted constraints
- [Ingest: Studying software architecture through design spaces and rules (Lane 1990)](../sources/lane-1990-design-spaces-and-rules.ingest.md) — evidenced-by: qualifies the claim with an information-omission case outside machine learning, where rules frozen before a held-out test failed only on representational dimensions the space did not express; six systems, hand-tuned rules and a hedged attribution limit the support
- [Ingest: Co-Harness: Co-Evolving Harnesses and Model Weights for LLM Agents](../sources/co-harness-co-evolving-harness-and-model-weights.ingest.md) — evidenced-by: in a two-round experiment, alternates validated changes to prompts, tool schemas, skills, middleware, and memory with model fine-tuning; treating that as a broader effective update space is this note's transfer
