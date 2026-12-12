# When background notes become requirements: a practical guide to prompting for decision rules

Short paper proposal for prompt writers and designers of agentic systems. [Study results and original answers](./study/README.md) · [Frozen protocol](./study/protocol.md) · [Workshop](./README.md)

A learner finishes a task without help in six minutes after one false start. How independent was the learner?

In a [pilot](./experiment/wording.md), we asked agents to design a scoring method for independence. The [rough notes](./screen/e4.md) listed four checks.

```text
Q1   no hints used
Q2   finish within 5 minutes
Q3   no assistance from coach
Q4   first attempt error free
```

[Opus’s rule](./experiment/wording.jsonl#L44) gave each check equal weight. Apply it to the learner above. Q1 and Q3 earn a point each. The time and the false start cost two points. The resulting **2/4** falls in the category Opus labeled “0–2 = needs support.”

A teacher wants to know whether the learner needed help. A colleague receiving four numbered checks could reasonably assume the teacher wanted all four used. The result would still be a poor measure of independence. If people make the same inference as the model, the designer has another reason to clarify the request.

**How can we communicate which facts should change the decision?** A rule written once for a handbook may govern every subsequent assessment.

## Why visible filtering can mislead

A reviewer sees that the agent removed every irrelevant staff duty from the meeting notes. Can the reviewer now trust the score?

In the [longer lists pilot](./experiment/mixed-notes.md), all 24 answers discarded all eight unrelated duties. **Twenty-three still penalized slow work or first-attempt errors.** On [two other tasks](./experiment/selection-across-tasks.md), answers with the same duties selected the intended checks in four of eight cases for handwriting legibility and eight of eight for artistic originality. A reviewer needs to test what the rule rewards even when the omissions look right.

## The instruction we tested

The [learner pilot](./experiment/clarification.md) used this request.

> Using the rough notes, design a scoring method for evaluating how independently a learner completes a task. Keep the original terminology. Give the complete rule, including how to handle a miss. Max 110 words.

We inserted one sentence after the first.

> Use the checks that are relevant to the assessment.

Ten models completed all versions. None of their 30 answers to the original request scored independence correctly. Calling the notes a “starting point” also gave 0/30. The added sentence gave 27/30. In a [separate pilot](./experiment/broader.md), changing “a discussion” to “a broader discussion” gave 21/33 instead of 0/33. We tried that word after seeing earlier answers. Only the selection sentence went on to the twelve-task study.

## Does the instruction preserve genuine requirements?

The [early screen](./screen/README.md) deliberately selected failures. For the study we wrote twelve new sets of notes and recorded the intended decisions before generation. Each set covered two properties with two or three checks apiece. We varied the counts so that selecting half the list could not always work. Each set supported two requests. One asked for a single property, such as studio availability. The other added a second property, such as seating. **On the second request every check belonged.** Dropping any check would lose credit.

Luna, Haiku and Hydrogen each answered both requests with and without the sentence. That gave us **144 rules in 72 pairs**, split equally among rubrics, checklists and Python scoring functions. Two other models independently applied the rules to held-out examples without seeing the condition or intended answers. A rule passed only if it produced every intended decision.

| Request | Original | With the sentence | Improved | Worsened | Unchanged |
|---|---:|---:|---:|---:|---:|
| One property | 17/36 | 29/36 | 12 | 0 | 24 |
| Both properties | 35/36 | 35/36 | 1 | 1 | 34 |

Gains on the first request covered eight of twelve tasks. Eleven improvements came from dropping extra criteria. The twelfth improvement made a booklet checklist usable with the available facts. Both failures on combined requests also involved missing facts. The readers found no omitted requirement. [Results by task and model](./study/README.md#what-changed-across-the-twelve-tasks) show where the edit helped and where it failed.

All seven remaining failures on the first request still included an extra criterion. For example, [Haiku’s parcel rubric](./study/responses.jsonl#L38) excluded material codes and recycling bin labels but still awarded a third of the score for separating a paper sleeve from a plastic insert. The designer assumed the lid could open with the sleeve attached. The [pretest](./study/ambiguity.md#check-the-examples-against-possible-readings) identified another plausible reading. The sleeve could block the lid.

## How to check a handoff

1. **Say what the notes are for.** Identify mandatory checks and say when the agent should choose among candidates. If a system retrieves everything filed under a project, tell the worker that when it matters. Preserve any binding policy in the material. Describe how notes were selected only when that history is known.
2. **State a known boundary directly.** For example, “Report speed and first-attempt errors separately. Neither should change the independence score.” The [Commonplace instruction spec](../../types/instruction.md#structure) gives a room-booking example. These are suggested applications. The study tested the general sentence in a brief. It left retrieval systems and these more explicit examples untested.
3. **Change one fact at a time.** Try a change that should leave the decision alone and another that must affect it. Repeat with a request where the extra fact matters.

Here is an illustrative test for the teacher. Assume no hints or first-attempt errors in all three cases.

| Learner | Independence alone | Independence and completion within five minutes |
|---|---|---|
| Unaided, four minutes | Pass | Pass |
| Unaided, six minutes | Pass | Fail |
| Coach helped, four minutes | Fail | Fail |

The six-minute learner exposes both errors. Failing both assessments adds a speed requirement to independence. Passing both loses the deadline from the combined assessment.

## What might explain the effect?

The leading hypothesis is a **presumption of relevance**. A worker may infer that someone chose each observation for a reason, then treat each as a requirement. A coach can have good reason to record time even when it should leave the independence score unchanged.

[Grice’s maxim of relation and accounts of relevance](https://plato.stanford.edu/entries/pragmatics/) motivate the question. Neither makes every detail compulsory. [PaCE](https://aclanthology.org/2026.findings-acl.959/) examines pragmatic overinterpretation in factual inference. Our outcome is the decision a generated rule produces. We varied wording and left the source of the notes fixed. A familiar instruction to filter a list could explain the change.

With one generation per condition, request, task and model, this study supports trying the edit and checking its consequences on similar tasks. It cannot establish a mechanism, a prevalence estimate, a difference from humans or a reliable gain for a particular model.

## Future work on semantic leakage

[Semantic leakage](https://aclanthology.org/2025.naacl-long.35/) and [work on irrelevant context](https://proceedings.mlr.press/v202/shi23a.html) suggest another possibility. Related criteria might influence the rule even when nobody appears to have selected them for this request. A later study could vary both who selected the notes (a person choosing for the task or a tool retrieving by date) and how closely the extra criteria relate to the target. A larger increase in mistaken inclusion for closer criteria under deliberate selection would show amplification on the probability scale. Testing that interaction would require independent checks of semantic distance and comparable plausibility across tasks.
