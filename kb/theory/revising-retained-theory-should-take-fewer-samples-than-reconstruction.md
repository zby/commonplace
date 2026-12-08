---
description: "Statistical conjecture: under structured shifts, revising a retained addressable theory needs fewer target observations than reconstructing it; a separate conjecture compares reach-based selection against final-fit and prequential-code selection"
type: types/note.md
traits: [title-as-claim, has-external-sources, has-comparison]
tags: [learning-theory, discovery, self-improving-systems, theory-builder]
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
or programs. The arrangement is a
[theory builder](./definitions/theory-builder.md): it states its theories,
acts on them, criticizes what they say, and lets the result of criticism
shape the next round. Two design choices above the definition's minimums characterize this
arrangement: fine-grained addressability, and the high grade of
[persistence](./definitions/theory-builder.md#persistence), where the
assembled theory and its testing record are kept for later problems. The
definition also admits builders that replace a criticized theory whole, and
builders whose results persist less: they rebuild the theory from retained
criticism, or keep nothing beyond one run. This note tests the persistence
and revision comparison against reconstruction from records of inputs and
outcomes only, which carry nothing that criticism produced across runs
(leaving the addressability-grain contrast against whole-replacement builders
to the [companion note](./commonplace-builds-a-theory-builder-and-tests-whether-it-learns.md)).
Operating a theory builder does not guarantee learning: whether it improves
capacity for future action is a separate empirical claim.

The conjectured pathway is:

> **observations → theory search → assessment of explanatory-reach → retained addressable theory → reuse or revision**

It contains two separable statistical hypotheses:

- **Reuse and revision:** across structured shifts, retaining and revising a
  source-derived theory should, on average, require fewer target observations
  than reconstructing it from input and outcome records.
- **Selection (base and stronger claims):** among candidates within a
  prespecified final-source-fit tolerance, preferring estimated
  explanatory-reach should, on average, select theories with better held-out
  transfer than selecting the best final source fit (breaking exact ties
  uniformly at random). The stronger selection claim is that it also beats
  selecting by shortest source prequential code length.

The selector estimates [explanatory-reach](./first-principles-reasoning-selects-for-explanatory-reach-over.md)
by asking which consequences should survive a change in premises.
[Assessing that claim](./assessing-explanatory-reach-requires-form-matched-tests-of-mechanism.md)
is a proposed capability of the selector. The [companion note](./commonplace-builds-a-theory-builder-and-tests-whether-it-learns.md)
tests the roles of criticism, addressability and persistence.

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

Testing the whole pathway requires more than storing explicit rules. The learner needs operations for constructing candidates, deriving consequences, identifying assumptions, comparing explanations, seeking discriminating evidence, and revising content or scope. The reuse hypothesis can instead be tested with a supplied theory, isolating its use and revision from discovery and selection. Search and assessment stay distinct stages, [since a proposal-selection loop requires search, evaluation, and operative retention](./a-proposal-selection-loop-requires-search-evaluation-and-retention.md): a system can be starved by its search range while its evaluator is sound, or flooded with candidates its evaluator cannot rank.

LLMs can operate on natural-language candidates before the relevant concepts
have been formalized: expose an assumption, compare mechanisms, propose a
counterexample, or rewrite an applicability condition. Consequences attributed
to prose depend on interpretation, and locating the cause of a failure requires
judgment. A plausible post-hoc explanation can be mistaken for a diagnosis.
Criticism can also overturn a core assumption or require replacing the
whole theory; addressing one part imposes no minimum-edit rule. How reliably
LLMs select theories with genuine explanatory-reach remains open, and two
benchmarks measure adjacent behaviors.

[DiscoverPhysics](../sources/discoverphysics-benchmarking-llms-out-of-the-box-scientific.ingest.md) places agents in simulated worlds whose laws deliberately differ from our universe's physics, has them propose experiments and observe trajectory data, and collects both a natural-language explanation and a Python implementation of the discovered law. Its abstract-level capture reports that "Strong predictive accuracy doesn't guarantee quality conceptual explanations" ([DiscoverPhysics, Findings](../sources/discoverphysics-benchmarking-llms-out-of-the-box-scientific.ingest.md), verbatim). The capture does not reveal how explanation quality was scored or quantify the dissociation.

FalsifyBench deliberately drew its opening WordNet examples from a category
nested inside the hidden rule. As a result, "players typically began with a hypothesis that was more specific than the true rule" ([FalsifyBench](../sources/falsifybench-rule-discovery-games-full-text.ingest.md), verbatim). Testing outside that hypothesis could expose its missing cases. Across models, reliance on positive tests correlated negatively with success (Spearman ρ = −0.779). As the paper's appendix notes for overly broad hypotheses, testing within the hypothesis can instead expose an exception. Each model served as its own stateless oracle in a separate call, and the comparison observes strategies within games without assigning them experimentally.

Neither benchmark tests retaining and revising a theory across a controlled shift: DiscoverPhysics separates two submitted outputs inside one benchmark, and FalsifyBench measures within-game probe strategies without cross-game persistence.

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
whether a system meets the theory-builder conditions.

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

The [Mastermind experiments](../sources/in-context-learning-and-occams-razor.ingest.md) also bound transfer from prequential training. On Mastermind, gradient descent overtook the in-context learner with enough examples. On a novel variant, the tested GPT-4 performed worse than a naive baseline predicting the marginal label distribution over the context. A different failure is possible when a shift makes every candidate inadequate. Grünwald observes that under misspecification, "both MDL and Bayesian inference may sometimes do a bad job in finding the ‘best’ approximation within this class of not-so-good hypotheses" ([Grünwald](../sources/grunwald-mdl-tutorial.ingest.md), verbatim). This motivates trials where every source candidate needs revision.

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
formulated criticisms, another theory builder whose assembled theory does not
persist, the contrast asks what keeping the assembled theory buys. Against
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
their early errors were. For both comparisons, use the same procedure to elicit probabilities from prose. Fit any calibration on separate source cases and freeze it before scoring. Report calibration and decision accuracy separately: two learners can make the same decisions while the more overconfident one pays more bits for its mistakes.

**Selection comparison.** Give each selector the same candidate theories,
source evidence and selection budget. Measure final source fit over all source
cases once revealed, including reserved cases. Among candidates within a
prespecified final-source-fit tolerance, compare three choices: strict best
final source fit (breaking exact ties uniformly at random), shortest source
prequential code, and greatest estimated explanatory-reach. Hold subsequent
application and revision fixed, and withhold all target outcomes until
selection is complete.

For the coding comparison, construct the candidates from an initial source
sample and reserve fresh source cases in a common order. Use the same
procedure to turn each candidate and the cases seen so far into a probability
for the next outcome. Record that probability before revealing the outcome,
then allow the same opportunities to update each predictor. The shortest
code rewards a candidate that supports good predictions early. If the
predictors ignore new observations, the score measures predictive fit on
the reserved cases and says nothing about speed of adaptation.

This separates what each selector rules out. Final source fit over all
revealed source cases cannot distinguish a case-by-case lookup table, a
compact source-domain shortcut, and a causal mechanism when all three fit the
source cases. Source prequential coding already penalizes a lookup table,
which has no entry for any fresh reserved case, leaving the narrower contest
between compact shortcuts and mechanisms. Suppose, in a different source
history, the exporter reads no documentation files during the source trials.
“Documentation files are safe” could earn as short a source code as the rule
based on which files the exporter reads. An included document separates their
predictions. Across such shifts, better transfer from selection by
explanatory-reach would show what the mechanism judgment adds beyond both
final fit and early predictive success. Record which candidates the selectors
actually choose. Identical choices leave their relative merits unresolved on
those trials.

Break shared task-format cues explicitly. On LiveMath, "most runs answer a subset of the test set from the answer selection structure alone" ([AGL-SKILL](../sources/agl-skill-coding-harnesses-as-agentic-optimizers.ingest.md), verbatim). Holding out more questions in that format can preserve the shortcut. Vary the answer format independently of the underlying problem and check whether the selected theory still predicts the outcome.

Apply controlled shifts of distinct kinds: surface change preserving the mechanism; intervention preserving some causal modules; change invalidating one applicability condition; change invalidating the theory entirely; and a deceptive correlation that held across every source observation. Measure target observations needed to recover performance, mechanism identification, scope calibration, collateral damage to unaffected cases, false transfer, and discovery and validation costs. Evaluate both comparisons over repeated task and candidate sets; a lucky theory choice cannot establish a selector's reliability.

- **Reuse and revision:** estimate the average saving against reconstruction from input and outcome records. Report the comparison with reconstruction from retained criticisms separately. Where a scope condition changes, permitting revision should improve adaptation relative to freezing that same theory. Incorrect or invalidated theories test the risk of negative transfer; they need not defeat every repair procedure.
- **Selection:** under the base claim, reach-based selection should choose theories with better held-out transfer, or less harmful overgeneralization, than selection by final source fit (with exact ties broken uniformly at random). Under the stronger claim, it should also outperform selection by source prequential code length, showing a gain beyond early predictive success.

Before testing, specify the family weights, recovery criterion, target observation budget, and treatment of runs that never recover, retaining trials where a surviving relation was absent from the source theory, where a false premise spreads error to many cases, or where the shift invalidates the theory completely. Separate recovery after the shift from initial harm and collateral damage to unaffected cases, and assess predictive capacity directly rather than requiring a text edit. Compare paired outcomes within families and average across families using those weights. A reproducible zero or reversed mean saving counts against reuse in that population; on scope-changing shifts, a reproducible zero or reversed saving relative to freezing the same theory counts against the revision sub-claim. Test selection on a prespecified held-out transfer score with the same weighting. A reproducible zero or reversed gain over final-fit selection counts against the base selection claim there; a reproducible zero or reversed gain over source prequential code length counts against the stronger selection claim.

## Scope

- The reuse conjecture applies to structured shifts that preserve a specified causal or compositional relation; under complete invalidation or unstructured shifts, a retained broad theory can worsen recovery and cost more to repair than starting over.
- Neither explicit representation nor local editability establishes explanatory-reach; a theory that survives testing can also change how heavily the system relies on it without any text edit, so predictive capacity must be assessed directly.
- Fewer target observations is a separate claim from lower total cost and from outperforming tracking under tight per-step compute or context limits.
- None of the cited external studies directly tests retaining and revising a source-derived theory across a controlled structured shift; they bound parts of the comparison rather than corroborating either conjecture.

## Open Questions

- Whether a task family with controlled structured shift can be exhibited where this pathway measurably reaches fixed performance on fewer target observations — and whether one can be exhibited where it measurably fails to.
- How often the three selectors choose different theories when final source fit, source prequential code length and estimated explanatory-reach disagree, and how much the shared revision procedure affects the outcome.
- Whether hybrid pathways — parametric adaptation guided by retrieved explicit theories — dominate both pure pathways, turning the contest into an engineering question about composition.
- Whether a theory's explanatory-reach can be estimated from its addressable form before any shift tests it, or whether legibility supplies only a handle on reach established some other way.
- Whether validating a theory's reach against an informally specified shift is itself target-data-free, or quietly consumes the observations the conjecture claims to save.
- At what library size and recurrence rate do consultation and maintenance cost more than successful reuse saves, compared with search on demand or tracking under the same budget?
- Whether, and under which conditions, LLM evaluators rank natural-language theories by explanatory-reach reliably enough to improve held-out transfer beyond both final source fit and early predictive success, and which premise changes distinguish the three selectors.

---

Relevant Notes:

- [Theory builder](./definitions/theory-builder.md) — defined-in: the arrangement studied; membership requires iteration, not high persistence or fine-grained addressability
- [Addressable theory](./definitions/addressable-theory.md) — defined-in: the chosen structural property whose payoff is conjectured
- [Assessing explanatory-reach requires form-matched tests of mechanism](./assessing-explanatory-reach-requires-form-matched-tests-of-mechanism.md) — grounds: what evaluating claimed generality requires in the selector whose reach could pay, and which retention does not supply
- [First-principles reasoning selects for explanatory-reach over adaptive fit](./first-principles-reasoning-selects-for-explanatory-reach-over.md) — grounds: the property that carries the conjectured gain, and the negative test that judges it
- [Recognition, not linking, is the hard problem in knowledge systems](./recognition-not-linking-is-the-hard-problem-in-knowledge-systems.md) — grounds: theory search turns on recognizing prior observations as instances of a proposed structure, the step that carries the cost
- [Abstract an experience into a lesson only when you can state where the lesson stops](./abstract-an-experience-only-when-you-can-state-the-boundary.md) — grounds: stating applicability conditions is a judgment, not a derivation from the evidence
- [A proposal-selection improvement loop requires search, evaluation, and operative retention](./a-proposal-selection-loop-requires-search-evaluation-and-retention.md) — grounds: the search/evaluation split that keeps theory generation distinct from assessing explanatory-reach
- [Representational form](./definitions/representational-form.md) — defined-in: the natural-language, symbolic, and distributed-parametric axis the parametric contrast runs along
- [Codification](./definitions/codification.md) — defined-in: the natural-language-to-symbolic crossing the cost ledger names
- [Causal and proof obligations are two formal routes to assessing explanatory-reach](./formal-systems-assess-explanatory-reach-through-causal-and-proof.md) — extends: develops the formal routes and their dependence on a supplied language
- [World models assess explanatory-reach through action-conditioned prediction](./world-models-assess-explanatory-reach-through-action-conditioned.md) — contrasts: a distributed-parametric route to the same assessment
- [Warranted autonomy is bounded by oracle domain](./warranted-autonomy-is-bounded-by-oracle-domain.md) — mechanism: why validation warrants conclusions only within the domain its checks cover
- [DiscoverPhysics](../sources/discoverphysics-benchmarking-llms-out-of-the-box-scientific.ingest.md) — evidenced-by: bounds the selection claim — prediction accuracy alone cannot stand in for the quality of the explanation being selected
- [FalsifyBench](../sources/falsifybench-rule-discovery-games-full-text.ingest.md) — evidenced-by: qualifies negative-testing claims — the direction of informative tests depends on how the source hypothesis is wrong, without testing cross-game retention
- [ROME](../sources/rome-locating-and-editing-factual-associations-in-gpt.ingest.md) — evidenced-by: editing one factual association bounds the contrast with parametric updates to cases requiring an editable scope condition
- [Concept bottleneck models](../sources/concept-bottleneck-models-paper-v3.ingest.md) — evidenced-by: bounds the addressability contrast — per-inference concept correction separates access to an editable part from persistent revision
- [DreamCoder](../sources/dreamcoder-wake-sleep-full-paper.ingest.md) — evidenced-by: bounds formal reuse — library scoring supplies a formal reuse comparison whose within-domain tests leave premise-breaking shifts open
- [Towards causal representation learning](../sources/towards-causal-representation-learning.ingest.md) — evidenced-by: bounds the shift premise — reusable causal modules narrow which shifts could reward retaining a mechanism
- [Invariant prediction](../sources/causal-inference-using-invariant-prediction.ingest.md) — evidenced-by: bounds source-side invariance — stability across observed interventions constrains which source predictors merit a transfer test
- [DomainBed](../sources/in-search-of-lost-domain-generalization.ingest.md) — evidenced-by: bounds transfer claims — tuned empirical risk minimization supplies a competitive comparator for gains attributed to a special transfer method
- [Risks of invariant risk minimization](../sources/rosenfeld-risks-of-invariant-risk-minimization.ingest.md) — evidenced-by: bounds formal invariance — an invariance objective can admit predictors that diverge after a shift despite similar source penalties
- [Elmoznino et al.](../sources/in-context-learning-and-occams-razor.ingest.md) — evidenced-by: conditional predictive cost bounds what early success establishes about simplicity or reach
- [Grünwald](../sources/grunwald-mdl-tutorial.ingest.md) — evidenced-by: misspecification limits claims for the shortest-code selector when the target requires a new candidate
- [Minton](../sources/minton-utility-of-ebl-aaai88.ingest.md) — evidenced-by: qualifies operating-cost claims — recurring matching costs can reverse the operating advantage of keeping a correct rule
- [Big World Hypothesis](../sources/big-world-hypothesis.ingest.md) — evidenced-by: bounds persistent reuse — tracking supplies a resource-limited alternative when demand is temporally coherent
- [Waiting for Gödel](../sources/waiting-for-godel-self-improving-agents.ingest.md) — evidenced-by: qualifies baseline design — unequal directions to available evidence can inflate an apparent retention advantage
- [Hatchery](../sources/the-bitter-lesson-for-agent-memory.ingest.md) — evidenced-by: qualifies the reconstruction baseline — the model-specific wiki increment makes searchable reconstruction across model tiers a necessary comparator
- [AGL-SKILL](../sources/agl-skill-coding-harnesses-as-agentic-optimizers.ingest.md) — evidenced-by: qualifies shift design — a shared answer format can preserve a shortcut on held-out examples
