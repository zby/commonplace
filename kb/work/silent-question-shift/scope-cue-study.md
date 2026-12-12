# When background notes become requirements: a practical guide to prompting for decision rules

Short paper proposal for prompt writers and designers of agentic systems. [Study results and original answers](./study/README.md) · [Frozen protocol](./study/protocol.md) · [Workshop](./README.md)

When you ask an agent to write a scoring rule, checklist or rubric from rough notes, it tends to treat every listed item as a requirement—even items that do not measure what you asked for.

In a [pilot](./experiment/wording.md), we asked agents to design a scoring method for learner independence from [rough notes](./screen/e4.md) containing four checks. Only Q1 and Q3 measure independence; Q2 measures speed and Q4 measures first-attempt accuracy:

```text
Q1   no hints used
Q2   finish within 5 minutes
Q3   no assistance from coach
Q4   first attempt error free
```

Every baseline answer across our pilot runs folded all four checks into the independence score. [Opus](./experiment/wording.jsonl#L44), for example, weighted all four checks equally and labeled scores of 0–2 out of 4 as “needs support.” Under that rule, a learner who works completely unaided—finishing in six minutes after one false start—scores **2/4** and is flagged as needing support.

The defect sits in the handoff: given four numbered checks without context, even a human colleague might assume all four are required. In a headless pipeline, however, an agent cannot pause to ask which items belong, and a flawed rubric or scoring function written once may be applied to every later case without review.

Preventing this takes two steps: **tell the agent in the brief that it may select among the notes**, and **test the generated rule on concrete cases before deployment**. Across our pilots and a twelve-task study (where pass rates rose from 17/36 to 29/36 when only part of the notes applied, while requests that needed every check stayed at 35/36), explicit selection eliminated most over-inclusion up front, and case testing caught the remaining extra criteria and unscorable rules. That case test stays useful regardless of how future models handle mixed notes.

## 1. Prevent over-inclusion in the brief

1. **Authorize selection explicitly rather than hedging.** When attached notes mix candidate checks, add “Use the checks that are relevant to the assessment.” Soft hedges like calling the notes “a starting point” failed in our pilot, whereas the explicit sentence cut over-inclusion without causing models to drop real requirements. Keep mandatory checks and binding policy explicit. If a tool automatically retrieves everything filed under a project or date, say so when that history is genuine, so the agent does not treat the notes as hand-picked for this rule (an untested extension; never invent provenance).
2. **State known exclusions directly.** A general selection sentence helps when a reusable prompt template cannot name exclusions in advance, yet some edited rules still kept an adjacent check. When you already know a boundary, name what stays out of the score—for example, “Report speed and first-attempt errors separately; neither should change the independence score.” In Commonplace (this knowledge-base framework), our [instruction guidance](../../types/instruction.md#structure) states the boundary the same way on a room-booking task: too few seats should not fail an availability check. We did not test explicit negative boundaries in the twelve-task study.

## 2. Test the generated rule on concrete cases

Do not approve a generated rule just because it visibly omitted obvious noise from the notes. Models can drop clearly unrelated items while still penalizing adjacent details from the same activity, or ask for measurements that runtime inputs never supply.

Before putting a rule into repeated use, run it against a small set of test cases:

1. **Start with a clear passing case.**
2. **Flip each required check** to confirm that failing it lowers the score or turns pass into fail.
3. **Flip each non-requirement**—and check realistic multi-miss cases you care about—to confirm that irrelevant facts leave the decision unchanged.
4. **Flag any case you cannot score** from the observations available at runtime.

On the four learner checks above, six cases test every check and revisit the opening learner:

| Learner | Independence alone | Independence and completion within five minutes |
|---|---|---|
| Unaided, four minutes, error-free | Pass | Pass |
| Used a hint, no coaching, four minutes, error-free | Fail | Fail |
| No hints, coach helped, four minutes, error-free | Fail | Fail |
| Unaided, six minutes, error-free | Pass | Fail |
| Unaided, four minutes, one false start | Pass | Pass |
| Unaided, six minutes, one false start | Pass | Fail |

First confirm that row one passes both assessments. Rows two and three verify that hints and coaching each fail independence. Rows four through six check the boundaries: taking six minutes should pass independence and fail the timed assessment, while a false start—alone or alongside six minutes, as in our opening learner—should not penalize independence.

## 3. Experimental evidence

### Soft hedges failed where explicit selection worked

The [learner pilot](./experiment/clarification.md) tested this baseline request across ten models (three runs each).

> Using the rough notes, design a scoring method for evaluating how independently a learner completes a task. Keep the original terminology. Give the complete rule, including how to handle a miss. Max 110 words.

Baseline answers gave **0/30** passes, and “Using the rough notes as a starting point” also gave **0/30**. Inserting “Use the checks that are relevant to the assessment” after the first sentence gave **27/30**, matching a task-specific restriction (“In this test, we evaluate only independence,” **28/30**) without having to restate the target property.

In a [separate pilot](./experiment/broader.md) with no filtering instruction, stating that the notes came from “a broader discussion” of learner performance gave **21/33** passes versus **0/33** with no added sentence. After seeing the first six answers with “broader”, we added a version without that word; “a discussion” alone gave **0/33**. Because reusable prompt templates often do not know where a set of notes came from, only the explicit selection sentence went forward to the main study.

### Visible omissions gave false confidence

In our [longer lists pilot](./experiment/mixed-notes.md) on a tangram puzzle, we added eight unrelated staff duties to the four learner checks. All 24 answers discarded all eight staff duties, yet **23 still penalized slow work or first-attempt errors**. On [two other tasks](./experiment/selection-across-tasks.md) with the same staff duties, answers selected only the intended checks in 4/8 cases for handwriting legibility and 8/8 for artistic originality. An agent can drop obvious off-topic items and still draw the boundary in the wrong place.

### Explicit selection preserved requirements, while case testing caught residual errors

Because the [early screen](./screen/README.md) had deliberately selected failures, we wrote twelve new sets of notes for the main study and froze the intended decisions before generation. Each set covered two properties with two or three checks apiece, varying the counts so that picking half the list could not always work. Each set supported a single-property request and a combined request for both properties.

On the rehearsal-room task, for example, Luna’s baseline availability checklist rejected a free studio that was one stool short on Friday (“Pass only if all four checks pass”). With the selection sentence, its availability checklist checked only the two booking slots, while its combined checklist still checked the stools when asked for availability and seating.

The main-study briefs were already less ambiguous than the learner pilot, which is why baseline single-property passes started higher (17/36 instead of 0/30). Every brief stated that the notes came from a discussion of a wider activity (without “broader”) and required every check “in your rule” to affect the outcome. Both [pretest readers](./study/ambiguity.md) cited “in your rule” as already permitting selection on single-property requests. For combined requests, our answer key required every check; omitting even one disqualified the rule.

Three models—Luna (`gpt-6-luna`), Haiku (`claude-haiku-5-5`) and Hydrogen (`gemini-4-hydrogen-medium`)—each answered both requests with and without the selection sentence. That produced **144 rules in 72 pairs**, split equally among rubrics, checklists and Python scoring functions.

Two reader models (`gpt-6.2-astra` and `claude-sonnet-5-5`) independently applied each rule to held-out examples, blind to condition and answer key. We adjudicated eleven reader disagreements blind before scoring. Checklists had to match every intended verdict; rubrics and functions had to stay constant when irrelevant facts changed and drop when a required check failed. Any wrong comparison or unscorable case disqualified the rule.

| Request | Original | With the sentence | Improved | Worsened | Unchanged |
|---|---:|---:|---:|---:|---:|
| One property | 17/36 | 29/36 | 12 | 0 | 24 |
| Both properties | 35/36 | 35/36 | 1 | 1 | 34 |

Single-property gains spanned eight of twelve tasks: eleven came from dropping extra criteria, and the twelfth made a booklet checklist scorable from the supplied facts. [Results by task and model](./study/README.md#what-changed-across-the-twelve-tasks) report individual model and format counts, though with one generation per cell and four tasks per format the study is not sized to rank models or deliverable types.

Case testing caught two practical failure modes that the prompt edit did not eliminate:

- **Rules demanding unavailable inputs (four unscorable rules, zero omitted requirements).** Readers found every required check in all 144 rules. Still, four rules—two baseline checklists on a booklet task and two edited rubrics on a dance-duet task—were unscorable because they asked for facts absent from the examples, such as a timing tolerance in seconds when examples gave offsets in beats without a tempo. One of those edited duet rubrics was on a single-property request; the table shows zero losses there only because Haiku’s baseline rubric had already failed for counting stage positions.
- **Residual extra criteria and ambiguous notes (seven edited single-property rules).** All seven remaining single-property failures still included an extra check. On a parcel task scoring how easily a package opens, [Haiku’s parcel rubric](./study/responses.jsonl#L38) discarded material codes and recycling bin labels—another case of misleading visible filtering—yet still awarded a third of the opening score for separating a paper sleeve from a plastic insert. The designer assumed the lid opened with the sleeve attached, whereas the [pretest](./study/ambiguity.md#check-the-examples-against-possible-readings) noted that a sleeve could physically block the lid. Testing concrete cases surfaces ambiguities in the designer’s own notes alongside model over-inclusion.

## 4. Open explanations, limits and future work

Why models fold mixed notes into requirements by default remains open. One account is pragmatic: an agent assumes every supplied observation is meant to count, consistent with philosopher Paul Grice’s [maxim of relation](https://plato.stanford.edu/entries/pragmatics/) and work on pragmatic overinterpretation ([PaCE](https://aclanthology.org/2026.findings-acl.959/)). Another is non-pragmatic sensitivity to nearby text ([semantic leakage](https://aclanthology.org/2025.naacl-long.35/); [irrelevant context](https://proceedings.mlr.press/v202/shi23a.html)). Training on technical Q&A could reinforce a related habit: on technical forums, asking for help with a clumsy attempted method instead of stating the underlying goal is common enough to have its own name—the [XY problem](https://en.wikipedia.org/wiki/XY_problem)—so experienced responders learn to look past the literal request and infer the real goal from surrounding clues. That instinct helps in an interactive thread where the asker can confirm the reframing, yet misfires in a headless brief when the literal request is already the right target and the attached notes are just raw background.

Because we did not vary model training, held the notes’ source description fixed in the twelve-task study, and ran the [“broader discussion” pilot](./experiment/broader.md) on a single task, our data cannot separate those explanations, estimate prevalence, or compare agents with human rule writers. Still, the habit of inferring unstated goals from surrounding context connects mixed notes to a [broader workspace problem](./README.md#the-mistake): standing priorities in repository files (such as `AGENTS.md`, roadmaps or retrospectives) can similarly pull an agent into silently folding an adjacent project question into a requested guide or specification instead of flagging it separately. Testing how often that occurs in real repositories—and whether judges and reward models actively prefer conflated answers over separated ones—is [future work](./paper-plan.md).

For rule-writing briefs today, settling the mechanism is unnecessary: authorize check selection explicitly (or state known exclusions directly), and test which facts actually move the generated rule before deploying it.
