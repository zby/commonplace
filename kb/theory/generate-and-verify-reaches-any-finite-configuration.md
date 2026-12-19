---
description: "Generate and verify is a standard technique: exhaustive enumeration covers every finite configuration and a good oracle selects one, so claims requiring new techniques or gradient-based training must argue verification or cost, not reachability."
type: types/note.md
traits: [title-as-claim, has-external-sources]
tags: [learning-theory, continual-learning, discovery]
---

# Generate and verify with a good oracle reaches any finite configuration

Generate and verify — pairing a candidate generator with a verifier — is a well-known, long-established technique across computer science, used throughout [enumerative program synthesis](../sources/program-synthesis-gulwani-polozov-singh-2017.ingest.md), automated theorem proving, and [interleaved universal search](../sources/goedel-machines-schmidhuber.ingest.md). Given a good oracle for a class of problems, generate and verify reaches any concept or configuration with a finite digital encoding — a rule, a program, or a network architecture with finite-precision parameters — with neither generator nor verifier running gradient-based updates during the search.

Because this standard technique already covers every finite configuration, demands for a new learning technique, a new architecture, or continued gradient-based training to originate new concepts cannot rest on reachability. Reaching a rule or program changes no weights; reaching a parameter array arrives at new weights without gradient-based training. [Arguments that LLMs cannot form new concepts are about the model alone](./arguments-that-llms-cannot-form-new-concepts-are-about-the-model-alone.md) applies this to manifold and interpolation arguments. The substantive dispute is never whether a candidate configuration can be generated in principle; it is whether a good oracle exists and what search and later use cost.

## The reachability lemma

1. **Composed search and evaluation.** [The deployed system, not the model alone, is the unit of learning](./the-deployed-system-not-the-model-is-the-unit-of-learning.md): a generator proposes candidates and an oracle evaluates them — the search and reject-capable evaluation stages of a [proposal-selection loop](./a-proposal-selection-loop-requires-search-evaluation-and-retention.md), prior to retention.
2. **Finite coverage.** Fix an expressive encoding, such as a general-purpose programming language or natural language read by a specified interpreter. Every concept representable in finite digital state — prose, code, or an architecture with finite-precision weights — has a finite string encoding. Enumerating strings in order of length produces every finite string, so [evaluation is never blocked by a candidate that search cannot reach](./a-proposal-selection-loop-requires-search-evaluation-and-retention.md).
3. **Selection.** Exhaustive enumeration with interleaved trials presents every candidate to the oracle so no slow or non-terminating check blocks the rest. If the oracle accepts at least one valid configuration in finite time and never accepts an invalid one, the system finds it.

## What a good oracle requires

Enumeration makes candidate coverage trivial, so the verifier carries the entire epistemic load — and the lemma assumes a good oracle rather than proving one exists.

In plain terms, a **good oracle** for a problem class is a verifier that checks candidates without holding an answer key: for each problem in the class, it accepts at least one valid configuration in finite time and never accepts an invalid one. Integer factoring is the textbook example: multiplication checks a proposed factor without knowing the factors in advance.

Two points matter when applying this beyond textbook puzzles:

- **Average accuracy is not enough.** In this KB's terms, the target must fall inside the oracle's [domain](./warranted-autonomy-is-bounded-by-oracle-domain.md). Ordinary [above-chance discrimination](./error-correction-works-above-chance-oracles-with-decorrelated-checks.md) across candidates overall still fails if the judge has a blind spot that rejects every formulation of one unfamiliar target.
- **How a candidate is checked depends on the problem.** An [oracle](./oracle-strength-spectrum.md) can verify a formal target (such as a proof or a factor) by static inspection alone, check an opaque configuration (such as network weights) by running it, or test an empirical claim against observations, experiments, and [extended use](./system-use-selects-theory-fit-without-a-fixed-oracle.md).

## Where LLMs enter

The lemma itself needs no LLM. Pairing LLMs with classical generate and verify requires no new paradigm either, only two empirical bets that can fail while the lemma stands:

- **Oracle quality:** an LLM, combined with mechanical checks and world feedback, judges the target problem class reliably enough.
- **Search speed:** an LLM guides generation toward promising candidates fast enough to fit a practical budget without dropping coverage (for example, by interleaving guided proposals with exhaustive enumeration).

[Can fixed-weight systems form new concepts in localized forms?](./questions/can-fixed-weight-systems-form-new-concepts-in-localized-forms.md) holds both empirical questions and the objections against LLM judges.

## Scope

- **Finite encodings only.** The target must have a finite digital representation under a fixed interpreter or execution model.
- **Problem and validity criterion taken as given.** The lemma starts after a problem class and what counts as a valid solution are specified; framing a new problem or defining validity in an open domain sits outside it (and in heterogeneous stores, reusable checks first need a [declared target class](./verification-needs-a-typed-target-before-it-needs-an-oracle.md)).
- **Possibility, not oracle existence or cost.** The lemma does not show that a good oracle exists (or how to [choose separating observations](./open-ended-improvement-allocates-search-before-evaluation.md) when current evidence leaves rivals tied), and it gives no bound on search or [verification cost](./the-boundary-of-automation-is-the-boundary-of-verification.md): unguided enumeration grows exponentially with configuration length.
- **Selection, not run-time use.** The lemma ends when a valid configuration is accepted; reliable activation and recurring execution cost afterward are separate questions ([contextual activation](./knowledge-storage-does-not-imply-contextual-activation.md); [the recurring-cost case for weight updates](./one-case-for-continued-weight-updates-rests-on-the-recurring-cost-of.md)).

---

Relevant Notes:

- [Can fixed-weight systems form new concepts in localized forms?](./questions/can-fixed-weight-systems-form-new-concepts-in-localized-forms.md) — extends: holds the two empirical bets on LLM judgment and guided search speed that this lemma leaves open
- [Arguments that LLMs cannot form new concepts are about the model alone](./arguments-that-llms-cannot-form-new-concepts-are-about-the-model-alone.md) — extends: applies generate-and-verify reachability to manifold and interpolation arguments
- [The deployed system, not the model alone, is the unit of learning](./the-deployed-system-not-the-model-is-the-unit-of-learning.md) — grounds: makes the composed generator-and-verifier system the unit whose reach is evaluated
- [A proposal-selection improvement loop requires search, evaluation, and operative retention](./a-proposal-selection-loop-requires-search-evaluation-and-retention.md) — grounds: separates search coverage from reject-capable evaluation
- [One case for continued weight updates rests on the recurring cost of using retained experience](./one-case-for-continued-weight-updates-rests-on-the-recurring-cost-of.md) — contrasts: treats the recurring cost of recognizing and applying an existing concept after it is reached
- [Warranted autonomy is bounded by oracle domain](./warranted-autonomy-is-bounded-by-oracle-domain.md) — grounds: separates a generator's search range from the domain an oracle can warrant
- [Oracle strength spectrum](./oracle-strength-spectrum.md) — grounds: defines oracles and how verification mechanisms vary in strength and cost
- [Verification needs a typed target before it needs an oracle](./verification-needs-a-typed-target-before-it-needs-an-oracle.md) — contrasts: shows that reusable verification over heterogeneous artifacts first requires a declared target class
- [Error correction works with above-chance oracles and decorrelated checks](./error-correction-works-above-chance-oracles-with-decorrelated-checks.md) — grounds: distinguishes above-chance discriminative power from target-complete acceptance
- [The boundary of automation is the boundary of verification](./the-boundary-of-automation-is-the-boundary-of-verification.md) — contrasts: ties practical automation to verification cost, whereas this lemma concerns possibility alone
- [Open-ended improvement must allocate search before decisive evaluation is available](./open-ended-improvement-allocates-search-before-evaluation.md) — contrasts: shows that choosing informative probes remains a search problem ahead of evaluation
- [Knowledge storage does not imply contextual activation](./knowledge-storage-does-not-imply-contextual-activation.md) — grounds: separates selecting a valid configuration from reliable behavioral activation
- [System use is an initial selection environment when theory fit lacks a fixed oracle](./system-use-selects-theory-fit-without-a-fixed-oracle.md) — mechanism: describes evaluation through extended use when no one-shot check decides
