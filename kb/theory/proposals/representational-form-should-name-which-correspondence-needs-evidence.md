---
description: "Proposal: define representational form by which correspondence needs evidence at the job's default level—intent to meaning, or meaning to consumer behavior—in place of the syntax-only test."
type: theory/types/theory-proposal.md
---

# Representational form should name which correspondence needs evidence

This proposal would redefine [representational form](../definitions/representational-form.md). The adopted definition classifies an operative part by its notation, as syntax only. The proposed definition classifies an artifact under its consumer: **described in the terms of the job it is used for, which correspondence needs evidence before someone relies on the artifact or revises it?** Adoption would add one term, the *default level*. It would keep the three labels and give them new tests. It would change the form definition, the [axes of artifact analysis](../axes-of-artifact-analysis.md) and [ADR 146](../../reference/adr/146-distinguish-notation-from-decomposition-based-answerability.md).

## Motivation

Three problems with the adopted definition motivate the change.

**Syntax plays no role in the analyses.** ADR 146 made form a fact about the artifact alone, and the price was that no conclusion may rest on the label. The question it left for form, *what do I edit?*, is answered as well by naming the artifact. This proposal assumes that the analyses need form for something else: a first judgment of whether an artifact is fit for a job. Syntax does not bear on that judgment.

**The precise judgment covers one case at a time.** [Decomposition-based answerability](../definitions/decomposition-based-answerability.md) gives the exact answer, but it binds one artifact, one consumer, one question and one budget. ADR 146 deferred a verdict field for that reason: the method has no default question. An analyst therefore has a label that licenses nothing and a verdict that covers one case. What is missing is a description that holds across a default range of questions: those the job ordinarily raises.

**`distributed-parametric` is not a syntactic category.** The name describes how a function is spread over magnitudes, which is not a property of notation. A consistent syntax-only definition would have to rename the label, and it would have nothing well defined to rename it to. Weights have no settled syntax of their own: serialized as text they follow an ordinary grammar such as JSON, and the adopted definition concedes that no strict line separates them from `formal-symbolic`. What the label has always marked is that no unit of the artifact says anything about the job.

## Two correspondences

A maintainer wants to change a refund policy from “either check must pass” to “both checks must pass.” Between the policy and what happens to a customer there are two correspondences, the two norms that [traditional software brackets and LLM systems cannot](../traditional-software-can-bracket-executor-conformance-llm-systems.md):

- **Intent to meaning.** Does some unit of the artifact mean this policy choice? This presupposes that the content is localized: identifiable units each say something that can be pointed at, the minimum grade of an [addressable theory](../definitions/addressable-theory.md).
- **Meaning to behavior.** Does the consumer act as that unit says?

The three cases differ in which correspondence holds by rule and which needs evidence.

**Code read by an interpreter.** In `if approved and verified:`, Python requires both booleans to be true before it enters the block. Meaning to behavior is exact: the interpreter supplies the conjunction rule. Python does not guarantee that this condition is the refund policy. A reviewer establishes that by checking what the booleans mean and that every refund passes through the condition.

**A prompt read by a model.** “Issue a refund only if both checks pass.” Intent to meaning is cheap: the clause states the policy, and a reviewer can locate *both* and revise it. The ordinary reading gives a testable expectation about the model: it should not issue a refund when only one check passes. A test that scores such a refund as a failure fixes the expected reading in advance. The observed failure rate estimates how reliably the model follows the clause on the tested cases, without identifying how it implements conjunction. An overall instruction-following score is not enough if the tests omit the one-check cases that distinguish *both* from *either*. Reliance on the clause as an idealization requires coverage of the intended use and consequences within the job’s tolerance.

**Weights read by a tensor runtime.** The runtime performs each multiplication exactly, and no multiplication means the eligibility rule. There is no unit for either correspondence to start from. Evidence about the policy has to come from behavior, or from a decomposition someone constructs and then [has to warrant](../probe-decodability-does-not-establish-a-causal-part-in-weights.md).

## The default level

Every artifact can be described at several levels. The multiplications in a model are the right level for a numerical precision review and the wrong one for a policy review. The **default level** is the level whose terms are those of the job the artifact is used to do. For the refund example the terms are eligibility, checks and notification, whatever the artifact is made of. Form is assessed at the default level. Name another level only when it would change the conclusion.

A prompt under an adopted frozen model shows why the level has to be fixed. The frozen package defines an exact language: [the mapping from prompt text to output distribution](../prompting-changes-failure-diagnosis-with-the-semantic-reference.md). The model follows that language exactly, by construction. Compare the two readings of the same prompt:

| Reading | Is the content localized at job level? | Meaning to behavior |
|---|---|---|
| English | Yes: the clause states the policy | An expectation that instruction-following tests can warrant |
| The package-defined language | No: what *both* does is fixed only by the weights | Exact, by construction |

Under the package-defined reading the prompt is described like the weights: exact execution, and no unit that means the policy. The exact reading does not remove the need for evidence. It moves that need from the second correspondence to the first. Where tests warrant the ordinary reading for the intended use, [English can approximate the model-defined language](../english-can-approximate-a-model-defined-prompt-language.md). Inputs on which the model departs from that reading are the idealization’s exceptions.

This is why adopting a package as the [governing reference](../definitions/governing-reference.md) changes conformance and leaves form alone. Adoption makes the package-defined language the standard. It does not make that language the level at which anyone states or revises the job.

**Evidence for the default level.** An analyst could choose the level that yields a convenient label. The proposal borrows the test from [domain pricing](../domain-pricing-routes-an-exception-to-idealization-assessment.md): marks the domain's own practice supplied before the dispute. Nobody writes or reviews a prompt in the package-defined language, and it has no specification apart from running the model. Making it the standard takes a governance act: pinning and adoption. Departures from the English reading carry warning names, such as *jailbreak* and *hallucination*. These marks show that practice treats English as the working level. Applying pricing to the choice of level extends that note, which uses it for exceptions to a claim. The limit is the same in both uses: pricing shows the choice was not made ad hoc, and it does not show that the English idealization is adequate. If an unauthorized refund cannot be reversed, rare departures may still defeat reliance on the prompt.

## Proposed definition

Fix the artifact, its consumer and the job. At the default level:

| Label | Is the content localized? | Meaning to behavior | What needs evidence by default |
|---|---|---|---|
| `formal-symbolic` | Yes | Exact: the consumer executes the stated rule | That the unit means the intended policy |
| `natural-language` | Yes | Idealized when supported for the intended use | How reliably the consumer follows the unit and whether departures are tolerable |
| `distributed-parametric` | No | Not applicable | Behavior, or a constructed decomposition and its warrant |

The label names are kept as conventions; the grammar they allude to is no longer the test.

Form states the kind of evidence a job-level question needs. Decomposition-based answerability states whether that evidence is in hand for one question and budget. The grades of a [recursive decomposition](../definitions/recursive-decomposition.md) still belong to particular rules. A `formal-symbolic` artifact can be opaque for a question when its units are too many or too entangled to check within budget.

## What adoption accepts

**Form becomes relative to the consumer.** Python source read by a model, with no interpreter run, gets the `natural-language` row: its statements mean the policy, and whether the model acts on them as written needs evidence. ADR 146 rejected defining form by the decomposition the notation supplies (its Option D) because the label was then no longer a fact about the artifact. This proposal accepts that cost. Its reason is that a label fixed by the artifact alone was bought by removing everything a reader wanted from it.

**Two failures of ADR 124 do not return.** An unchanged prompt does not become `formal-symbolic` when a package is adopted, because the package-defined language is not the default level. Weights do not become `formal-symbolic` on a runtime path, because exact arithmetic does not localize the policy.

**A stripped binary sits with weights for policy questions.** Its instructions execute exactly and none states the job-level choice. ADR 146 recorded this as a resemblance. Under the proposed definition it is the same row.

## Open problems

- **Determinacy of the job.** Two analysts must be able to agree on the default level. A candidate rule: the terms in which a maintainer would state a change request. It has not been tried on retained analyses.
- **Mixed and partial cases.** Decompiled code with partial symbols localizes some job-level choices and not others. The proposal has no rule beyond splitting by operative part.
- **Weights with a warranted decomposition.** If interpretability work establishes units that mean job-level choices, the row would change. Whether the label should then change is undecided.

## Adoption decision

**Trigger.** Sample how current notes and analysis records use the three labels. If they draw fitness conclusions from the label, the syntax-only definition is not what authors are using, and this proposal should replace it by a superseding ADR. If they use the label only to say what an author edits, keep ADR 146 and move the two-correspondence account into an ordinary note.

**Cost.** The form definition, the axes note, ADR 146 and the analysis record instructions would change. A form label would need a stated consumer and job wherever these are not obvious. Records written under the syntax-only rule would need reassessment before their labels support any conclusion about evidence. The notes that ADR 146 required to stop drawing conclusions from form would instead need their conclusions checked against the table.

No definition or analysis record changes with this proposal.
