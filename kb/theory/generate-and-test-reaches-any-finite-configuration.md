---
description: "Generate and test is a standard technique: exhaustive enumeration covers every finite configuration and a good oracle selects one, so claims requiring new techniques or gradient-based training must argue verification or cost, not reachability."
type: types/note.md
traits: [title-as-claim, has-external-sources]
tags: [learning-theory, continual-learning, discovery]
---

# Generate and test with a good oracle reaches any finite configuration

Generate and test — pairing a candidate generator with a test that can reject candidates — is a well-known, long-established technique across computer science, used throughout [enumerative program synthesis](../sources/program-synthesis-gulwani-polozov-singh-2017.ingest.md), automated theorem proving, and [interleaved universal search](../sources/goedel-machines-schmidhuber.ingest.md). Given a good oracle for a class of problems, generate and test reaches any concept or configuration with a finite digital encoding — a rule, a program, or a network architecture with finite-precision parameters — with neither generator nor oracle running gradient-based updates during the search.

Because this standard technique already covers every finite configuration, demands for a new learning technique, a new architecture, or continued gradient-based training to originate new concepts cannot rest on reachability. Reaching a rule or program changes no weights; reaching a parameter array arrives at new weights without gradient-based training. [Manifold arguments bound LLMs as generators, not generate and test](./manifold-arguments-bound-llms-as-generators-not-generate-and-test.md) applies this role split to inductive-closure and interpolation arguments. For many mathematical problems we already know how to check a solution without knowing how to find one. There the practical question is how much search it takes to bring a solution to the checker.

## The reachability lemma

1. **Composed search and evaluation.** [The deployed system, not the model alone, is the unit of learning](./the-deployed-system-not-the-model-is-the-unit-of-learning.md): a generator proposes candidates and an oracle evaluates them — the search and reject-capable evaluation stages of a [generate-and-test learning loop](./generate-and-test-learning-requires-search-evaluation-and-retention.md), prior to retention.
2. **Finite coverage.** Fix an expressive encoding, such as a general-purpose programming language or natural language read by a specified interpreter. Every concept representable in finite digital state — prose, code, or an architecture with finite-precision weights — has a finite string encoding. Enumerating strings in order of length produces every finite string, so [evaluation is never blocked by a candidate that search cannot reach](./generate-and-test-learning-requires-search-evaluation-and-retention.md).
3. **Selection.** Exhaustive enumeration with interleaved trials presents every candidate to the oracle so no slow or non-terminating check blocks the rest. If the oracle accepts at least one valid configuration in finite time and never accepts an invalid one, the system finds it.

## What a good oracle requires

A **good oracle** for a problem class is a verifier that checks candidates without holding an answer key: for each problem in the class, it accepts at least one valid configuration in finite time and never accepts an invalid one. Integer factoring is the textbook example: multiplication checks a proposed factor without knowing the factors in advance.

Two points matter when applying this beyond textbook puzzles:

- **Average accuracy is not enough.** In this KB's terms, the target must fall inside the oracle's [domain](./warranted-autonomy-is-bounded-by-oracle-domain.md). Ordinary [above-chance discrimination](./error-correction-works-above-chance-oracles-with-decorrelated-checks.md) across candidates overall still fails if the judge has a blind spot that rejects every formulation of one unfamiliar target.
- **How a candidate is checked depends on the problem.** An [oracle](./oracle-strength-spectrum.md) can verify a formal target (such as a proof or a factor) by static inspection alone, check an opaque configuration (such as network weights) by running it, or test an empirical claim against observations, experiments, and [extended use](./system-use-selects-theory-fit-without-a-fixed-oracle.md).

## Mathematical discovery with a known checker

**We can know how to verify a new mathematical result before anyone knows the result.** A proof checker can check a proposed proof against a [formal statement and its axioms](./formal-systems-assess-explanatory-reach-through-causal-and-proof.md#the-proof-route). For a construction that improves a record, the check can be simpler still.

Consider the cap set problem: how many points can we choose in a given finite space without putting three on a line? To beat a known record, we need only check that the points belong to the space, count the distinct points and verify that no three lie on a line. **We do not need to know the maximum.**

[FunSearch](../sources/mathematical-discoveries-program-search-large-language-models.ingest.md) used a frozen language model to propose programs that prioritize which point to try next. A fixed algorithm added points in priority order, skipping any that would violate the constraint. Executable evaluation scored candidate programs on the valid cap sets they constructed, giving the search graded feedback even before it broke the record. In eight dimensions the researchers found a construction with 512 points, more than previously known. That established a new lower bound. It did not establish that 512 was optimal.

**A checker for correctness does not, by itself, judge usefulness.** A proof checker can confirm that a theorem follows from the axioms. It cannot tell us whether the theorem was worth proving. In the cap set example, the researchers had already decided what would count as progress: a larger set. The evaluator could measure progress toward that goal without [judging the goal itself](./exact-implementation-does-not-validate-a-requirement.md). Whether the construction suggests a method worth pursuing on other problems is a different question.

## Where LLMs enter

The lemma needs no LLM. In practice the model can take either of two roles, and success in one need not imply success in the other.

- **[Guiding search](./questions/does-llm-guidance-speed-up-the-search-for-new-concepts.md).** When a checker already exists, can the model bring it a valid solution sooner than alternative search methods? FunSearch illustrates the division of labor: the model could suggest a fruitful construction without being trusted to certify it. Whether guidance speeds up search is separate from whether it preserves eventual coverage.
- **Judging proposals.** When no decisive check is available, can a model [judge how well the evidence supports an unfamiliar claim](./questions/can-an-llm-judge-an-unfamiliar-claim-without-a-decisive-check.md)? Even when correctness is settled, can it [recognize which results are worth building on](./questions/can-an-llm-recognize-a-useful-new-concept.md)?

## Scope

- **Finite encodings only.** The target must have a finite digital representation under a fixed interpreter or execution model.
- **Problem and validity criterion taken as given.** The lemma starts after a problem class and what counts as a valid solution are specified; framing a new problem or defining validity in an open domain sits outside it (and in heterogeneous stores, reusable checks first need a [declared target class](./verification-needs-a-typed-target-before-it-needs-an-oracle.md)).
- **Possibility, not oracle existence or cost.** The lemma does not show that a good oracle exists (or how to [choose separating observations](./open-ended-improvement-allocates-search-before-evaluation.md) when current evidence leaves rivals tied), and it gives no bound on search or [verification cost](./the-boundary-of-automation-is-the-boundary-of-verification.md): unguided enumeration grows exponentially with configuration length.

---

Relevant Notes:

- [Does LLM guidance speed up the search for new concepts?](./questions/does-llm-guidance-speed-up-the-search-for-new-concepts.md) — extends: asks whether guidance finds solutions in time when the check is already available
- [Can an LLM judge an unfamiliar claim without a decisive check?](./questions/can-an-llm-judge-an-unfamiliar-claim-without-a-decisive-check.md) — extends: asks how far a fallible judge can assess a proposal without an answer key
- [Can an LLM recognize a useful new concept?](./questions/can-an-llm-recognize-a-useful-new-concept.md) — extends: asks what a model can foresee beyond success on a specified objective
- [Manifold arguments bound LLMs as generators, not generate and test](./manifold-arguments-bound-llms-as-generators-not-generate-and-test.md) — extends: applies generate-and-test reachability to manifold and interpolation arguments
- [The deployed system, not the model alone, is the unit of learning](./the-deployed-system-not-the-model-is-the-unit-of-learning.md) — grounds: makes the composed generator-and-verifier system the unit whose reach is evaluated
- [Generate-and-test learning requires search, evaluation, and operative retention](./generate-and-test-learning-requires-search-evaluation-and-retention.md) — grounds: separates search coverage from reject-capable evaluation
- [One case for continued weight updates rests on the recurring cost of using retained experience](./one-case-for-continued-weight-updates-rests-on-the-recurring-cost-of.md) — contrasts: treats the recurring cost of recognizing and applying an existing concept after it is reached
- [Warranted autonomy is bounded by oracle domain](./warranted-autonomy-is-bounded-by-oracle-domain.md) — grounds: separates a generator's search range from the domain an oracle can warrant
- [Oracle strength spectrum](./oracle-strength-spectrum.md) — grounds: defines oracles and how verification mechanisms vary in strength and cost
- [Verification needs a typed target before it needs an oracle](./verification-needs-a-typed-target-before-it-needs-an-oracle.md) — contrasts: shows that reusable verification over heterogeneous artifacts first requires a declared target class
- [Error correction works with above-chance oracles and decorrelated checks](./error-correction-works-above-chance-oracles-with-decorrelated-checks.md) — grounds: distinguishes above-chance discriminative power from target-complete acceptance
- [The boundary of automation is the boundary of verification](./the-boundary-of-automation-is-the-boundary-of-verification.md) — contrasts: ties practical automation to verification cost, whereas this lemma concerns possibility alone
- [Open-ended improvement must allocate search before decisive evaluation is available](./open-ended-improvement-allocates-search-before-evaluation.md) — contrasts: shows that choosing informative probes remains a search problem ahead of evaluation
- [System use is an initial selection environment when theory fit lacks a fixed oracle](./system-use-selects-theory-fit-without-a-fixed-oracle.md) — mechanism: describes evaluation through extended use when no one-shot check decides
