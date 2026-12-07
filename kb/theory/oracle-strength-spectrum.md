---
description: "Oracle strength concerns the cost and reliability of checking a specified result. It does not tell us whether that result is a good target."
type: types/note.md
traits: []
tags: [llm-reliability, evaluation, constraining, learning-theory]
---

# Oracle strength spectrum

An **oracle** is a way to judge a result. Its strength concerns how cheaply and reliably it can answer a particular question. A parser can tell exactly whether a report is valid JSON without telling whether its advice is sound: [meeting a requirement does not establish that it serves the objective](./exact-implementation-does-not-validate-a-requirement.md). The spectrum below concerns available checks, not kinds of artifacts.

## The spectrum

- **Hard oracle:** a cheap, reliable check of a specified property, such as a type check.
- **Soft oracle:** proxy score that correlates but isn't the real thing. BLEU, helpfulness rubrics, heuristic checks, consistency scores.
- **Interactive oracle:** you can ask for feedback. User edits, thumbs up/down, preference pairs.
- **Delayed oracle:** you only know later. Did the user churn? Did the bug surface? Did the decision pay off?
- **No oracle:** vibes and anecdotes.

The bitter lesson is strongest at the hard-oracle end, where there's a clear training signal for scale to optimise against, and weakest at the no-oracle end, where there's nothing. Note what that does and does not consume: at the hard-oracle end scale replaces the *solution* while the oracle itself persists, because a test that fully specifies the problem has nothing left to be wrong about. The two have opposite fates at the same point on the spectrum. This maps to the Karpathy verifiability framing that [the account of learning with fixed model weights](./deployed-systems-can-learn-from-feedback-with-fixed-model-weights.md) builds on: a task is verifiable to the extent it is resettable, efficient to retry, and rewardable — properties that need separate assessment. A more accurate correctness check does not by itself make execution cheaper or restore state for a retry.

## The engineering move: harden the oracle

Where unreliable feedback limits progress, improve the check for the named requirement. Separately test whether meeting that requirement helps the user.

The priority follows: invest in telemetry and eval harnesses *before* investing in capability, because verification quality is the bottleneck, not generation quality. The [Rabanser et al. reliability study](https://arxiv.org/pdf/2602.16666) offers suggestive evidence: across 14 models and 18 months of releases, capability gains yielded only small reliability improvements. If this pattern holds broadly — and it may not, since such findings are sensitive to the specific models and benchmarks used — it confirms that generation and verification improve on independent tracks, with verification lagging.

Concrete examples of oracle hardening:
- Logging user corrections turns no-oracle into interactive oracle.
- Adding schema validation turns soft-oracle ("does this look right?") into hard-oracle ("does this parse?").
- Building regression test suites turns delayed-oracle into hard-oracle for known cases.

## Manufacture, amplify, monitor

Oracle hardening decomposes into three steps, each with its own methods and failure modes:

**Manufacture.** [Spec mining](./spec-mining-as-codification.md) creates oracles by extracting deterministic checks from observed behavior: watch the system, identify regularities, write verifiers. Each mined spec converts "does the output look right?" into "does it match this rule?" The [reliability dimensions](./reliability-dimensions-map-to-oracle-hardening-stages.md) (consistency, robustness, predictability, safety) tell you *which* oracle to build next — each dimension targets a different verification question, so you can direct the mining at specific gaps.

**Amplify.** A mined spec doesn't need to be a perfect verifier. [Error correction](./error-correction-works-above-chance-oracles-with-decorrelated-checks.md) works whenever the oracle has discriminative power (TPR > FPR) and checks are decorrelated — the cost scales with 1/(TPR−FPR)², so even a weak spec is useful. This sets the manufacturing bar low: you need above-chance discrimination, not certainty. One reason external manufacturing matters: Rabanser et al. find that model self-assessment improves in calibration (aggregate confidence alignment) but not reliably in discrimination (per-instance separation of correct from incorrect). If models struggle to achieve TPR > FPR through introspection alone — a finding that may shift as models evolve — then spec mining's externally constructed checks become the primary source of discriminative oracles.

**Monitor.** When local scores improve but outcomes do not, [look for competing explanations](./operational-signals-that-a-component-is-a-relaxing-candidate.md). The check may still measure its local target reliably; it may be the target that no longer serves the objective.

A precise check of the wrong property remains misleading however many times it is run.

## Artifact filtering depends on this

Using artifact checks as a [selection gate](./selecting-an-llm-output-fixes-a-result-not-its-interpretation.md) helps only when the checks discriminate on the acceptance objective within the decision horizon and cost budget. A quality gate that cannot discriminate correct from incorrect outputs (TPR ≈ FPR) adds cost without adding reliability. The manufacture/amplify pipeline above is therefore a prerequisite for reliable artifact filtering, not an optimisation.

## Evidence needed

This framework remains conjectural because it bundles several speculative claims under a coherent narrative. To strengthen it, extract each claim and find adequate support — literature, external sources, worked examples, or direct argument:

1. **Does improving a local check improve task outcomes?** Compare outcomes before and after changing the check while keeping the requirement fixed. Revising the requirement is a different intervention.
2. **"Harden the oracle" is the primary engineering move** — plausible prescription but no practitioner evidence. Cases where teams invested in eval infrastructure before capability (or failed by not doing so) would ground this.
3. **The manufacture/amplify/monitor decomposition** — invented here. Each step has grounding (spec mining, error correction, relaxing signals) but the claim that these three compose into a complete pipeline is unverified. Are there missing steps?
4. **Capability gains and reliability gains track independently** — leaning on Rabanser et al., which the note already hedges. Needs either stronger empirical evidence or a theoretical argument for why they decouple.
5. **Generator/verifier depends on oracle strength** — reasonable but stated as fact. Could be grounded in the broader generate-and-test / best-of-N literature.

Each extracted claim should link back here as its origin.

## Open questions

- **Does oracle strength predict bitter-lessoning, or only govern it?** One candidate mechanism is [the case-level conjecture that unsupported proxy scope explains a structured method's loss under scaling](./bitter-lesson-selects-against-unearned-reach-not-against-structure.md), offered there as a diagnosis rather than established. If it holds, oracle strength acts one step back: a hard oracle is what lets a claim be tested against cases that could refute it, so it governs whether a claim's scope can be *assessed* at all rather than predicting the outcome directly. A soft oracle cannot separate a theory that explains from one that fits, so claims verified against it keep unassessed scope however long they survive. If that holds, the spectrum is prescriptive — codify where oracles are hard, learn where they are soft — but through assessed scope rather than as a brute correlation. What remains open is whether a soft oracle can ever assess a claim's scope by accumulating enough independent checks, or whether softness is a ceiling.
- **The no-oracle end resists automation, and the market prices it.** [Tam et al.](https://x.com/amytam01/status/2031072399731675269) observe that agentic coding tools automate engineering — hard oracles, tests, specs, benchmarks — while research problem selection resists entirely, because "you can't know in advance whether a solution exists." Quant firms paying heavily for research taste is the same prediction in market-economics language. Whether this is the oracle-strength claim confirmed or just its most quotable instance is untested.
- **Oracle strength and codification timescales.** Hard oracles codify fast (you can test immediately); delayed oracles codify slowly (you have to wait for signal). The connection to [codification timescales](./deployed-systems-can-learn-from-feedback-with-fixed-model-weights.md) seems natural but hasn't been tested.
- **Oracle strength is itself hard to assess.** Proxy scores that seem cheap and reliable may turn out to correlate poorly with the real objective — you don't always know whether your oracle is hard or soft until you test at scale.

---

Relevant Notes:

- [Exact implementation does not validate a requirement against its objective](./exact-implementation-does-not-validate-a-requirement.md) — grounds: local conformance and fitness for purpose need different checks.
- [the verifiability gradient](./verifiability-gradient.md) — contrasts: correctness signals, reset conditions and retry costs must be assessed separately
- [Deployed systems can learn from feedback with fixed model weights](./deployed-systems-can-learn-from-feedback-with-fixed-model-weights.md) — frames where on the system-adaptation timescale the gradient operates
- [spec-mining-as-codification](./spec-mining-as-codification.md) — the manufacturing step: extracting deterministic checks from observed behavior
- [error-correction-works-above-chance-oracles-with-decorrelated-checks](./error-correction-works-above-chance-oracles-with-decorrelated-checks.md) — the amplification step: boosting weak oracles through decorrelated repetition
- [Operational signals that a component is a relaxing candidate](./operational-signals-that-a-component-is-a-relaxing-candidate.md) — extends: monitoring identifies mismatches worth investigating.
- [reliability-dimensions-map-to-oracle-hardening-stages](./reliability-dimensions-map-to-oracle-hardening-stages.md) — decomposes "which oracle to harden" into four independently targetable dimensions
- [Selecting an LLM output fixes a result, not its interpretation](./selecting-an-llm-output-fixes-a-result-not-its-interpretation.md) — extends: artifact checks can filter candidates only when the oracle discriminates within the required decision horizon and budget
- [quality-signals-for-kb-evaluation](./quality-signals-for-kb-evaluation.md) — concrete oracle-hardening instance: manufacturing a composite soft oracle from many no-oracle/weak-oracle signals
- [brainstorming-how-to-test-whether-pairwise-comparison-can-harden-soft-oracles](./questions/can-pairwise-comparison-harden-soft-oracles.md) — extends: turns the note's `preference pairs` placeholder into a concrete experimental design for testing whether pairwise judgment actually strengthens a soft oracle
- [Rabanser et al. reliability study](https://arxiv.org/pdf/2602.16666) — evidenced-by: the reported separation of improving calibration from stagnant discrimination bounds what better confidence estimates establish
- [ABC: Agent Behavioral Contracts](https://arxiv.org/html/2602.22302v1) — exemplifies: (p,δ,k)-satisfaction parameterizes oracle strength per constraint; hard constraints are hard oracles, soft constraints with probabilistic thresholds are soft oracles
- [Harness Engineering (Lopopolo, 2026)](https://openai.com/index/harness-engineering/) — evidenced-by: the implicit thesis that oracle quality (verification infrastructure), not generation quality, is the leverage point — structural tests and linter rules as the bottleneck
- [Tam et al. — "When code is free, research is all that matters"](https://x.com/amytam01/status/2031072399731675269) — exemplifies: engineering (hard oracle) is automatable while research taste (no oracle) resists automation — the oracle-strength prediction in market-economics language
- [the boundary of automation is the boundary of verification](./the-boundary-of-automation-is-the-boundary-of-verification.md) — synthesis: unifies this note's theoretical framework with labor-economics and capability-timeline evidence into a single claim
- [codify-versus-LLM decision heuristics](./codify-versus-llm-decision-heuristics.md) — synthesizes: walkthrough of codification heuristics where oracle strength is one of four lenses (not assumed to be the primary one)
