---
description: "Statistical conjecture: under structured shifts, revising a retained addressable theory needs fewer target observations than reconstructing it from input-outcome records, separate from how the theory was selected"
type: types/note.md
traits: [title-as-claim, has-external-sources, has-comparison]
tags: [learning-theory, discovery, self-improving-systems, theory-builder]
connected: "2026-12-08"
---

# Under structured shifts, revising a theory should take fewer observations than reconstructing it

The conjecture is statistical. Across a prespecified set of task families,
retaining and revising a source-derived theory should, on average, require
fewer new observations to recover performance than reconstructing it from
the same input and outcome records. A task may preserve a causal relation
while breaking a surface correlation. A theory that identifies the surviving
relation can guide several new predictions after one correction. A theory
that captured the correlation can make recovery slower.

This note studies an arrangement that retains
[addressable theories](./definitions/addressable-theory.md): formulated
assumptions, scope conditions, and parts that can be inspected and revised
individually. Theories may be expressed in natural language, causal models,
or programs. The arrangement meets the
[four-condition framework](./definitions/theory-builder.md): it states its theories,
acts on them, criticizes what they say, and lets the result of criticism
shape the next round. Two design choices above the framework's minimums characterize this
arrangement: fine-grained addressability, and the high grade of
[persistence](./definitions/theory-builder.md#persistence), where the
assembled theory and its testing record are kept for later problems. The
framework also covers systems that replace a criticized theory whole, and
builders whose results persist less: they rebuild the theory from retained
criticism, or keep nothing beyond one run. This note tests the persistence
and revision comparison against reconstruction from records of inputs and
outcomes only, which carry nothing that criticism produced across runs
(leaving the addressability-grain contrast against whole-replacement builders
to the [comparison of two ways to criticize a theory](../notes/what-does-a-learning-system-gain-by-retaining-a-theory.md#bet-two-criticism-can-name-a-separable-premise)).
Meeting these conditions does not guarantee improvement: whether the arrangement improves
capacity for future action is a separate empirical claim.

The full pathway runs from observations through theory search and
[assessing explanatory-reach](./assessing-explanatory-reach-requires-form-matched-tests-of-mechanism.md)
to retaining, reusing, and revising an addressable theory:

> **observations → theory search → assessment of explanatory-reach → retained addressable theory → reuse or revision**

This note tests only the downstream reuse-and-revision step once a
source-derived theory is in hand. Whether
[selecting theories by explanatory-reach beats source fit under structured shifts](./selecting-theories-by-explanatory-reach-should-beat-source-fit.md)
is a separate statistical conjecture: a useful supplied theory can deliver a
reuse benefit without being chosen by an explanatory-reach selector, and a gain
from the complete arrangement does not establish the selector's contribution.
The [worked theory-retention note](../notes/what-does-a-learning-system-gain-by-retaining-a-theory.md)
proposes separate tests of the roles of criticism, addressability, and persistence.

## Explanatory-reach supplies the leverage

A theory has [explanatory-reach](./first-principles-reasoning-selects-for-explanatory-reach-over.md) when it captures structure that supports correct conclusions beyond the observations that produced it. That structure may be a causal mechanism, invariant, modular decomposition, compositional rule, or reusable program.

A **structured shift** changes a parameter, dependency or applicability condition of the task while preserving a specified causal or compositional relation. Both the changed element and the preserved relation must be specified from the task design before observing either learner. A shift qualifies even if both learners miss the surviving relation. Against a learner that infers each target behavior independently, identifying which premise, parameter, component, or applicability condition changed lets one theory-level revision update many downstream predictions at once.

Consider a release exporter whose retained theory says that edits need a
manifest check when the exporter reads the file, and that its configured input
list names every file it reads. Adding a documentation file to that list calls
for applying the existing theory. Later, the exporter gains support for
included snippets. An edit to an unlisted snippet passes a syntax check but
produces an invalid manifest. Criticism identifies the false premise: the
configured list names entry points, not every dependency. The revised theory
includes files reachable through includes, while preserving the connection
between executable consumption and checking. It changes the predicted checks
for other snippets that have never failed.

Prequential coding gives this example a quantitative prediction. Compare a learner that keeps the exporter theory with one that reconstructs it from the source records. For each edit, each predicts the probability that a manifest check is needed
before seeing the outcome. An outcome assigned probability one half costs
one bit to encode. An outcome assigned one quarter costs two. Summing these
costs gives the ideal code length for communicating the outcomes to someone
using the same learner. Elmoznino and colleagues identify this sum with
cumulative next-token log loss. They argue that training to minimize it
across tasks favors simple rules that predict well from few examples. That
simplicity incentive is their interpretation. The coding identity holds
even for a learner that exploits a shortcut. As the authors put it, prequential code length "conditions on the choice of a learner" ([Elmoznino et al.](../sources/in-context-learning-and-occams-razor.ingest.md), verbatim). A shared pretrained model can already encode much of the task structure.

In the exporter example, one failed check can expose the mistaken premise
about the input list. If the learner repairs that premise, every later
included snippet gives it a chance to predict correctly before another
failure teaches the same lesson. Against the reconstruction baseline, however,
retaining the theory saves target observations — not just computation — only
insofar as raw input and outcome records underdetermine which relation the
source theory singled out or omit the testing record that localized which
premise held and which failed. Under a fixed inference budget, a reconstructor
that recovers the surviving relation less reliably needs extra target
observations to re-identify it; the expected saving is that recovery-probability
gap multiplied by the cross-case leverage of the surviving relation. Retaining
the theory saves target bits only insofar as the revised predictions give the
observed outcomes higher probability overall than reconstruction would. A
learner that reliably reconstructs the same rule before the first target
prediction could match every prediction while spending more computation. The
target code length is conditional on what each learner already has. The cost of
obtaining that knowledge therefore needs separate accounting on both sides, as
when [comparing description lengths across vocabularies](./comparing-explanation-lengths-requires-fixing-the-unit-vocabulary.md).

This is also the central risk. A broad but wrong theory produces broader negative transfer than a local association does, because it is wrong just as widely as it would have been useful — and [stating where a lesson stops](./abstract-an-experience-only-when-you-can-state-the-boundary.md) is a judgment, not something the evidence hands over.

## The capability at issue is reasoning about theories

Testing the whole pathway requires more than storing explicit rules. The learner needs operations for constructing candidates, deriving consequences, identifying assumptions, comparing explanations, seeking discriminating evidence, and revising content or scope. The reuse hypothesis can instead be tested with a supplied theory, isolating its use and revision from discovery and selection. Search and assessment stay distinct stages, [since a proposal-selection loop requires search, evaluation, and operative retention](./generate-and-test-learning-requires-search-evaluation-and-retention.md): a system can be starved by its search range while its evaluator is sound, or flooded with candidates its evaluator cannot rank.

LLMs can operate on natural-language theories before the relevant concepts have
been formalized: expose an assumption, derive consequences, propose a
counterexample, or rewrite an applicability condition. Consequences attributed
to prose depend on interpretation, and locating the cause of a failure requires
judgment. A plausible post-hoc explanation can be mistaken for a diagnosis.
Criticism can also overturn a core assumption or require replacing the whole
theory; addressing one part imposes no minimum-edit rule. Whether LLM
evaluators can also select theories with genuine explanatory-reach ahead of a
shift is examined separately in the
[explanatory-reach selection conjecture](./selecting-theories-by-explanatory-reach-should-beat-source-fit.md).

## Addressable parts supply an update interface

A parametric learner can acquire reusable structure. Features learned in one network transfer to related tasks ([Yosinski et al. 2014](https://arxiv.org/abs/1411.1792)), meta-learned initializations adapt from a handful of examples ([Finn, Abbeel, and Levine 2017](https://arxiv.org/abs/1703.03400)), and gradient updates can produce behavior equivalent to revising a theory. The claim cannot be that weights contain only correlations or that they cannot encode theories.

The distinction concerns the interface available to the learning process.
Where retention is purely parametric and no semantic interface exposes what
was retained, an individual theory is not available as a named update target.
The process cannot use that interface to inspect an assumption or revise a
scope condition. The extent and collateral effects of updates must be
assessed behaviorally. This does not classify unknown model-internal
processing: an opaque model may formulate and criticize theories privately.
Evidence of weights or missing visible rationale does not by itself settle
whether a system meets the four conditions.

[Addressability](./definitions/addressable-theory.md) makes particular
assumptions and scope conditions available for revision, and comes in degrees.
A theory that can only be replaced whole can still be criticized and can
support learning. Separately editable parts make candidate repairs easier to
name; they do not guarantee correct diagnosis or preservation of other
behavior. Addressability alone also does not supply cross-case leverage: a
case-by-case lookup table can achieve zero source error and fine-grained
editability with no collateral damage, yet by definition editing one entry
never updates unseen cases (reflecting the same absence of reused structure
that makes a lookup table expensive when
[comparing explanation lengths](./comparing-explanation-lengths-requires-fixing-the-unit-vocabulary.md)).
Cross-case leverage comes from shared premises reused across cases, which is
the same coupling that makes regression checks necessary when a shared premise
changes.

Two lines of work show this is a claim about a default rather than an impossibility, and the shape of their shortfall is more informative than the fact that they exist. [ROME](../sources/rome-locating-and-editing-factual-associations-in-gpt.ingest.md) applies a rank-one update to transformer weights to change a selected factual association — "factual associations correspond to localized, directly-editable computations" ([ROME, Overview](../sources/rome-locating-and-editing-factual-associations-in-gpt.ingest.md), verbatim) — and reports specificity and counterfactual-generalization tests. Calling this content-addressability without scope-addressability is the comparison here: the edit target is addressable, but the edited artifact exposes no premise or applicability boundary to rescope. Concept bottleneck models take the other route, supervising a legible concept layer during training: "By construction, we can intervene on these concept bottleneck models by editing their predicted concept values and propagating these changes to the final prediction" ([Concept bottleneck models, abstract](../sources/concept-bottleneck-models-paper-v3.ingest.md), verbatim). The correction is per-inference rather than a persistent theory revision. In the paper's OAI oracle-correction experiments, a linear downstream predictor benefited less from correction than its nonlinear counterpart despite similar initial task and concept accuracies. Separately, correction slightly increased error in a joint control model with low concept-loss weight and poorer concept alignment. These are limits on correction within a supplied concept vocabulary, not tests of persistent theory revision.

The comparison is therefore between arrangements exposing different update
interfaces, not between learning and non-learning or between neural and
symbolic systems. [Representational form](./definitions/representational-form.md)
helps describe these interfaces. An LLM using retained prose is a hybrid:
weights supply interpretation while artifacts supply persistent identity and
separately revisable content.

## Formalization can buy a mechanical acceptance test

DreamCoder ranks proposed libraries by the combined description length of the
library and the solutions rewritten in its terms. Its objective favors
"libraries that best compress programs found during waking" ([DreamCoder](../sources/dreamcoder-wake-sleep-full-paper.ingest.md), verbatim). Reusable functions shorten the search path to a solution. The neural recognition model narrows the branches explored along that path. Held-out tasks within the studied domains test the combined system. Establishing that a retained abstraction saves observations after its premises change would require a separate comparison. A formal objective makes library choices checkable at the cost of specifying primitives, a search space and a score, as in the [causal and proof obligations for formal systems](./formal-systems-assess-explanatory-reach-through-causal-and-proof.md).

## What the negative results actually bound

Generic "off-distribution" predicts nothing, since some shifts destroy every regularity any system could have retained. The conjecture is conditional on structured shifts, and the transfer literature supports that conditional shape and no more: reusable causal mechanisms are proposed as what survives intervention-like change ([Schölkopf et al. 2021](../sources/towards-causal-representation-learning.ingest.md)), cross-environment stability is proposed as evidence for causal predictors — "we collect all models that do show invariance in their predictive accuracy across settings and interventions. The causal model will be a member of this set of models with high probability" ([Peters, Bühlmann, and Meinshausen 2016, abstract](../sources/causal-inference-using-invariant-prediction.ingest.md), verbatim) — and speed of adaptation to such change can be made a training signal ([Bengio et al. 2019](https://arxiv.org/abs/1901.10912)).

Generalization under shift is hard and assumption-dependent for every method. Under the benchmarks and model-selection procedures studied in [DomainBed](../sources/in-search-of-lost-domain-generalization.ingest.md), the evaluated domain-generalization methods did not consistently beat carefully implemented empirical risk minimization. [Rosenfeld, Ravikumar, and Risteski](../sources/rosenfeld-risks-of-invariant-risk-minimization.ingest.md) bound invariant risk minimization specifically: in their linear Gaussian setting it needs more environments than the environmental-feature dimension, and with nonlinear featurizers the objective *permits* a predictor that is near-identical to the invariant one on the training distribution and reverts to ERM on most sufficiently shifted test points, with an exponentially small penalty. That second result is a formal existence construction. The paper also reports confirming synthetic fits from its own model, but not how often practical optimization reaches the constructed failure outside that setting. This keeps the result compatible with invariance-as-hypothesis-test rather than contradicting it.

The [Mastermind experiments](../sources/in-context-learning-and-occams-razor.ingest.md) also bound transfer from prequential training. On Mastermind, gradient descent overtook the in-context learner with enough examples. On a novel variant, the tested GPT-4 performed worse than a naive baseline predicting the marginal label distribution over the context. Trials where every source theory needs revision or complete replacement therefore remain necessary to test negative transfer.

The [Bitter Lesson comparison](./bitter-lesson-selects-against-unearned-reach-not-against-structure.md)
does not guarantee that assessed structure survives scaling. Searching theory
space and testing candidates can produce structure instead of relying only on
hand-supplied priors; whether that procedure remains competitive is a further
conjecture. A sufficiently scaled system might perform the useful search
internally, making external artifacts dispensable. The [retained realization
must earn its costs](./a-complete-theory-path-does-not-establish-improved-capacity.md#the-current-llm-plus-artifact-realization).
Nothing here establishes its permanent advantage.

## Cost can erase the gain

The sample-efficiency hypothesis concerns new target observations only. Distinct from it is whether the advantage survives full accounting: theory discovery, [codification](./definitions/codification.md), retrieval, applicability checking, validation, application, maintenance, and correction on one side; pretraining, adaptation data, optimization, and evaluation on the other. Folding every entry into "sample efficiency" conflates the two.

Fair accounting counts the historical evidence available to both learners and
separates discovery, validation, and optimization costs from the operating
cost of using the result. Even a correct rule incurs a cost whenever the
system checks whether it applies. Minton describes the admission decision:
"PRODIGY compares the cost of matching the rule against the savings that the rule would have produced had it been in the system" ([Minton](../sources/minton-utility-of-ebl-aaai88.ingest.md), verbatim).
A rule's average saving when applicable must be weighted by how often it
applies, so unsuccessful match checks and failed retrievals belong on the
same ledger as successful uses. If a check depends on interpreting prose,
its result warrants automation only within the
[domain that the check can assess](./warranted-autonomy-is-bounded-by-oracle-domain.md).

When per-step computation or context is scarce and nearby tasks share
demands, a third strategy is tracking: keeping what matters now and
discarding it when demand changes, or
"Learning things when they are needed and discarding them when they are not" ([Big World Hypothesis](../sources/big-world-hypothesis.ingest.md), verbatim).
Under a tight resource limit, cheaper forgetting can beat persistent reuse
even if persistent reuse needs fewer target observations, so target
observations and operating cost must be tracked separately.

## What would test the conjecture

**Reuse and revision comparison.** Use the same base model, source observations,
and inference budget. Keep the initial source-derived theory fixed across
arms that retain it unchanged, allow additions only, or permit revision.
Compare persistence grades separately. Against reconstruction from retained
formulated criticisms—another arrangement meeting all four conditions whose assembled theory does not
persist—the contrast asks what keeping the assembled theory buys. Against
reconstruction from records containing only inputs and outcomes, the
persistence baseline, it asks what keeping the work of criticism buys. A
reconstructor that states, criticizes, and revises within a run is still a
builder at that run's grade, so this contrast does not establish that it
lacks formulated criticism. Indexed traces containing the same conjectures
and criticism can implement retained theory; file format does not
distinguish the treatments.

Give both arms searchable input and outcome records, the same search tools and context budget, and explicit directions to the records. Let reconstruction start before the first target prediction, and allow both arms to retain what they infer across successive target cases; the contrast is what persists from source to target across the shift. In a HyperAgents rerun, the performance gap "substantially narrows when the starting prompt states the location of evaluation logs" ([Waiting for Gödel](../sources/waiting-for-godel-self-improving-agents.ingest.md), verbatim). Equal permissions alone leave this difference in discoverability.

Hold the base model fixed within each comparison and repeat across model capabilities. On Hatchery’s SQL suite, adding a reflection wiki to raw logs increased mean reward by 0.227 for Sonnet 5.5. For Opus the reported scores were "raw logs 0.768, raw logs plus wiki 0.757" ([Hatchery](../sources/the-bitter-lesson-for-agent-memory.ingest.md), verbatim). Those are model-specific means for a wiki and its construction procedure. They motivate testing whether a stronger reconstructor can recover what the retained artifact supplies. A matched descriptive summary can also test whether presentation alone explains an advantage over raw records. If the supplied theory contains evidence absent from the source records, report the result as a test of the ability to use it.

Give the reuse and reconstruction arms the same ordered target cases. Count
how many observations each needs to recover a specified performance level.
Also record cumulative log loss in bits over a common number of cases. Two
arms can reach the threshold on the same observation yet differ in how costly
their early errors were. For both arms, use the same procedure to elicit probabilities from prose. Fit any calibration on separate source cases and freeze it before scoring. Report calibration and decision accuracy separately: two learners can make the same decisions while the more overconfident one pays more bits for its mistakes.

Apply controlled shifts of distinct kinds: surface change preserving the mechanism; intervention preserving some causal modules; change invalidating one applicability condition; change invalidating the theory entirely; and a deceptive correlation that held across every source observation. Measure target observations needed to recover performance, mechanism identification, scope calibration, collateral damage to unaffected cases, false transfer, and discovery and validation costs. Holding the initial source-derived theory fixed isolates reuse and revision from [how candidate theories are selected](./selecting-theories-by-explanatory-reach-should-beat-source-fit.md). Evaluate the comparison over repeated task sets; a single favorable shift cannot establish the conjecture.

Estimate the average saving against reconstruction from input and outcome records, and report the comparison with reconstruction from retained criticisms separately. Where a scope condition changes, permitting revision should improve adaptation relative to freezing that same theory. Incorrect or invalidated theories test the risk of negative transfer; they need not defeat every repair procedure.

Before testing, specify the family weights, recovery criterion, target observation budget, and treatment of runs that never recover, retaining trials where a surviving relation was absent from the source theory, where a false premise spreads error to many cases, or where the shift invalidates the theory completely. Separate recovery after the shift from initial harm and collateral damage to unaffected cases, and assess predictive capacity directly rather than requiring a text edit. Compare paired outcomes within families and average across families using those weights. A reproducible zero or reversed mean saving counts against reuse in that population; on scope-changing shifts, a reproducible zero or reversed saving relative to freezing the same theory counts against the revision sub-claim.

## Scope

- The reuse conjecture applies to structured shifts that preserve a specified causal or compositional relation; under complete invalidation or unstructured shifts, a retained broad theory can worsen recovery and cost more to repair than starting over.
- Neither explicit representation nor local editability establishes explanatory-reach; a theory that survives testing can also change how heavily the system relies on it without any text edit, so predictive capacity must be assessed directly.
- Fewer target observations is a separate claim from lower total cost and from outperforming tracking under tight per-step compute or context limits.
- None of the cited external studies directly tests retaining and revising a source-derived theory across a controlled structured shift; they bound parts of the comparison rather than corroborating the conjecture.

## Open Questions

- Whether a task family with controlled structured shift can be exhibited where this pathway measurably reaches fixed performance on fewer target observations — and whether one can be exhibited where it measurably fails to.
- Whether hybrid pathways — parametric adaptation guided by retrieved explicit theories — dominate both pure pathways, turning the contest into an engineering question about composition.
- At what library size and recurrence rate do consultation and maintenance cost more than successful reuse saves, compared with search on demand or tracking under the same budget?

---

Relevant Notes:

- [Selecting theories by explanatory-reach should beat source fit under structured shifts](./selecting-theories-by-explanatory-reach-should-beat-source-fit.md) — extends: the separate statistical conjecture testing whether explanatory-reach selection chooses better-transferring candidates before reuse
- [Four conditions for criticism of stated theories](./definitions/theory-builder.md) — grounds: the arrangement studied; the framework requires iteration, not high persistence or fine-grained addressability
- [Addressable theory](./definitions/addressable-theory.md) — defined-in: the chosen structural property whose payoff is conjectured
- [Assessing explanatory-reach requires form-matched tests of mechanism](./assessing-explanatory-reach-requires-form-matched-tests-of-mechanism.md) — grounds: what evaluating claimed generality requires, and which retention alone does not supply
- [First-principles reasoning selects for explanatory-reach over adaptive fit](./first-principles-reasoning-selects-for-explanatory-reach-over.md) — grounds: the property that carries the conjectured gain, and the negative test that judges it
- [Recognition, not linking, is the hard problem in knowledge systems](./recognition-not-linking-is-the-hard-problem-in-knowledge-systems.md) — grounds: theory search turns on recognizing prior observations as instances of a proposed structure, the step that carries the cost
- [Abstract an experience into a lesson only when you can state where the lesson stops](./abstract-an-experience-only-when-you-can-state-the-boundary.md) — grounds: stating applicability conditions is a judgment, not a derivation from the evidence
- [A proposal-selection improvement loop requires search, evaluation, and operative retention](./generate-and-test-learning-requires-search-evaluation-and-retention.md) — grounds: the search/evaluation split that keeps theory generation distinct from assessing explanatory-reach
- [Representational form](./definitions/representational-form.md) — defined-in: the natural-language, symbolic, and distributed-parametric axis the parametric contrast runs along
- [Codification](./definitions/codification.md) — defined-in: the natural-language-to-symbolic crossing the cost ledger names
- [Causal and proof obligations are two formal routes to assessing explanatory-reach](./formal-systems-assess-explanatory-reach-through-causal-and-proof.md) — extends: develops the formal routes and their dependence on a supplied language
- [World models assess explanatory-reach through action-conditioned prediction](./world-models-assess-explanatory-reach-through-action-conditioned.md) — contrasts: a distributed-parametric route to the same assessment
- [Warranted autonomy is bounded by oracle domain](./warranted-autonomy-is-bounded-by-oracle-domain.md) — mechanism: why validation warrants conclusions only within the domain its checks cover
- [Localized retention pays when sparse changes have bounded impact in a matching decomposition](./localized-retention-pays-where-change-is-sparse-in-a-matching.md) — mechanism: specifies when one premise repair stays cheap rather than spreading — matching decomposition and explicit, bounded impact closure
- [Reflection makes retained lessons second-order: a lesson can reject or rescope a prior commitment](./reflection-makes-retained-lessons-second-order.md) — mechanism: supplies the second-order reject, rescope, and revise operations the revision arm relies on
- [Revision guided by rationale needs faithfulness, not just legibility](./revision-guided-by-rationale-needs-faithfulness-not-just-legibility.md) — extends: develops the diagnosis hazard where misleading recorded rationale directs revision to the wrong premise
- [Retaining episode evidence keeps a distilled rule open to re-examination](./retaining-episode-evidence-keeps-a-distilled-rule-open-to.md) — grounds: backs the reconstruction-baseline analysis from the records side — evidence for reconstruction is not reconstruction itself, while conceding cases alone can win when reconstruction succeeds
- [Explicit retention provides direct targets for selective revision](./only-explicit-retention-is-durable-writable-and-addressable.md) — grounds: separates durability, writability, and addressability to anchor the update-interface contrast
- [Rediscovery costs on recurring tasks can justify gated code reuse](./rediscovery-costs-on-recurring-tasks-can-justify-gated-code-reuse.md) — contrasts: neighboring retain-versus-regenerate conjecture on total work rather than target observations, sharing the reliable-reconstructor refuter
- [ROME](../sources/rome-locating-and-editing-factual-associations-in-gpt.ingest.md) — evidenced-by: editing one factual association bounds the contrast with parametric updates to cases requiring an editable scope condition
- [Concept bottleneck models](../sources/concept-bottleneck-models-paper-v3.ingest.md) — evidenced-by: bounds the addressability contrast — per-inference concept correction separates access to an editable part from persistent revision
- [DreamCoder](../sources/dreamcoder-wake-sleep-full-paper.ingest.md) — evidenced-by: bounds formal reuse — library scoring supplies a formal reuse comparison whose within-domain tests leave premise-breaking shifts open
- [Towards causal representation learning](../sources/towards-causal-representation-learning.ingest.md) — evidenced-by: bounds the shift premise — reusable causal modules narrow which shifts could reward retaining a mechanism
- [Invariant prediction](../sources/causal-inference-using-invariant-prediction.ingest.md) — evidenced-by: bounds source-side invariance — stability across observed interventions constrains which source predictors merit a transfer test
- [DomainBed](../sources/in-search-of-lost-domain-generalization.ingest.md) — evidenced-by: bounds transfer claims — tuned empirical risk minimization supplies a competitive comparator for gains attributed to a special transfer method
- [Risks of invariant risk minimization](../sources/rosenfeld-risks-of-invariant-risk-minimization.ingest.md) — evidenced-by: bounds formal invariance — an invariance objective can admit predictors that diverge after a shift despite similar source penalties
- [Elmoznino et al.](../sources/in-context-learning-and-occams-razor.ingest.md) — evidenced-by: conditional predictive cost bounds what early success establishes about simplicity or reach
- [Minton](../sources/minton-utility-of-ebl-aaai88.ingest.md) — evidenced-by: qualifies operating-cost claims — recurring matching costs can reverse the operating advantage of keeping a correct rule
- [Big World Hypothesis](../sources/big-world-hypothesis.ingest.md) — evidenced-by: bounds persistent reuse — tracking supplies a resource-limited alternative when demand is temporally coherent
- [Waiting for Gödel](../sources/waiting-for-godel-self-improving-agents.ingest.md) — evidenced-by: qualifies baseline design — unequal directions to available evidence can inflate an apparent retention advantage
- [Hatchery](../sources/the-bitter-lesson-for-agent-memory.ingest.md) — evidenced-by: qualifies the reconstruction baseline — the model-specific wiki increment makes searchable reconstruction across model tiers a necessary comparator
