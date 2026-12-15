---
description: "A specific agent miss caught by a human supplies a local scoring target for comparing prompt framings under fixed inputs and tools; narrower heuristic framings are conjectured to beat direct higher-order prompts on hit rate."
type: types/note.md
traits: [title-as-claim]
tags: [evaluation, learning-theory, llm-reliability]
---

# A known review miss makes prompt framings comparable on that case

When a human reviewer catches a specific defect that an agent missed, that finding is checkable on the case at hand but not yet reusable as an agent habit. **Prompt ablation** turns the missed finding into a local scoring target to compare candidate prompt framings while holding input, tools, and model fixed.

This note makes two claims with different modalities:

1. **Mechanism (conditional universal):** A specific, independently checkable human finding supplies a local scoring target that turns an open-ended prompt-selection question ("which framing elicits the needed critique?") into a controlled comparison, provided input, tools, and model stay fixed and candidate framings vary distinct reasoning moves rather than surface wording. That target qualifies as a hard oracle only when the grading rule itself cheaply and reliably separates full hits, partial hits, and misses.
2. **Heuristic-surrogate advantage (conjectured statistical tendency):** When converting a human reviewer's conceptual insight into an agent prompt, narrower heuristic framings tend to achieve a higher full-hit rate than prompts asking directly for the human's higher-order reasoning path, with model, input, and tools held fixed within each case. **Refuter:** across a cohort of at least ten fresh agent misses independently caught by humans, with repeated runs per framing and fixed inputs/tools within each case, this tendency is refuted if prompts directly eliciting the human's higher-order reasoning match or exceed narrower heuristic surrogates in full-hit rate on at least half (≥ 50%) of tested cases.

## Why a known miss makes prompt selection testable

Evaluating prompt quality in open-ended review normally lacks a clear criterion. Starting from an agent miss verified by a human supplies a concrete scoring target — moving prompt selection toward the stronger end of the [oracle-strength spectrum](./oracle-strength-spectrum.md) whenever the grading rule can reliably separate hits from misses. Without a specific target, framings cannot be scored cleanly; without inspecting *how* a framing reached the target (and what else it surfaced), a score on one case gives no transferable hypothesis about which reasoning moves transfer.

Four design conditions govern whether a comparison is informative:

- **Specific, verifiable target and grading rule.** "The report is too generous" cannot be scored cleanly; a concrete factual or structural claim — paired with an explicit rule separating full hits, partial hits (finding a symptom without root cause), and misses — can.
- **Structurally distinct framings.** Candidate prompts must elicit different reasoning moves rather than paraphrases of the same instruction, otherwise the comparison cannot separate which move mattered.
- **Controlled baseline and fixed environment.** Holding input, tools, and model constant — and including current practice as a control — isolates whether a new framing adds value over what already runs.
- **Repeated runs plus reach and selectivity tracking.** Multiple runs per framing are needed to distinguish recurring activation from a lucky draw, and tracking non-target findings separates broad generators from narrow, focused lenses.

## Bounded origin episode: the Decapod experiment

This note abstracts from a single twelve-run [Curiosity prompts experiment (2026-03-10)](../reports/retained/curiosity-prompts-20260310/README.md) on a Decapod system review (six framings × two batches each, with five saved investigation outputs and unpinned model/source versions). A human reviewer had questioned an "embedded constitution" claim by asking an oracle-strength question (*what could compiling freeform prose into a binary actually verify, even if it works as described?*), before code inspection showed verbatim `include_str!()` copying.

Across the six agent framings tested in that episode, none directly asked the human reviewer's oracle-strength question, and four converged on checking whether the mechanism worked as described rather than questioning its value. Using the report's categorical outcomes: the cost/benefit framing (*where is the cost/benefit not obvious?*) reached a full hit in both batches (`Yes`, `Yes`) via a narrower question (*what simpler alternative achieves the same result?*) — showing a loss in analytical depth on this case relative to the human's principle-level objection; pure curiosity recorded `Partial` and `Yes` alongside broader bonus findings; and adversarial framing recorded `Partial` in both batches (both runs caught the override escape hatch and prioritized proof self-attestation, without reaching the full target). As the retained report notes, two trials per framing on one case — without directly testing the higher-order prompt — do not establish stable activation rates, a general prompt ranking, or transfer to new situations; the episode is the **origin** of the conjecture, not corroboration of it.

## Scope and open questions

- **Single-case origin and untested comparison.** Nothing in the Decapod episode establishes that cost/benefit or adversarial framings reliably transfer to new domains without fresh tests, that two runs per framing suffice for close comparisons, or whether analytical depth systematically drops across cases (which would require a separate depth rubric beyond hit rate).
- **Synthetic vs. real misses.** Whether deliberately planted flaws can substitute for organic human-caught misses remains open: planted flaws risk testing obvious artifacts rather than failure modes that actually slip past capable agents.
- **Transfer beyond review.** Whether controlled framing ablation extends cleanly from review prompts to general skill authoring — complementing tool-boundary tests in [unit testing LLM instructions](./unit-testing-llm-instructions-requires-mocking-the-tool-boundary.md) — has not been tested across tasks.

---

Relevant Notes:

- [Curiosity prompts experiment — March 10, 2026](../reports/retained/curiosity-prompts-20260310/README.md) — abstracted-from: single twelve-run Decapod framing comparison (six prompts, two batches each) that originated the local-target and heuristic-surrogate claims; none of the six prompts directly tested the human's oracle-strength question, and two runs on one case do not establish stable rates or general transfer
- [oracle-strength-spectrum](./oracle-strength-spectrum.md) — grounds: defines the oracle-strength gradient; a specific known miss supplies a local scoring target that reaches a hard oracle only when the grading rule cheaply and reliably separates full hits, partial hits, and misses
- [unit-testing-llm-instructions-requires-mocking-the-tool-boundary](./unit-testing-llm-instructions-requires-mocking-the-tool-boundary.md) — contrasts: mocked tool boundaries test execution of an instruction, whereas framing ablation compares candidate prompts against a known human-caught finding
