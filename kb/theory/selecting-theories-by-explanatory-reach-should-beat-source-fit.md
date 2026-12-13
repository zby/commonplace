---
description: "Statistical conjecture: among comparably fitting candidate theories, selecting by estimated explanatory-reach should beat final source fit on shifted transfer, and more strongly beat source prequential code length"
type: types/note.md
traits: [title-as-claim, has-external-sources, has-comparison]
tags: [learning-theory, discovery, evaluation, theory-builder, self-improving-systems]
connected: "2026-12-08"
---

# Selecting theories by explanatory-reach should beat source fit under structured shifts

The conjecture is statistical and splits into a base claim and a stronger claim.
Across a prespecified set of task families subject to structured shifts, when a
[proposal-selection improvement loop](./a-proposal-selection-loop-requires-search-evaluation-and-retention.md)
must choose among candidate theories within a prespecified final-source-fit
tolerance:

- **Base claim:** selecting the candidate with the greatest estimated
  [explanatory-reach](./first-principles-reasoning-selects-for-explanatory-reach-over.md)
  should, on average, yield better held-out transfer — or less harmful
  overgeneralization — than selecting the candidate with the strict best final
  source fit (breaking exact ties uniformly at random).
- **Stronger claim:** it should also, on average, outperform selecting the
  candidate with the shortest source prequential code length.

This conjecture isolates the evaluation step of
[selection-based learning](./definitions/selection-based-learning.md) (and of a
[theory builder](./definitions/theory-builder.md)): holding the candidate pool,
source evidence, selection budget, and downstream use fixed, does preferring
explanatory-reach pick theories that generalize better after a shift? That
question is separate from whether
[revising a retained theory takes fewer observations than reconstructing it](./revising-retained-theory-should-take-fewer-samples-than-reconstruction.md)
once a useful theory is already in hand. Removing an explicit explanatory-reach
selector need not erase a reuse benefit, and a gain from a complete pathway does
not establish that the selector contributed to it.

## Where an explanatory-reach advantage can come from

A theory has [explanatory-reach](./first-principles-reasoning-selects-for-explanatory-reach-over.md)
when it captures structure — a causal mechanism, invariant, modular
decomposition, compositional rule, or reusable program — that supports correct
conclusions beyond the observations that produced it. A **structured shift**
changes a parameter, dependency, or applicability condition of the task while
preserving a specified causal or compositional relation; both the changed
element and the preserved relation must be specified from the task design before
observing any selector.

Comparing three selectors exposes what each one can rule out:

- **Final source fit** (evaluated over all revealed source cases) cannot
  separate a case-by-case lookup table, a compact source-domain shortcut, and a
  causal mechanism when all three fit the source observations.
- **Source prequential code length** sums the bit cost of predicting each
  fresh reserved source case from the cases revealed before it. It already
  penalizes a lookup table, which has no entry for any fresh reserved case, and
  rewards candidates that support accurate predictions early. As Elmoznino and
  colleagues note, prequential code length "conditions on the choice of a learner"
  ([Elmoznino et al.](../sources/in-context-learning-and-occams-razor.ingest.md), verbatim),
  so a shared pretrained model can make a task family cheap without exposing
  how much prior structure sits in its weights.
- **Estimated explanatory-reach** must therefore earn its stronger claim in the
  narrower contest between compact shortcuts and mechanisms that predict fresh
  source cases equally well.

Consider a release exporter that, in a given source history, reads no
documentation files during the source trials. "Documentation files are safe" can
earn as short a source prequential code as "check any file the exporter reads."
A shift that adds an included documentation snippet separates their predictions.
Better held-out transfer from explanatory-reach selection on such shifts would
show what mechanism judgment adds beyond both final fit and early predictive
success.

That advantage cannot arise from passive observational source fit alone,
[since causal layer and claim modality restrict which tests bear](./causal-layer-and-claim-modality-jointly-determine-which-tests-bear.md):
observationally equivalent causal rivals assign the same likelihood to passive
source data, [as competing causal theories demonstrate](./competing-causal-theories-can-guide-distinguishing-experiments.md).
Any real gain for an explanatory-reach selector over final fit or prequential
coding must draw on multi-environment or interventional source evidence,
process or mechanism cues, or domain assumptions about which structure survives
the shift.

How an evaluator actually performs that judgment depends on representational
form, [because assessing explanatory-reach requires form-matched tests of mechanism](./assessing-explanatory-reach-requires-form-matched-tests-of-mechanism.md).
Symbolic systems can check formal invariance or proof obligations, whereas
natural-language evaluators rely on semantic judgment whose underlying mechanism
remains unexplained. An LLM selector must specifically avoid two known failure
modes: judging answer agreement rather than reasoning validity
([reasoning production is not reasoning evaluation](./reasoning-production-is-not-reasoning-evaluation.md)),
and mistaking fluent post-hoc prose for genuine explanatory-reach
([ad hoc explanation can be rational when error is cheap and local](./ad-hoc-explanation-can-be-rational-when-error-is-cheap-and-local.md)).

## What adjacent benchmarks and negative results bound

Two LLM benchmarks measure adjacent behaviors without testing cross-shift
theory selection:

- [DiscoverPhysics](../sources/discoverphysics-benchmarking-llms-out-of-the-box-scientific.ingest.md)
  places agents in simulated worlds with altered physics, has them propose
  experiments and observe trajectory data, and collects both a natural-language
  explanation and a Python implementation. Its abstract-level capture reports
  that "Strong predictive accuracy doesn't guarantee quality conceptual explanations"
  ([DiscoverPhysics, Findings](../sources/discoverphysics-benchmarking-llms-out-of-the-box-scientific.ingest.md), verbatim).
  Because the capture is abstract-only, it does not reveal how explanation
  quality was scored or quantify the dissociation.
- [FalsifyBench](../sources/falsifybench-rule-discovery-games-full-text.ingest.md)
  drew its opening WordNet examples from a category nested inside the hidden
  rule, so "players typically began with a hypothesis that was more specific than the true rule"
  ([FalsifyBench](../sources/falsifybench-rule-discovery-games-full-text.ingest.md), verbatim).
  Across models, positive testing correlated negatively with success (Spearman
  ρ = −0.779), while the paper's appendix notes that for overly broad hypotheses
  "testing within H is the only way to a falsification"
  ([FalsifyBench, Appendix](../sources/falsifybench-rule-discovery-games-full-text.ingest.md), verbatim).
  Each model served as its own stateless oracle, and strategies were observed
  within games rather than assigned experimentally.

Neither benchmark tests choosing among competing candidate theories for
transfer across a controlled shift.

Formal and empirical transfer results also bound every selector in the
comparison:

- **Invariance and domain-generalization bounds:** cross-environment stability
  can constrain causal predictors — "we collect all models that do show invariance in their predictive accuracy across settings and interventions. The causal model will be a member of this set of models with high probability"
  ([Peters, Bühlmann, and Meinshausen 2016, abstract](../sources/causal-inference-using-invariant-prediction.ingest.md), verbatim).
  Yet formalizing an invariance objective does not by itself earn shift
  transfer, as the DomainBed and invariant-risk-minimization limits in
  [causal and proof obligations](./formal-systems-assess-explanatory-reach-through-causal-and-proof.md)
  and [the Bitter Lesson comparison](./bitter-lesson-selects-against-unearned-reach-not-against-structure.md)
  establish; prospective pre-shift estimation of explanatory-reach remains an
  open problem.
- **Prequential and MDL limits:** on Mastermind, "SGD performs better in large-data regimes"
  ([Elmoznino et al.](../sources/in-context-learning-and-occams-razor.ingest.md), verbatim),
  and on a novel variant GPT-4 "performs far worse than small ICL models trained on a distribution of Mastermind tasks (blue) and a naive baseline that predicts the marginal class distribution over the context"
  ([Elmoznino et al.](../sources/in-context-learning-and-occams-razor.ingest.md), verbatim).
  More broadly, when every candidate in the pool is misspecified, Grünwald
  observes that "both MDL and Bayesian inference may sometimes do a bad job in finding the ‘best’ approximation within this class of not-so-good hypotheses"
  ([Grünwald](../sources/grunwald-mdl-tutorial.ingest.md), verbatim).
  Evaluation cannot select a mechanism that search never proposed,
  [since search and evaluation are distinct bottlenecks](./a-proposal-selection-loop-requires-search-evaluation-and-retention.md).
- **Prior-relative simplicity proxies:** in a finite declarative language under
  a uniform task prior, Bennett argues that "compression is neither necessary nor sufficient to maximise performance (measured in terms of the probability of a hypothesis generalising)"
  ([Bennett](../sources/optimal-choice-of-hypothesis-is-the-weakest-not-the-shortest.ingest.md), verbatim),
  and proves that "if tasks are uniformly distributed, then there is no choice of proxy that performs at least as well as weakness maximisation in all tasks while performing strictly better in at least one"
  ([Bennett](../sources/optimal-choice-of-hypothesis-is-the-weakest-not-the-shortest.ingest.md), verbatim).
  This bounds shortest-code selection as relative to a task prior and
  representational language, and identifies extension-size weakness as a
  candidate fourth selector arm wherever extension size is computable.

## What would test the conjecture

Give every selector the same candidate theories, source evidence, and selection
budget. Measure final source fit over all source cases once revealed, including
reserved cases. Among candidates within a prespecified final-source-fit
tolerance, compare three selectors: strict best final source fit (breaking
exact ties uniformly at random), shortest source prequential code length, and
greatest estimated explanatory-reach. Hold downstream application and revision
fixed, and withhold all target outcomes until selection is complete.

For the prequential-coding selector, construct candidates from an initial
source sample and reserve fresh source cases in a common order. Use one fixed
procedure across all candidates to turn a candidate and the cases revealed so
far into a probability for the next outcome, fitting any calibration on
separate source cases and freezing it before scoring. Record each probability
before revealing the outcome, then allow the same update opportunities for each
predictor. Because code lengths depend on the shared base learner and unit
vocabulary ([comparing explanation lengths requires fixing the unit vocabulary](./comparing-explanation-lengths-requires-fixing-the-unit-vocabulary.md)),
hold both fixed across candidates. If predictors ignore new observations, the
score reduces to held-out fit on the reserved cases and says nothing about
adaptation speed.

Record which candidate each selector actually chooses. Ranking disagreement is
insufficient, [because a selector changes outcomes only when it changes which candidate is retained](./weakly-discriminated-qualities-tend-to-be-underselected.md);
trials where selectors make identical choices leave their relative merits
unresolved, and any observed effect remains indexed to the fixed candidate
pool, shift family, and downstream revision procedure
([an experiment identifies only the contrast it actually runs](./an-experiment-identifies-only-the-contrast-it-actually-runs.md)).

Break shared task-format cues explicitly when constructing target shifts. On
LiveMath, "most runs answer a subset of the test set from the answer selection structure alone"
([AGL-SKILL](../sources/agl-skill-coding-harnesses-as-agentic-optimizers.ingest.md), verbatim),
showing that holding out fresh cases in the same format can preserve a shortcut
([learning inside a fixed decomposition inherits its mistakes](./learning-inside-a-fixed-decomposition-inherits-its-mistakes.md)).
Vary answer format independently of the underlying problem, and test controlled
shifts spanning surface changes preserving mechanism, modular interventions,
invalidated applicability conditions, complete invalidation (where every source
candidate is misspecified), and deceptive correlations that held across every
source observation.

Before testing, fix the task-family weights, held-out transfer score,
overgeneralization and collateral-damage metrics, and candidate-generation
protocol. Compare paired outcomes within task families and average across
families using those weights:

- **Base claim refuter:** a reproducible zero or reversed weighted transfer
  gain over best final source fit (with uniform-random tie-breaking) across
  repeated task and candidate sets counts against the base conjecture in that
  population.
- **Stronger claim refuter:** a reproducible zero or reversed weighted transfer
  gain over shortest source prequential code length counts against the
  stronger claim that explicit mechanism judgment adds transfer value beyond
  early predictive success.

## Scope

- This note isolates candidate selection with a fixed candidate pool and fixed
  downstream use; it does not test whether reusing and revising a supplied
  theory beats reconstruction, which belongs to
  [revising a retained theory versus reconstruction](./revising-retained-theory-should-take-fewer-samples-than-reconstruction.md),
  nor whether search produces a viable candidate in the first place.
- Explanatory-reach selection is priced for reusable theories whose errors
  propagate across shifts and downstream cases; for cheap, local, disposable
  probes, [ad hoc explanation can remain rational](./ad-hoc-explanation-can-be-rational-when-error-is-cheap-and-local.md).
- Better transfer on held-out shifts does not establish lower total cost once
  selector computation, validation, and candidate-generation costs are counted.
- None of the cited external studies directly tests selecting among competing
  candidate theories for cross-shift transfer; they bound parts of the
  comparison rather than corroborating either conjecture.

## Open Questions

- How often the three selectors choose different candidates when final source
  fit, source prequential code length, and estimated explanatory-reach
  disagree, and how much the shared downstream revision procedure changes the
  transfer gap.
- Whether a theory's explanatory-reach can be estimated reliably from its
  addressable form before a shift tests it, or whether legibility supplies only
  a handle on reach established some other way.
- Whether checking a candidate's explanatory-reach against an informally
  specified shift is target-data-free, or quietly consumes observations the
  pathway aims to save.
- Under which conditions LLM evaluators rank natural-language theories by
  explanatory-reach reliably enough to improve held-out transfer beyond both
  final source fit and source prequential code length, and what mechanism
  accounts for that capability.

---

Relevant Notes:

- [Under structured shifts, revising a theory should take fewer observations than reconstructing it](./revising-retained-theory-should-take-fewer-samples-than-reconstruction.md) — extends: the companion reuse-and-revision conjecture that this note's selection step is separated from
- [First-principles reasoning selects for explanatory-reach over adaptive fit](./first-principles-reasoning-selects-for-explanatory-reach-over.md) — grounds: defines explanatory-reach and the four-part negative test for prose explanations
- [Assessing explanatory-reach requires form-matched tests of mechanism](./assessing-explanatory-reach-requires-form-matched-tests-of-mechanism.md) — grounds: maps how symbolic, parametric, and natural-language forms test mechanism, and leaves the prose-judgment mechanism open
- [A proposal-selection improvement loop requires search, evaluation, and operative retention](./a-proposal-selection-loop-requires-search-evaluation-and-retention.md) — grounds: separates candidate search from the evaluation step isolated here
- [Causal layer and claim modality jointly determine which tests bear](./causal-layer-and-claim-modality-jointly-determine-which-tests-bear.md) — grounds: explains why passive observational fit alone cannot separate observationally equivalent interventional rivals
- [Competing causal theories can guide distinguishing experiments](./competing-causal-theories-can-guide-distinguishing-experiments.md) — grounds: shows why observationally equivalent causal rivals tie on passive likelihood and data-encoding cost
- [Weakly discriminated qualities tend to be underselected](./weakly-discriminated-qualities-tend-to-be-underselected.md) — grounds: requires selectors to change retained choices and downstream outcomes, not merely rank differently
- [Comparing explanation lengths requires fixing the unit vocabulary first](./comparing-explanation-lengths-requires-fixing-the-unit-vocabulary.md) — grounds: establishes that lookup-table vs. compressed-code comparisons depend on fixing the learner and unit vocabulary
- [An experiment identifies only the contrast it actually runs](./an-experiment-identifies-only-the-contrast-it-actually-runs.md) — grounds: bounds causal attribution to the selector rule actually varied at fixed candidate pool and shift family
- [Reasoning production is not reasoning evaluation](./reasoning-production-is-not-reasoning-evaluation.md) — contrasts: identifies answer-agreement bias as a concrete failure mode for LLM evaluators
- [Ad hoc explanation can be rational when error is cheap and local](./ad-hoc-explanation-can-be-rational-when-error-is-cheap-and-local.md) — contrasts: bounds where paying for explanatory-reach selection is warranted and notes fluent prose mimics explanatory-reach
- [Causal and proof obligations are two formal routes to assessing explanatory-reach](./formal-systems-assess-explanatory-reach-through-causal-and-proof.md) — extends: supplies the formal invariance and IRM bounds
- [The bitter lesson selects against unearned reach, not against structure](./bitter-lesson-selects-against-unearned-reach-not-against-structure.md) — extends: keeps prospective pre-shift estimation of explanatory-reach open and houses the DomainBed comparison
- [Learning inside a fixed decomposition inherits its mistakes](./learning-inside-a-fixed-decomposition-inherits-its-mistakes.md) — grounds: explains why format-preserving held-out splits can leave shortcuts undetected
- [Learned world models can assess explanatory-reach through action-conditioned prediction](./world-models-assess-explanatory-reach-through-action-conditioned.md) — extends: supplies the distributed-parametric route for estimating explanatory-reach (applicable as a selector only when shift tests use source-side environments rather than withheld target outcomes)
- [Use tests a decomposition locally; retained rationale is what makes transfer testable](./use-tests-a-decomposition-locally-rationale-makes-transfer-testable.md) — extends: worked fit-tied case (Parnas KWIC) whose claim about retained rationale bears on whether explanatory-reach can be estimated before a shift
- [Known-target discovery benchmarks show reachability, not discovery closure](./known-target-discovery-benchmarks-show-reachability-not-discovery.md) — extends: identifies prospective candidate selection as what known-target reachability benchmarks leave untested
- [Systematic prompt variation serves verification and diagnosis, not explanatory-reach testing](./systematic-prompt-variation-serves-verification-and-diagnosis-not.md) — contrasts: separates surface variation probing interpreter brittleness from premise or mechanism variation probing explanatory-reach
- [Compounding is tested in later improvement, not by the accepting metric](./compounding-is-tested-in-later-improvement-not-by-the-accepting-metric.md) — grounds: states the general rule that the accepting metric cannot evidence downstream benefit, matching scoring selectors on held-out shift transfer rather than source fit
- [Selection-based learning needs only a local comparison](./selection-based-learning-needs-only-a-local-comparison.md) — grounds: justifies framing each selector as a local comparison among fixed candidates rather than a global value function
- [A borrowed pattern transfers only as far as source and target share a mechanism](./borrowed-patterns-transfer-only-over-shared-mechanism.md) — grounds: explains why transfer warrant extends only across the shared-mechanism layer preserved by a structured shift
- [DiscoverPhysics](../sources/discoverphysics-benchmarking-llms-out-of-the-box-scientific.ingest.md) — evidenced-by: bounds the selection claim — abstract-level report that predictive accuracy alone does not guarantee conceptual explanation quality
- [FalsifyBench](../sources/falsifybench-rule-discovery-games-full-text.ingest.md) — evidenced-by: qualifies negative-testing claims — informative test direction depends on whether the hypothesis is narrower or broader than the rule, without testing cross-shift selection
- [Invariant prediction](../sources/causal-inference-using-invariant-prediction.ingest.md) — evidenced-by: bounds source-side invariance — stability across observed interventions constrains which predictors merit a transfer test
- [Elmoznino et al.](../sources/in-context-learning-and-occams-razor.ingest.md) — evidenced-by: bounds prequential selection — conditional code length depends on the shared learner and fails to guarantee novel-task transfer on Mastermind
- [Grünwald](../sources/grunwald-mdl-tutorial.ingest.md) — evidenced-by: limits shortest-code selection — MDL and Bayesian inference can misrank candidates when every candidate in the pool is misspecified
- [AGL-SKILL](../sources/agl-skill-coding-harnesses-as-agentic-optimizers.ingest.md) — evidenced-by: qualifies shift design — a shared multiple-choice format can preserve a shortcut on held-out examples
- [The Optimal Choice of Hypothesis Is the Weakest, Not the Shortest (Bennett)](../sources/optimal-choice-of-hypothesis-is-the-weakest-not-the-shortest.ingest.md) — evidenced-by: bounds the stronger claim — constructs a uniform-prior, fixed-language setting where extension-size weakness beats compression, showing shortest-code selection is prior-relative and suggesting a fourth selector arm
