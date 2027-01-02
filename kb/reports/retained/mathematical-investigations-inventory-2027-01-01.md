# Mathematical investigations in Commonplace: inventory and guidance, 2027-01-01

> **Status:** Dated observation, recorded 2027-01-01 against commit `999af81bb` plus the uncommitted working tree. It inventories the attempts to develop mathematical theory in Commonplace and states what the record suggests about when to start such work and how to run it. It is not a theory note and adopts no rule. The operator expects the usefulness of mathematics to differ by application field; this record is compatible with that expectation and too small to test it. Make a new observation when more cases exist; do not revise this one.

## Result

**The mathematics that was used was small, exact and attached to a claim or decision that already existed.** Each used result changed a verdict or bounded an argument: a threshold, an impossibility, a counterexample, an undetermined ordering, a normal form with stated preconditions, or a correction to a prose claim. Each fits in a few lines, uses classical tools and carries one finite worked case. This is a pattern among the used results, not a condition that guarantees use: some small, exact results were deleted, and some entered the library and are still unused.

**Mathematics produced shallow or withdrawn material in four recurring situations:**

1. A symbol stood for a quantity with no unit and no way to measure it.
2. A formalism was imported or catalogued before any local question needed it.
3. A theorem was stated as a universal and fell to an elementary counterexample.
4. A correct derivation rested on premises chosen to make the derivation possible.

Much of the value was negative: the mathematics removed an overclaim that the prose already made. No case was found in which the project fitted a cost or optimisation model with several parameters to measured inputs and used its numerical output to decide. The decisions that did use measured numbers used an accounting identity or a budget ceiling. The cost models are retained for the conditions they state, not for estimates.

**This pattern partly reflects how Commonplace selects, not only what mathematics can do.** The framework-decoration gate, the "never invent precision" rule and operator cuts remove large, unmeasured formalisms, and few measurement pipelines have run. Small negative results are what such filters let through. The record does not show that larger quantitative models would fail once workflows supply measurements.

## Method and limits

**Terms.** *In the library* means the result is in `kb/theory/` or `kb/notes/` now. *Used* means another artifact's inference, a procedure or a decision depends on the result. An inbound link alone is not use. Results that entered the library in the last six weeks may be unused only because they are recent; rows give dates where that matters.

**Inclusion.** A case is included when it states or attempts an explicit formula, formal model, bound or proof. Empirical studies are included only where a formula shaped the design or the reading. Studies that only report counts are excluded, among them the paired rule study in `kb/work/silent-question-shift/`, the position-bias study in `kb/work/replaying-operator-rulings/` and the calibration in `kb/work/higher-order-check-evaluation/`.

**Search.** Claude Opus sub-agents (Claude Code alias `opus`) searched in two rounds. Four searched for the commissioning session: workshops named a–h, workshops named i–z, the current library, and Git history including deleted files. Three more searched for the writer of this report. The searches were pattern-based. They scored 7,072 deleted Markdown paths and read the highest-scoring ones, and they did not read all 513 theory files. Mathematical arguments written entirely in prose can be missing.

**Checks.** Claude Fable 5.2 (`claude-fable-5-2`) wrote the report. All 95 commit identifiers cited were checked with `git log -1`: each exists and its subject fits the row. Quoted words were checked against the linked file or the commit message; where a quotation is from a commit message or a review result, the row says so. Proofs in the workshops were not independently rechecked, except where stated.

**Review.** Two models commented on the draft through `commonplace-sub-worker`: Fable (`claude-fable-5-2`, run `23c8e39ed9884ccab121dae397a49be0`) and Neon (`gemini-4-neon-high`, run `c5f127103bbd48699b854bda5002dc2b`). Neither had a shell, so they checked quotations, classifications, inference and arithmetic against files, not commits. A first Neon run returned no answer because it was asked for Git commands. Their findings led to the selection-effect statement above, the split between *in the library* and *used*, corrections to about a dozen rows, six added rows, the replacement of a field-by-field forecast with two conditions, and the rewritten first open item. Classifications of depth and usefulness remain LLM judgments. The operator has not reviewed them.

Workshop paths below may later be removed. Use the cited commit with `git show <sha>:<path>` to recover the text.

## Inventory

Cases are grouped by application field for navigation. The groups hold between two and nine cases each, so they support no verdict per field.

### Cost comparisons

| Case | Mathematical object | Outcome | Evidence |
|---|---|---|---|
| [Training break-even](../../theory/with-intermediate-setup-and-per-use-costs-training-wins-only-at.md) | Cost `F + n·c` for note, weights and program; training is uniquely cheapest only between two break-even use counts | In the library and used as an inline premise of the [research program article](../../articles/research-program.md). Consequence the prose lacked: a cheaper program can remove training's whole range while training gets no dearer. The note reports no measured costs. | `7cae77ebe`, `28109c237`, `6823ffe1d`, `ff0887cb4` |
| [Carrying cost of a lesson in weights](../../work/economics-of-learning-outside-weights/what-does-a-lesson-in-the-weights-cost.md) | Cost estimate from literature figures | Not promoted. It showed the workshop's own argument "overstated it for facts" and gave two thresholds: training repays after about three times the number of exposures, and a limit on the tokens read between uses. The estimate for concepts stalled on a concept size unknown within "about four orders of magnitude". The literature figures are unverified. | `a6596cbaf` |
| [Zero failures](../../theory/aiming-for-zero-failures-ignores-what-caution-costs-us.md) and the [rollouts rule](../../work/targeted-rollouts/pruning.md) | Try an idea when its chance of success exceeds `C ÷ V` | In the library. Consequence: a stricter early check can do worse than a lenient one. The workshop says "The numbers are invented." | `e9fc2f486`, `6b36ce6d3` |
| [Opposed recompute factors](../../theory/opposed-recompute-factors-do-not-decide-documentation-segmentation.md) | Value ≈ saving × recurrence − maintenance, compared across two audiences | In the library as a negative result: when the two factors point in opposite directions across audiences, the ordering of their cache values is undetermined without magnitudes. It replaced a note that argued from one factor. | `59bb9fdc3`, `a6f7dd145` |
| [Heaviest fork](../../theory/feasibility-is-the-heaviest-forks-net-load.md) | Feasibility is a maximum over forks; total cost is a sum | In the library with almost no notation, and used: lowering the sum can worsen feasibility. Linked from ADR 025 and the `evaluate-scenarios` skill. | `1fa27046e`, `7dcf77370` |
| Review attention price | Regression `α·artifacts + β·bytes` with 252–360 planned jobs | Abandoned before estimation. Bounding each note at five unquoted sources removed the need for the model. | `aee96347f`, `2d29938fa`, `6d16461d5` |
| [Controller cost against Russell and Wefald](../../work/open-ended-work-economics/reconciliation.md) | Net-value rule applied to seven recorded comparisons | Null on the record: cost entered three of seven comparisons "and reversed none", and the rule needs numerical utilities the KB does not have. The structure transferred: a changed-decision credit rule and an exchange-rate sweep went into the [controller-evaluation note](../../theory/a-search-controller-is-tested-by-what-it-brings-to-stronger-evaluation.md). | `ce525d70b` |
| [Selective-evaluation model](../../work/explanatory-theories-deployment-time-learning/selective-evaluation-model.md) | Impact projection `I_tau(S, Omega, Delta)`; acquire evidence when expected loss exceeds cost | Notation with nothing derived; the file says it provides no validated policy. Its useful content is a prose split of why a check was not run. | `957cbfc64` |
| Unitless sums and products | "binding + reconstruction", "signal strength × independence", cross-case leverage, "link quality" | Shallow. A [framework-decoration](../../instructions/review-gates/complexity/framework-decoration.md) review result of 2026-12-24 warned on one: the saving is "stated as an equation, but cross-case leverage has no unit or measure". "Signal strength × independence" is still in the above-chance oracle note below. | `db995fabf`, `846f5e399` |

### Measurement

| Case | Mathematical object | Outcome | Evidence |
|---|---|---|---|
| Gate catch rates | catch rate = incidence × recall | Used. The identity showed that observed rates could not separate the factors and dictated a seeded-violation experiment: 30 of 30 valid seeds caught. Low production catch rates then read as low incidence. One reviewer class, small sample. | `b6e68f404`, `af7333dc6`, `9613b25a0` |
| [Description length](../../work/description-length-optimization/assay-1-report.md) | Pointer-token budget plus a retrieval assay, 44 trials per allowance | Used. The operator adopted 250 characters as a soft warning. Budget arithmetic decided it: 300 characters exceeded the 8,000-token pointer budget at 80 results. Retrieval barely differed across allowances, and the record calls the evidence "not yet a statistically decisive global threshold". | `fe1cf1ef7` |
| [Addressability grain](../../theory/addressability-grain-sets-a-matched-selective-read-floor.md) | One matched comparison, 3,657 against 1,530 bytes | In the library after "decides" was narrowed to a one-unit floor. One pair, not a statistic. | `599cdbb61`, `a6f7dd145` |
| [Weakly discriminated qualities](../../theory/weakly-discriminated-qualities-tend-to-be-underselected.md) | Signed concordance and a normalised enrichment `(a − p)/(1 − p)` with a paired protocol | In the library with a specified measurement that has not been run. | `9c7563bf7` (relocation; origin not traced) |

### Reliability and error correction

| Case | Mathematical object | Outcome | Evidence |
|---|---|---|---|
| [Above-chance oracles](../../theory/error-correction-works-above-chance-oracles-with-decorrelated-checks.md) | Amplification needs TPR > FPR; repetitions scale as `1/(TPR−FPR)²` | In the library since the first commit and widely linked. It overturns a natural belief: an always-accept checker with 90% accuracy cannot be amplified. A design proposal for calibrating gates rests on the criterion; no instruction states it. The citing notes read use the criterion, not the scaling law. See the first open item. | `195822b05` |
| [Monotone thresholds](../../theory/thresholding-monotone-transforms-does-not-add-an-independent-check.md) | Conjunctive lower-bound gates on fixed nondecreasing transforms of one probability collapse to one cutoff | Correct; in the library since 2026-10-24 and unused: no theory note links it. | `4b8630719` |
| Long-chain reliability sketch | Unverified success decays as `exp(−εL)` | The independent-error proposition stands. Its caveat that correlation worsens decay was corrected: a perfectly shared failure keeps success at `1 − ε`. | `3da51c57b`, `24611d228` |
| [Enforcement without recovery](../../theory/enforcement-without-structured-recovery-is-incomplete.md) | Imported drift bound `D* = α/γ` | The formula is decoration inside a note otherwise kept: neither parameter is measured and the source model's assumptions are not checked against hooks. Still in the library. | `02d109400` |

### Causality and testing

| Case | Mathematical object | Outcome | Evidence |
|---|---|---|---|
| [Competing causal theories](../../theory/competing-causal-theories-can-guide-distinguishing-experiments.md) | Two structural models with identical observational distributions; `do(X=1)` gives 0.9 against 0.5 | In the library and used as a premise of the explanatory-reach selection note. An existence proof that passive data cannot separate the rivals. | `e0e402df9` |
| [Causal layer and modality](../../theory/causal-layer-and-claim-modality-jointly-determine-which-tests-bear.md) | Bounds `P(x,y) ≤ P(y\|do x) ≤ P(x,y) + 1 − P(x)` | In the library. The bounds contradict the draft's claim that lower-layer evidence cannot bear at all, and the claim was narrowed. No numerical application of the bounds was found. | `6ba352640` |

### Orchestration and program structure

| Case | Mathematical object | Outcome | Evidence |
|---|---|---|---|
| [Select/call lemma](../../theory/any-symbolic-program-with-llm-calls-is-a-select-call-program.md) | Mechanical conversion of a symbolic program with LLM calls into a select/call loop | In the library and used; a later replay-recovery note derives from it. A standard normal-form result whose value is the list of what the conversion does not preserve. Its first, universal form fell to a concrete case: the single-call loop serialises an independent parallel batch. | `dd1d4afd2`, `ecbdf6675`, `519b8d0aa`, `f4f455bd1` |
| [Bounded-context model](../../theory/bounded-context-orchestration-model.md) | Loop over state `K` with prompt bound `‖P‖ ≤ M`, framed as optimisation | The loop survived. The scalar bound was deleted in August 2026; the [run record](../../work/popperian-maintenance-episode/adr-066-test-runs.md) says "the repair for a pseudo-formalism is deletion rather than declaration". Retracting the universal claim required reconciling 26 citing artifacts, 21 of which carried the retired notation or the wording that went with it ([log](../../log.md)). | `0d727d7c8`, `faff75ab9`, `ecbdf6675`, `b3ffb3242` |
| Summary pigeonhole | A `b`-bit summary cannot serve queries with more than `2^b` answer profiles | The clearest success. The argument reached the library as one concrete case in [a worked reply](../../notes/can-an-agent-read-an-archive-larger-than-its-context-window.md): two mappers, 100 claims, 100 bits each even with perfect interpretation. It replaced scan arithmetic there. The general statement stays in the [workshop](../../work/agent-complexity-theory/README.md), which links the worked reply. | `9d7e5d957`, `063eec396` |
| Adaptive-chain theorem sketch | `Ω(L)` rounds independent of fan-out width | False as stated; it stood in the workshop from 2026-04-01 to 2026-08-04 until a ChatGPT review supplied by the maintainer. Workshops are outside gate sweeps. None of the policies that review proposed was found in the library five months later. | `3da51c57b`, `24611d228`, [review](../../work/agent-complexity-theory/architectural-decision-theorems-review.md) |
| [Opaque retrieval bound](../../work/agent-complexity-theory/exact-retrieval-over-semantically-opaque-items-requires-linear.md) | `Ω(N)` inspections when items carry no retrieval signal | Kept only as a boundary lemma. The review notes that the opacity assumption removes every useful signal, so the premise carries the conclusion. | `3da51c57b`, `24611d228` |
| Archive-readability toy model | `⌈N·p/M⌉` pointer calls | Idle. It assumes perfect compression, "the whole game. We will relax it later." No relaxation was found. | `6dff1ebe7`, `588fcaa54` |
| [Generate and verify](../../theory/generate-and-test-reaches-any-finite-configuration.md) | Enumeration with a sound checker reaches any finite target | In the library and used by the manifold-argument note. Rewritten the day after it was added to claim only the classical lemma. It moves objections from reachability to cost. | `d436752b3`, `12abe0f64`, `e63eb60d9` |
| Derived operators; two context boundaries | Desugaring operators; per-form size limits | Both deleted. The second, by its retirement commit message, "has no general content: stated generally, its claim is … arithmetic". | `dd1d4afd2`, `278b35ae5` |
| [Formalism catalogue](../../theory/cost-sensitive-formalisms-for-tentative-theory-search.md) | Survey of search and budget formalisms | In the library and idle since 2026-09-02: no theory note links it and no formalism was chosen. | `6850f42f1` |

### Search, repair and composition

| Case | Mathematical object | Outcome | Evidence |
|---|---|---|---|
| [Decomposition and search](../../work/decomposition-and-search/README.md) | Exact finite examples, for example a repair exists iff the reopened settings hit every conflict | The 13 worked examples were kept and none was promoted as a note. Operator direction: the analysis "mostly repeats results from the 1950s and 1960s". The framework draft was deleted "because no example used its notation" ([examples index](../../work/decomposition-and-search/examples/README.md)). The workshop did land two definitions and one counterexample, in the next row. The next step is measurement. | `d1b71d3f5`, `c8dbbf367` |
| [Local comparison without a score](../../theory/generate-and-test-learning-needs-only-a-local-comparison.md) | Three options, one incomparable with the other two: no scalar score reproduces the judgments | In the library and used by the selection-based-learning definition. A short impossibility by example. | `f173a04f4` |
| [Invariants under composition](../../work/invariants-under-composition/rounds.md) | Affine map `x' = 0.9x + u` that converges yet leaves its interval | One counterexample kept. Small-gain and chaos theory stay parked: "None currently changes a KB check beyond the simpler interval example". | `107bc063b`, `e2cfafb98` |
| One-hour theory trial | Counting bounds on constructed scenarios | Mostly dropped. Operator review: "mathematically neat, but rests on a contrived workflow". One contribution landed as a note because it collided with an existing universal claim; a second was folded into an open question on valuing notes. | `3a6ee35d8`, `7de88ad4b`, [record](../../work/findings-and-theory/contrived-examples-and-avoidable-bundling.md) |
| Executable rule bound (uncommitted) | If only the top 25 scores can change and five classes win, an item ranked 31st or lower cannot be rescued | In a new [theory note](../../theory/an-executable-rule-can-exclude-a-repair-before-a-trial.md). An impossibility before any trial, for every possible reranker. | working tree |

### Preference and improvement

| Case | Mathematical object | Outcome | Evidence |
|---|---|---|---|
| [Necessary preference](../../theory/necessary-preference-can-guide-improvement-without-a-global-measure.md) | A change improves when every compatible measure scores it at least as high and one scores it strictly higher; 90 gains against 10 losses wins while the plausible loss-to-gain ratio stays at most 9 | In the library since 2026-11-21 and used in theory: it rejected the "some measure favours it" definition, under which a step and its reversal both improve, and the selection-based-learning definition cites it. It was then presented as one method under [on-balance judgment](../../theory/on-balance-judgment-with-an-llm.md), not the definition. No instruction or ADR uses it. | `871d49fc6`, `6c91db3e4`, `318458e48`, `785ffc64a` |
| [Dominance cone](../../theory/a-dominance-cone-can-allow-some-offsets-but-not-others.md) and veto | Textbook constructions with worked examples | Correct; in the library since 2026-11-24 and unused in any recorded comparison. | `3e2c56910` |

### Information measures, opacity and explanation

| Case | Mathematical object | Outcome | Evidence |
|---|---|---|---|
| Near-decomposability as the measure of opacity | Simon's result and description length as inspection cost | Failed as a measure; the KB "lacked both that measured quantity and the theorem". It left a [rule for borrowed terms](../../theory/a-borrowed-terms-built-in-hedge-belongs-in-claim-conditions.md), an analytic budget lemma separated from an empirical conjecture, and a two-line counterexample. | `3b7719bda`, `874bacc1b`, `cf09ecb3c`, `7bd14ece7` |
| [Explanation lengths](../../theory/comparing-explanation-lengths-requires-fixing-the-unit-vocabulary.md) | Lengths in different vocabularies need a common code | In the library as a prohibition. "Commonplace computes neither description length nor search-and-verification cost." | `cf09ecb3c`, `7b0b11bc1` |
| Epiplexity | Information measure for a bounded observer | Removed from theory, kept as a [teaching example](../../notes/epiplexity-by-example-what-entropy-and-complexity-miss.md). The proposed measurement was deleted. | `99d3daad8`, `5f31dae29`, `10209003d` |
| Activation probability | Product of three conditional probabilities | Deleted as pseudo-formalism in the commit that created the gate. The stages survive as prose. | `0fb6abb05` |
| [Argmax over plausibility](../../theory/llm-generation-relaxes-goals-where-human-writing-stalls.md) | Generation described as an argmax with no score function | Demoted to a reader-side model and now labelled a hypothesis. Still in the library. | `b60fa13ae` |
| Compression and explanation | Symmetry of mutual information, code lengths | Sharpened distinctions; no measure of explanatory reach derived. | `60ad937ab`, `38ba8e607` |
| [Minimum viable vocabulary](../../theory/minimum-viable-vocabulary-is-the-naming-set-that-most-reduces.md) | Vocabulary choice called "an optimization problem" | Prose framing only. The note names a candidate measure and computes nothing. | `32b7a8871` |

### Semantics, definitions of learning and universality

| Case | Mathematical object | Outcome | Evidence |
|---|---|---|---|
| Reachability as closure | Reachable states as closure of a seed under a transition relation | Corrected, restarted, superseded, withdrawn. Its content moved to a later supplement stated for any theory builder. | `88778a22b`, `5715b95e1`, `ee39e9909`, `6fa028395`, `c0f4223af` |
| Closed-factory transition and domain-extensible factory | A five-step derivation; `∀f∈F, ∃d∈L: C(d) ≃ f` and a 7-tuple | Retired as tautological and premature; 31 files changed. The criterion had been conceded to collapse toward Turing universality. | `30f569e06`, `8d2f28a55`, `b8c9448c3`, `79bc01e55` |
| Bound-variable criterion | A theory may name a choice only under ∀ or ∃ | Replaced after one day: "literal quantifiers are neither necessary nor sufficient". | `cfe0e5f9a`, `a6f7dd145` |
| Probabilistic-program mixture | `D(Output\|Spec,Input) ≈ Σ Pr[Program\|Spec]·D(Output\|Program,Input)` | Removed. The notation had conflated underspecification with indeterminism. | `4dae56542`, `29db8c0ee` |
| [Self-revision boundary map](../../work/self-revision-design-space/boundary-map.md) | Indexed revision claims, ten coverage relations, a closure `Cl(Δ)` and migration records | Kept backstage in the workshop by operator constraint on the day it was added: the account must stand in plain language. The insights came from case tests and survive in prose. | `4e0cdf744` |
| Institution theory import | Signatures, sentences, models, satisfaction | The import produced no construction. Checking theorem hypotheses did pay: two library paragraphs that grouped Tarski, Gödel and halting results were narrowed. | `4b7fddda7`, `37275680d` |
| Formal-semantics criterion | Reductions showing any implemented consumer has a formal account | A used negative result. By its commit message, "formalizability cannot separate symbolic from natural-language content". It eliminated the candidate definitions. | `c12bbaa0a`, `81834e775`, `d03815247` |
| Ideal interpreter; universal theory manipulator; system-space framework | Partial function to correct readings; Gödel-machine limit case; commuting square | Kept out of the library or deleted. The interpreter, by its commit message, "has no functional definition yet: no stated domain, codomain, correctness relation, or resource bound". | `6858ea786`, `8e78b3444`, `c8dbbf367` |
| Curiosity bounds | Imported learning-progress theorem | Narrowed after review; the required quantities do not exist for a KB choice. | `09c3fb81a`, `f21a1f80e` |

## Observations across cases

These are observations on an uncontrolled set. The causal readings are inference.

- **The used results changed a verdict or bounded an argument.** Results in the library that did neither are unused: the formalism catalogue, monotone thresholds, the dominance cone.
- **In several workshops one concrete case reached the library while the general statement stayed behind.** The pigeonhole result entered as a 100-claim case. The decomposition workshop kept its examples and deleted its framework. The invariants workshop kept one interval example. Compact general statements that came with a worked case were also kept: the break-even interval, the select/call lemma, necessary preference.
- **Checking an existing claim was a high-yield entry point.** Most corrections recorded above removed an overclaim from a claim the library already made. The inventory has no count of checks that found nothing, so it cannot compare checking with building.
- **Unrestricted universal claims were a recurring source of error.** "The full space of such architectures", "independent of width", an "iff" later softened and an unrestricted necessity claim each fell to an elementary counterexample. Other errors were not universals: a missing cutoff, a wrong correlation caveat, a conflation inside a formula.
- **Correct mathematics still led nowhere when the premises were convenient.** Perfect compression, opaque items, exact component rules and avoidably bundled workflows are the recorded examples. Checking the proof does not catch this; attacking the premise does.
- **Symbols for quantities with no unit or operational definition were stripped when a review reached them, and late removal was expensive.** The scalar prompt bound spread before it was removed, and its retraction touched 26 artifacts. At least three such expressions remain in the library: `D* = α/γ`, "signal strength × independence" and the argmax hypothesis. Symbols for well-typed but unmeasured quantities, such as setup cost and use count, were kept.
- **Every used promotion had a named consumer.** The break-even model had an article, necessary preference had an operator-posed definition, description length had a threshold to set. Results promoted without a consumer stayed idle.
- **When the verdict, not only the crossover condition, depended on an unknown magnitude, the work stalled.** Concept size, prompt-store costs and the shared-cache test remain unmeasured. Conditional results were promoted without measurement: the break-even interval, `C ÷ V`, the undetermined ordering.
- **Borrowed theorems helped after their hypotheses were checked against the local case.** That check was the payoff in the on-balance and institution workshops and in the Russell–Wefald test. Where the hypothesis needed a quantity the KB lacks, the import stalled.
- **The decoration gate sometimes caught decoration and is not designed to catch wrong mathematics.** The false theorem was found by an outside review, the select/call overclaim by a concrete parallel case, and the closure errors by later correction. How the causal-bounds contradiction was found was not traced.
- **Being correct did not make a result used.** What reached procedures or design proposals was a simple criterion: maximum against sum, the causal-layer check, TPR > FPR.

## Guidance for future mathematical work

This is a recommendation inferred from the cases above. It is not an adopted procedure, and three of its points are advice the record suggests without testing; they are marked.

**Entry depends on the kind of work:**

- **Auditing a claim the library already makes** needs no further justification. Look for the smallest counterexample and check the hypotheses of any theorem the claim borrows.
- **Building a quantitative model** should wait for a specific claim or decision that the result could change. Name it. Each quantity needs a unit, and the conclusion needs either a way to measure the quantity or an argument that it holds across the plausible range. Structural results over discrete objects, such as a counting impossibility or a normal form, need stated premises, not units.
- **Exploring without a consumer** is reasonable inside a workshop. The pigeonhole argument began that way. Name a consumer before promotion; the results promoted without one stayed idle.
- **First try the simplest design change.** If bounding the artifact or removing a constraint dissolves the problem, do that instead.

**Forms that paid:** a test of an existing claim, a smallest counterexample, a threshold or crossover, an impossibility, a normal form with its preconditions. The record does not rank them.

**While running the work:**

- Work one finite case with numbers before introducing symbols. Promote the case with at most a one-line condition. Keep a larger framework in the workshop until a second use appears. *(Advice; no case had a second use.)*
- Search for the result in the literature early. If it is classical, cite it, check its hypotheses locally and state only the consequence.
- State assumptions beside the claim, and state which assumption reverses the conclusion if it fails.
- Give a critic a brief that attacks the premises: is a constraint avoidable, is this a textbook result restated, which decision changes? Do this before another artifact cites the result. *(Advice from the one-hour trial's operator review.)*
- Restate the result without notation. Apply the existing test from the framework-decoration gate: "Ask whether someone could use it to make a quantitative prediction or derive a non-obvious consequence: if not, it is not doing formal work."
- Do not let library notes adopt a workshop's symbols before the concept is settled. *(Advice from the one costed case of late removal.)*

**Stop or park when:** the answer depends on a magnitude nobody will measure now; the formalism restates a prose claim; or no diagnosis, decision or permitted operation changes. Record the quantity that would need measuring.

**What predicts a useful result.** Two conditions cut across the field groups:

1. The objects have a defined correctness relation, measure or discrete structure.
2. The conclusion survives the unknown magnitudes: it is a ratio, an ordering, a sign or a statement over every case.

Both held for the break-even interval, the rank bound, the pigeonhole case and the causal rivals. The first failed wherever a symbol had to stand for a correct reading, learning, explanatory reach or open-ended value; there the recorded gains came from using formal tools to separate claims and check borrowed hypotheses, and small exact counterexamples still worked. The second failed for the attention price, the carrying cost of a concept and the selective-evaluation rule. Fields differ in how often the two conditions hold, which may be what the operator's expectation about fields tracks. This record cannot separate a field effect from these conditions.

The nearest existing positive standard is in the [agent-complexity review](../../work/agent-complexity-theory/architectural-decision-theorems-review.md), which its own header calls a proposal: "A theorem earns its place when it" rules out a plausible decomposition, chooses between summarization, retention and reopening, gives a measurable crossover threshold, or produces a scheduling or verification policy.

## Open items found during the inventory

- **The above-chance oracle note has two separate defects.** Both figures below were computed for this report as exact binomial sums, and both reviewers confirmed them by normal approximation.
  - *The cutoff is unstated.* The note frames amplification as majority voting. TPR > FPR is not sufficient for a simple majority: with FPR 0.6, a majority of 101 independent votes accepts a wrong output with probability 0.979. The acceptance cutoff must lie between FPR and TPR, which requires knowing roughly where they sit. Simple majority works exactly when TPR > 1/2 > FPR, which is Condorcet's condition stated per state; the note instead says Condorcet assumes equiprobable classes.
  - *`1/gap²` is a scale, not a sufficient sample size.* At TPR 0.55 and FPR 0.45, where the majority is the midpoint cutoff, 101 votes still err with probability 0.156 on each side, against the note's "~100 repetitions to reliably separate". With a midpoint cutoff and rates near 1/2 the requirement is about `z²/gap²`: at gap 0.1, about 270 votes for 5% error per side and about 540 for 1%. The note also gives both 10 and about 4 repetitions for a gap of 0.5.
  - The note's scaling paragraph speaks of separating two distributions, which implies a cutoff between their means, so the first defect is an unstated condition and not a wrong law. The figures above describe the note as it stood at `999af81bb`; both defects were corrected in the working tree on 2027-01-01, after this inventory.
- **The policies proposed in the agent-complexity review remain unchecked**: rent-or-buy materialization, verifier spacing and the frozen-cut corollary.
- **Three measurements were specified and not run**: concept size in weights, inspection costs for a store of prompts, and the shared-cache test in the invariants workshop. A fourth, the enrichment comparison for weakly discriminated qualities, is specified in a library note.
- **The literature figures behind the carrying-cost estimate are unverified**, as that workshop states.
- **Three workshops hold negative or partial results and remain open**: invariants under composition, institution theory import and the ideal interpreter.
