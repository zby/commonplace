---
description: Error correction for LLM output is viable whenever the oracle has discriminative power (TPR > FPR) and checks are decorrelated — amplification cost scales with 1/(TPR-FPR)² and independence of errors
type: types/note.md
tags: [llm-reliability, learning-theory]
---

# Error correction works with above-chance oracles and decorrelated checks

Error correction builds reliable systems from unreliable parts through redundancy and verification. The [MAKER paper](https://arxiv.org/abs/2511.09030) demonstrates this for LLM execution tasks: voting across independent samples achieves zero errors over a million steps. MAKER's steps each have one correct move, so the LLM's own per-step judgment is a noisy but discriminating oracle that voting strengthens — the easy case. The general principle is broader — error correction works whenever the oracle has discriminative power, provided the checks are sufficiently decorrelated. This note develops both conditions: what discriminative power means precisely, how many repetitions it costs, and why decorrelation is the binding constraint for LLM-based checks.

## The amplification condition: TPR > FPR

The classical result is [Condorcet's jury theorem](https://ar5iv.labs.arxiv.org/html/2002.03153) (1785): if each voter independently chooses correctly with probability p > 1/2, majority vote converges to the correct answer as the number of voters grows. The ML equivalent is [strength of weak learnability](https://en.wikipedia.org/wiki/Boosting_(machine_learning)) — weak classifiers (barely above chance) can be boosted into arbitrarily accurate ones.

But "above chance" needs to be stated carefully. The naive version — "accuracy > 50%" — is misleading when classes are imbalanced, which is the normal case for LLM output (most outputs are roughly correct).

Consider an oracle that checks an LLM output and says "accept" or "reject." Define:

- **TPR** (true positive rate) = P(oracle says "accept" | output is correct)
- **FPR** (false positive rate) = P(oracle says "accept" | output is incorrect)

The oracle has discriminative power when **TPR > FPR** — it is more likely to accept correct outputs than incorrect ones. This is the condition for amplification to work, regardless of the base rate of correct outputs.

The condition concerns the oracle. The voting rule must also fit it. Over N independent votes, the fraction of "accept" votes concentrates near TPR for a correct output and near FPR for an incorrect one, so the rule "accept when the fraction exceeds c" separates the two cases only when the cutoff c lies between FPR and TPR. Simple majority fixes c = 1/2 and therefore works exactly when TPR > 1/2 > FPR. A lenient oracle with TPR = 0.8 and FPR = 0.6 has discriminative power, yet a majority of 101 of its votes accepts an incorrect output with probability about 0.98, and more votes push that towards 1. Such an oracle needs a cutoff between 0.6 and 0.8, and choosing one requires an estimate of both rates, for example from labelled cases.

Why not aggregate accuracy? Suppose 90% of LLM outputs are correct. An oracle that always says "accept" has 90% aggregate accuracy — well above 50% — but TPR = 1.0 and FPR = 1.0. It says the same thing regardless of correctness. Majority voting over N copies still always says "accept"; no amplification occurs. The Condorcet theorem's "p > 1/2" condition avoids this because it applies to each state separately: a voter must be right with probability above 1/2 whichever answer is true. In the terms above that is TPR > 1/2 and FPR < 1/2, a per-state condition that aggregate accuracy does not establish. It is stronger than TPR > FPR and is the case in which simple majority is a valid cutoff. The [boosting formulation](https://en.wikipedia.org/wiki/Boosting_(machine_learning)) handles imbalanced classes directly: a weak learner must achieve > 50% accuracy on *any reweighted distribution* over instances. An always-accept oracle fails this because on a distribution that upweights incorrect outputs, it drops below 50%.

### How discriminative power determines cost

| Oracle | TPR | FPR | Gap | 10 votes on correct (expected accepts) | 10 votes on incorrect (expected accepts) |
|--------|-----|-----|-----|---------------------------------------|----------------------------------------|
| Strong | 0.8 | 0.3 | 0.5 | ~8 | ~3 |
| Weak but useful | 0.55 | 0.45 | 0.1 | ~5.5 | ~4.5 |
| Always "accept" | 1.0 | 1.0 | 0 | ~10 | ~10 |
| Biased but flat | 0.7 | 0.7 | 0 | ~7 | ~7 |

With independent votes, the strong oracle separates with 10 repetitions: a majority of 10 rejects a correct output about 3% of the time and accepts an incorrect one about 5% of the time. The weak oracle does not: its binomial distributions overlap heavily at 10, and a majority of 101 still errs about 16% of the time in each direction. The last two never separate regardless of repetitions.

The scaling law: the number of repetitions needed grows as **1/(TPR - FPR)²**. We are separating two binomial distributions whose means differ by (TPR - FPR), and each distribution's standard deviation scales as 1/sqrt(N). To keep both means a fixed number of standard deviations from the cutoff, N must grow quadratically as the gap shrinks.

1/(TPR - FPR)² is the scale, not a sufficient count. At that N, with rates near 1/2 and the cutoff midway, each mean lies only about one standard deviation from the cutoff, which leaves about 16% error in each direction. Holding the error in each direction to a target takes about z²/(TPR - FPR)² independent votes, where z is the standard normal quantile for that target: 1.64 for 5%, 2.33 for 1%. Rates further from 1/2 have smaller variance and need somewhat fewer.

| Gap | Scale 1/gap² | Votes for 5% error each way | Votes for 1% error each way |
|-----|--------------|-----------------------------|-----------------------------|
| 0.1 | 100 | ~270 | ~540 |
| 0.01 | 10,000 | ~27,000 | ~54,000 |
| 0 | — | no number helps | no number helps |

These counts assume independent votes and a cutoff placed between the two rates.

This makes the practical question not "how strong is your oracle?" but "how cheaply can you get TPR > FPR?" — because amplification handles the rest, given decorrelation and a cutoff between the two rates.

## Decorrelation: the binding constraint for LLM checks

Signal strength alone is not enough. Repetitions must produce independent errors. If all checks share the same systematic bias — same model, same prompt, same training data — voting converges to the shared bias, not to the truth. Correlated noise does not average out. A shared reading of the task is one such bias: voting removes a checker's deviation from its own most common verdict, so a verdict every sample reproduces survives any number of votes ([epistemic stance](../reference/epistemic-stance.md), point 3). Only changing the task statement or the checkers moves it.

The ceiling on reliability is the product of signal strength and independence. A strong but correlated oracle plateaus fast. A weak but independent oracle converges slowly but surely. The design problem is maximising this product per unit cost.

Since LLMs have systematic biases, naive repetition (same prompt, same model) produces highly correlated checks — the effective TPR-FPR gap after accounting for correlation is smaller than the nominal gap. Decorrelation strategies must actively disrupt the sources of correlation:

- **Vary the prompt** — rephrase the question, change the framing, alter the instruction style.
- **Vary the model** — different models have different failure modes. But model diversity alone has limits (see content bias below).
- **Metamorphic transformations** — change the *input* structurally (reorder evidence, remove context, translate and back-translate) so that correlated biases are disrupted. Each transformation probes a different axis, producing structurally independent signal from a single underlying oracle. This makes metamorphic checks particularly valuable: they introduce decorrelation by design.
- **Orthogonal check dimensions** — combine structural checks (formatting) with semantic checks (consistency) with metamorphic checks (invariance). Each catches a different class of errors, so their failures are structurally independent.

### Content bias: an empirically measured correlation source

[Lampinen et al. (2024)](https://academic.oup.com/pnasnexus/article/3/7/pgae233/7712372) demonstrate a concrete source of correlated error: content effects on reasoning. LLMs reason more accurately when semantic content supports the correct inference (familiar, believable premises) and less accurately on abstract or belief-violating content — mirroring human performance patterns across syllogisms, NLI, and the Wason selection task.

The critical finding for decorrelation: content effects are shared across architecturally different models (Chinchilla, PaLM 2, GPT-3.5) and survive both scaling and instruction tuning (Flan-PaLM 2). **Model diversity alone is insufficient for decorrelating reasoning errors** driven by content bias. Voting across different models on the same content-biased problem converges to the shared bias, not to the truth — exactly the correlated-noise failure that defeats amplification.

The implication: when checks involve reasoning about semantic content, decorrelation requires varying the **semantic framing** — rephrasing premises, abstracting concrete terms, or using [metamorphic transformations](./process-structure-and-output-structure-are-independent-levers.md) that disrupt the content-correctness alignment. Chain-of-thought prompting partially achieves this by improving performance on abstract/unfamiliar conditions without degrading familiar ones, suggesting that [process structure](./process-structure-and-output-structure-are-independent-levers.md) can serve as a content-bias decorrelation mechanism.

## Ways to construct above-chance oracles

Given the amplification condition and the decorrelation requirement, the design question becomes: what mechanisms can cheaply produce TPR > FPR with structurally independent failure modes?

- **Structural checks** — does the output have required sections, valid formatting, correct length? Deterministic, cheap, but narrow. TPR ≈ 1 for well-formed correct outputs, FPR < 1 for malformed incorrect ones.
- **Self-consistency** — do multiple generations agree? MAKER's core approach. Decorrelation comes from sampling randomness, which may be limited.
- **Metamorphic checks** — does the answer stay the same under rephrasing, reordering, or irrelevant context addition? No ground truth needed. Each transformation probes a different failure mode, combining signal (invariance violation → likely error) with decorrelation (each transformation is an independent probe).
- **LLM-as-judge** — does another model (or the same model with a different prompt) rate this as good? Signal is soft but often has TPR > FPR. Decorrelation depends on how different the judge's failure modes are from the generator's.
- **Cross-document consistency** — does this contradict established content? Uses the existing knowledge base as ground truth.

## Implications for the knowledge system

Structured document types already function as error correction by constraining the output space through structural checks. [Structured-prompt gains do not establish training-distribution selection](./structured-prompt-gains-do-not-establish-distribution-selection.md), so this role should rest on the checks the type makes possible rather than on an inferred training-data mechanism. The framework developed here suggests going further:

- **Validation scripts** are hard-oracle checks — cheap, deterministic, but narrow.
- **Multiple generation + voting** could improve candidate quality before human review.
- **Metamorphic checks on claims** — does rephrasing the evidence change the conclusion? Does removing one piece of evidence weaken it proportionally? These test argument robustness without requiring ground truth.
- **Cross-note consistency** — does a new claim contradict existing notes? This uses the KB itself as an oracle.

The progression from [oracle hardening](./oracle-strength-spectrum.md) to error correction is: first construct an oracle with TPR > FPR, then amplify through decorrelated repetition. [Codification](./definitions/codification.md) moves components toward harder oracles, making error correction cheaper — but it is not a prerequisite. Even weak oracles support error correction if you can decorrelate.

---

Relevant Notes:

- [oracle-strength-spectrum](./oracle-strength-spectrum.md) — grounds: the spectrum of oracle strength this note extends with error correction as an amplification mechanism
- [MAKER paper](https://arxiv.org/abs/2511.09030) — evidenced-by: voting over a noisy per-step oracle achieves O(s ln s) scaling where each step has one correct move; this note generalises to softer oracles
- [Structured-prompt gains do not establish training-distribution selection](./structured-prompt-gains-do-not-establish-distribution-selection.md) — contrasts: bounds the distribution-selection explanation so this note's error-correction account rests on explicit constraints and checks
- [reliability dimensions map to oracle hardening stages](./reliability-dimensions-identify-different-verification-questions.md) — extends: reliability dimensions are specific oracle-hardening moves; error correction amplifies whatever oracle strength they achieve
- [spec mining as codification](./spec-mining-as-codification.md) — enables: spec mining can produce checks with discriminative power for later amplification
- [operational signals that a component is a relaxing candidate](./operational-signals-that-a-component-is-a-relaxing-candidate.md) — enables: metamorphic checks double as relaxing signal detectors — measuring paraphrase brittleness classifies components on the bitter lesson spectrum
- [content effects on reasoning tasks](https://academic.oup.com/pnasnexus/article/3/7/pgae233/7712372) — evidenced-by: content bias is shared across model families and survives scaling/instruction tuning, making it a concrete example of correlated error that model diversity alone cannot decorrelate
- [topology, isolation, and verification form a causal chain for reliable agent scaling](./topology-isolation-and-verification-form-a-causal-chain-for-reliable.md) — extends: argues that verification depends on isolation to maintain decorrelation — shared context biases the verifier toward the generator's errors
- [Decorrelated reviewers still share the field's prior, so read their findings by the claim's stance](./reviewers-share-the-fields-prior-so-interpret-findings-by-stance.md) — extends: the component of a claim on which decorrelating the proposer leaves the checks correlated — the field's prior — and what to do about it
- [Ingest: Multi-Agent Self-Supervision (MASS)](../sources/sakana-mass-multi-agent-self-supervision.ingest.md) — evidenced-by: extends the correlation risk across training rounds — one model generates, judges and is retrained on its self-judged winners, so an accepted error can shape the next round's judge rather than only capping one vote; the compounding is argued by the authors, not demonstrated
