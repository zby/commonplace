---
description: More compute can make a general method competitive with a hand-coded decomposition; the capability at stake depends on whether that decomposition defines the task or only approximates it.
type: types/note.md
traits: [has-external-sources]
tags: [learning-theory, constraining, continual-learning, self-improving-systems]
---

# Codification and relaxing navigate the bitter lesson boundary

More compute can make a general method competitive with a hand-coded one. What the system stands to gain depends on the [relation between the specification and the objective](./exact-implementation-does-not-validate-a-requirement.md). If the specification defines the task, a different implementation still owes the same result. If it prescribes one way to solve a larger task, a general method can try solutions that the prescription excludes.

This is one reason to reconsider an implementation, not a prerequisite for doing so. For how a programmer can switch a component between a prompt and code to test a changed requirement at today's scale, see [code and prompts can share a unified interface so programmers choose between them as systems evolve](./a-unified-interface-lets-programmers-choose-prompts-or-code.md).

## The trade-off depends on which regime you're in

[Codification](./definitions/codification.md) rewrites a decision for mechanical execution. This note concerns the code-extraction case: committing an interpreted rule to a script, executable test, schema, or validator whose behavior can be inspected and checked at acceptable cost. A more precise prose convention can [constrain](./definitions/constraining.md) choices without codifying them. Conversely, code that enforces the same rule need not exclude any previously valid choice.

When code extraction excludes previously valid choices, it can [trade generality for gains in reliability, speed, or cost](./constraining-and-extraction-both-trade-generality-for-reliability.md). The gains depend on task fit and on execution and maintenance costs. A fixed decomposition of a larger problem can exclude useful ways to solve it even when the code meets the local specification exactly. This note names the exact-spec regime the arithmetic regime and the proxy-theory regime the vision-feature regime, after their paradigm cases: arithmetic and hand-designed computer-vision features.

- **Arithmetic-regime (exact-spec) decompositions**: the spec fully captures the subproblem, so implementing it need not lose generality within that declared scope. An inspectable script or validator can improve reliability, speed, and cost without excluding required behavior; the economic gain still depends on implementation and maintenance costs.
- **Vision-feature (proxy-theory) decompositions**: the spec is a plausible theory of a larger capability, so an efficient local implementation can lose generality at that larger scope. When scale makes the general approach good enough on reliability, speed, and cost, that loss may no longer be worth it.

**Relaxing** reopens choices a retained rule had closed. In the code-extraction case, a more general component can replace the extracted one and use options the old rule excluded. Scaling changes the decision when the more general method becomes good enough on the larger task at an acceptable cost. A replacement that preserves the same permissions is not relaxing, even if it returns responsibility to an interpreter.

The trajectory runs in both directions, and can repeat at different levels of the stack. Hand-coded edge detection can give way to learned features, reopening the choice of which features to compute. A learned architecture can still use a fixed algorithm where it helps. FlashAttention is hand-crafted algorithmic optimization embedded within learned architectures; tokenizers are engineered preprocessing that learned models depend on. The bitter lesson describes a trajectory, not a law of nature.

## Every code-extraction codification is a bet

In this case codification extracts a regularity and commits it to code. The bet is that what you extracted is genuinely part of the spec — load-bearing behavior that the system needs — rather than an accidental pattern that happens to hold on observed data. That is the same property [one case-level conjecture offers as the diagnosis of a structured method's loss under scaling](./bitter-lesson-selects-against-unearned-reach-not-against-structure.md), seen from the author's side rather than the survivor's: a rule that makes an accidental pattern obligatory claims more than the observations warrant. Relaxing that rule reopens the alternatives it excluded. That scale in fact selects on this property is conjectural, not established.

For a fixed numerical contract, a replacement must still give the required answer; the contract does not dictate the algorithm. If that answer only serves as a feature in a broader task, whether to keep computing it depends on its contribution to that task.

The vision researchers made this bet at maximum disadvantage. They formalized subproblems — edge detection, corner detection — without a working "seeing" system to extract from. They were betting that theorized components would compose into the target capability, with no evidence of successful composition.

[Spec mining](./spec-mining-as-codification.md) improves the odds by starting from a working system. You watch a system that already achieves the target behavior (however unreliably), identify regularities, and extract those into formal checks. The bet shifts from "will these pieces compose?" (which the vision researchers lost) to "is this specific pattern load-bearing?" — a narrower bet with better odds, because you've already observed the behavior composing successfully.

But it's still a bet. A mined pattern is a candidate rule, not evidence that the requirement calls for it. Check it against the applicable requirement before adopting it. If enforcing the pattern would exclude useful alternatives, check separately whether that restriction serves the larger objective. [Relaxing signals](./operational-signals-that-a-component-is-a-relaxing-candidate.md) such as brittleness or integration failures give reasons to investigate, not proof that the rule is wrong.

Two formal results help bound when codification bets are safe. The epiplexity framework ([Finzi et al., 2026](https://arxiv.org/html/2601.03220v1)) separates information into time-bounded entropy (irreducible randomness) and epiplexity (learnable structure within computational bounds). High-epiplexity regularities are genuinely structural — codifying them is safer because they reflect real patterns, not artefacts of the observer's computational budget. Low-epiplexity patterns that appear regular may be accidents visible only at current scale.

[Ebrahimi et al.](../sources/induction-bias-sequence-models-ebrahimi-2026.ingest.md) report that, under outcome supervision on their modular-addition tasks, recurrent architectures reached convergence with “orders of magnitude fewer training samples.” That comparison favors a particular structure within the tested setting. It does not establish a permanent advantage under scaling or show that the subtask is worth retaining for another objective.

## Working heuristics

1. **Codify for current leverage, not permanence.** An executable test that checks "does this function return the right number" is in the arithmetic regime relative to that numerical contract. A workflow that enforces "always decompose agents into these three phases" is probably a vision feature relative to broader task success. Both can be codified. The second is a candidate for relaxing if the prescribed phases exclude other ways to succeed.

2. **Prefer specs that describe what over how.** The more a codified artifact encodes a theory of how something works (rather than what it should produce), the more likely it is a relaxing candidate. "This endpoint returns X given Y" survives longer than "always process requests in three stages."

3. **Investigate composition failure before relaxing a rule.** Check whether the components met their requirements on the failing case and passed the right outputs to each other. Consider another decomposition when the requirements themselves exclude a better solution.

---

Sources:
- Finzi et al. (2026). [From entropy to epiplexity](https://arxiv.org/html/2601.03220v1) — formal framework distinguishing learnable structure from observer-relative artefacts; grounds when codification targets real patterns.
- [Induction bias in sequence models](../sources/induction-bias-sequence-models-ebrahimi-2026.ingest.md) — evidence for the bounded state-tracking comparison above.

Relevant Notes:

- [Unsupported proxy scope may explain a structured method's loss under scaling](./bitter-lesson-selects-against-unearned-reach-not-against-structure.md) — grounds: the case-level diagnosis this note reads from the author's side; it conjectures what may determine the outcome without establishing it or restoring the foresight this note denies
- [Exact implementation does not validate a requirement against its objective](./exact-implementation-does-not-validate-a-requirement.md) — grounds: local conformance and fitness for purpose need different checks.
- [the verifiability gradient](./verifiability-gradient.md) — grounds: available checks guide whether to extract a rule into a script or validator
- [constraining and extraction can trade generality for reliability, speed, or cost](./constraining-and-extraction-both-trade-generality-for-reliability.md) — grounds: distinguishes gains from mechanizing a check from the generality lost when the rule narrows what is allowed
- [spec mining as codification](./spec-mining-as-codification.md) — mechanism: describes how to extract candidate rules from observed behavior without fixing them up front
- [relaxing signals](./operational-signals-that-a-component-is-a-relaxing-candidate.md) — mechanism: helps investigate whether a codified rule excludes useful alternatives
