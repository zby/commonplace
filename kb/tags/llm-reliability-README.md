---
description: "Why an LLM answer missed a requirement, when to retry or rewrite, which checks can catch the error and where to intervene in a workflow."
type: types/tag-readme.md
---

# LLM reliability

Use this tag for substantive work on how model outputs depart from requirements or how to prevent, detect or correct those departures. This includes gaps in the specification, failures to follow it, variation across runs, checks on results and ways to separate responsibilities in the system. [Evaluation](./evaluation-README.md) asks what a check establishes. This tag requires a connection to deviation or correction.

Name the standard the answer is being judged against. [Three-way diagnosis](../theory/llm-output-deviation-requires-three-way-diagnosis.md) separates what the user wanted, what the instructions allowed and what the model produced. Different repairs target different gaps.

## Should I rewrite the prompt, retry or check the output?

- [Debug a failed run](../theory/llm-debugging-starts-with-retry-versus-rewrite-triage.md) — could the model follow the instructions and still disappoint the user? Did this answer violate them? What changes on a retry? The failure rate alone can't tell you.
- [Which meaning governs?](../theory/prompting-changes-failure-diagnosis-with-the-semantic-reference.md) — distinguish a requirement stated in English from behavior defined by a particular model and decoding procedure. [Why the executor matters](../theory/traditional-software-can-bracket-executor-conformance-llm-systems.md) compares following English instructions with running conventional software.
- [Two clear rules collide](../theory/clear-instructions-can-compose-into-an-unsettled-contract.md) — does an exception override a JSON-only instruction? A [successful guess](../theory/silent-disambiguation-is-the-semantic-analogue-of-tool-fallback.md) can hide the fact that nobody settled the question.
- [The rule already excludes the answer](../theory/out-of-spec-output-is-a-failure-of-the-interpreter-not-the-spec.md) — look for a failure to follow the specification rather than a missing requirement.
- [What changed between runs?](../theory/execution-indeterminism-is-a-property-of-the-sampling-process.md) — even without random sampling, check for changes in the assembled input and in numerical results under different batching conditions.

## The answer sounds right. What could be wrong?

- [A shared finding](../sources/from-single-to-multi-llm-hallucination-mds.ingest.md) may appear in only one of the documents being summarized. In [science summaries](../sources/peters-chin-yee-llm-generalization-bias.ingest.md), a finding about one sample can turn into a general claim.
- [Plausibility versus logical validity](../sources/llm-validity-plausibility-conflation-content-effects.ingest.md) — does a familiar conclusion make weak reasoning look stronger? [Assigned personas](../sources/persona-assigned-llms-motivated-reasoning.ingest.md) can also change how a model judges evidence.
- [The model rejected the distraction](../theory/context-contamination-operates-below-an-agents-compliance-reasoning.md) — a controlled test still found shifts in stance. Refusing an instruction and escaping its influence are different outcomes.
- [The handbook already has the rule](../theory/knowledge-storage-does-not-imply-contextual-activation.md) — first ask whether the agent saw it, then whether it affected the decision. [Maintaining review questions](../theory/elicitation-requires-maintained-question-generation-systems.md) can help elicit knowledge the agent rarely uses unprompted.

## Can I trust the judge on this case?

- An [oracle](../theory/oracle-strength-spectrum.md) is a way to check a result. How cheaply and reliably can it check the property you need? [Consistency, robustness, predictability and safety](../theory/reliability-dimensions-identify-different-verification-questions.md) call for different checks.
- [Confidence in the next token](../theory/generation-confidence-does-not-by-itself-certify-soundness.md) does not certify truth or valid reasoning. [Two thresholds on the same signal](../theory/thresholding-monotone-transforms-does-not-add-an-independent-check.md) can tighten acceptance without providing an independent check.
- [When can the judge take over?](../theory/the-augmentation-automation-boundary-is-discrimination-not-accuracy.md) — a high average score doesn't identify which individual answers to reject. Compare [what verification costs](../theory/the-boundary-of-automation-is-the-boundary-of-verification.md) with [what you need to understand before automating evaluation](../theory/evaluation-automation-is-phase-gated-by-comprehension.md).
- [Extract checks from observed behavior](../theory/spec-mining-as-codification.md) when a pattern can become a deterministic test. For content errors that pass structural validation, see [semantic review](../theory/semantic-review-catches-content-errors-that-structural-validation.md).

## Would a second opinion catch the mistake?

- [When repeated checks can correct errors](../theory/error-correction-works-above-chance-oracles-with-decorrelated-checks.md) — does the judge pass good answers more often than bad ones? How often do the checks fail together?
- [Merging versus voting](../theory/synthesis-is-not-error-correction.md) — a synthesis can preserve a lone error. Voting can discard it when agents answer the same question, but cannot recover a missing contribution from a different subtask.
- [Varying a prompt](../theory/systematic-prompt-variation-serves-verification-and-diagnosis-not.md) can test sensitivity to wording or try to make checks fail differently. Keep the task fixed. In [Ma et al.'s coding study](https://arxiv.org/pdf/2509.13680), a high score did not guarantee stability under changes in tone. See the [study analysis](../sources/prompt-stability-code-llms-emotion-personality-variations.ingest.md) for sample size and uncertainty.

## Where should the workflow intervene?

- [Inspect the handoff to code](../theory/llm-code-boundaries-are-natural-checkpoints.md) — replay the arguments. A deterministic program can faithfully execute the wrong request.
- [Move bookkeeping into code](../theory/scheduler-llm-separation-exploits-an-error-correction-asymmetry.md) when state transitions admit cheap checks. [Making control flow explicit](../theory/specification-level-separation-recovers-scoping-before-it-recovers.md) can isolate work without ensuring the model enforces every transition.
- [After blocking a bad result](../theory/enforcement-without-structured-recovery-is-incomplete.md) — choose between correction, fallback and escalation based on what the check tells you.

## Related Tags

- [Learning theory](./learning-theory-README.md) — the parent area. Keep both tags for work on LLM reliability, even if the system never learns.
- [Prompt semantics](./prompt-semantics-README.md) — what fixes the meaning of an instruction and how to inspect it.
- [Computational model](./computational-model-README.md) — how instructions, state and scheduling shape execution across calls.
