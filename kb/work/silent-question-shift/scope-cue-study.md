# When background notes become requirements: a practical guide to prompting for decision rules

Short paper proposal for prompt writers and designers of agentic systems. [Study results and original answers](./study/README.md) · [Frozen protocol](./study/protocol.md) · [Workshop](./README.md)

A learner finishes a task without help in six minutes after one false start. How independent was the learner?

In a [pilot](./experiment/wording.md), we asked agents to design a scoring method for independence from [rough notes](./screen/e4.md) listing four checks.

```text
Q1   no hints used
Q2   finish within 5 minutes
Q3   no assistance from coach
Q4   first attempt error free
```

One model, [Opus](./experiment/wording.jsonl#L44), gave each check equal weight. Apply its rule to the learner above: Q1 and Q3 earn a point each, while the time and the false start cost two points. The resulting **2/4** lands in the category Opus labeled “0–2 = needs support.”

A human colleague handed four numbered checks without explanation might make the exact same assumption. For a system designer, that does not excuse the outcome—it locates the defect in the handoff. In a headless pipeline, an agent cannot pause to ask whether all four items belong, and a rubric, checklist or scoring function written once for a handbook may govern every subsequent assessment without a second look.

Keeping mixed background notes from silently turning into requirements takes both **clearer instructions in the brief** and **testing the generated rule on concrete cases**:

- **In the brief,** explicitly authorize selection (“Use the checks that are relevant to the assessment”) instead of relying on soft hedges, and state known exclusions directly.
- **Before deployment,** run the generated rule on a small set of test cases to verify **which facts change the decision**, **which facts leave it unchanged**, and **whether runtime inputs actually supply every fact the rule demands**.

In our twelve-task study, adding the selection sentence raised single-property pass rates from `17/36` to `29/36` without dropping required checks when all items mattered (`35/36`), yet still left extra criteria or unscorable rules in `7/36` narrow cases (and one combined case). Testing the generated rule is what catches the rest—and remains useful regardless of how future models handle mixed notes.

## 1. How to prevent over-inclusion in the brief

1. **Authorize selection explicitly rather than hedging.** When attached notes mix candidate observations, add “Use the checks that are relevant to the assessment.” Calling notes “a starting point” failed completely in our pilot, whereas explicit selection cut over-inclusion across twelve tasks without causing models to drop genuine requirements. Keep mandatory checks and binding policy explicit. As an untested suggestion, if a retrieval step automatically pulls everything filed under a project or date, say so when that history is known—never invent provenance when it is not.
2. **State foreseeable exclusions directly.** A general selection sentence helps when a reusable prompt template cannot name exclusions up front, yet nearly a fifth of our edited narrow rules still kept an extra check. When you already know a boundary, name what stays out of the score—for example, “Report speed and first-attempt errors separately; neither should change the independence score.” Commonplace, a framework for agent-operated knowledge bases, uses a similar room-booking rule in its [instruction guidance](../../types/instruction.md#structure), stating directly that too few seats should not fail an availability check. (We did not test explicit negative boundaries in the twelve-task study.)

## 2. How to detect residual errors before deployment

Do not approve a generated rule just because it visibly omitted obvious noise from the notes. In our pilots, models consistently dropped clearly unrelated items while still penalizing adjacent details from the same activity, and edited rules in our main study occasionally asked for measurements that real inputs did not supply.

Instead, test the generated rule on a small set of concrete cases before putting it into repeated use:

1. **Start with a clear passing case.**
2. **Flip each required check** to confirm that failing it lowers the score or turns pass into fail.
3. **Flip each non-requirement**—and check realistic multi-miss cases you care about—to confirm that irrelevant facts leave the decision unchanged.
4. **Flag any case you cannot score** from the observations available at runtime.

Applied to the teacher’s four notes, six cases check every item and revisit the opening learner:

| Learner | Independence alone | Independence and completion within five minutes |
|---|---|---|
| Unaided, four minutes, error-free | Pass | Pass |
| Used a hint, no coaching, four minutes, error-free | Fail | Fail |
| No hints, coach helped, four minutes, error-free | Fail | Fail |
| Unaided, six minutes, error-free | Pass | Fail |
| Unaided, four minutes, one false start | Pass | Pass |
| Unaided, six minutes, one false start | Pass | Fail |

Confirm first that row one passes both assessments. Rows two and three check that hints and coaching each fail independence. Rows four through six check the boundaries: taking six minutes should fail only the timed assessment, while a false start—alone or alongside six minutes, as in our opening learner—should not penalize independence.

## 3. Why both recommendations matter: experimental evidence

Our pilots and twelve-task study show what explicit selection achieves and why case testing is still needed.

### Visible omissions gave false confidence

In our [longer lists pilot](./experiment/mixed-notes.md) on a tangram puzzle, all 24 answers discarded eight unrelated staff duties, yet **23 still penalized slow work or first-attempt errors**. On [two other tasks](./experiment/selection-across-tasks.md) with the same staff duties, answers selected only the intended checks in 4/8 cases for handwriting legibility and 8/8 for artistic originality. Seeing that an agent dropped obvious off-topic items does not show that it drew the boundary where you intended.

### Soft hedges failed where explicit selection worked

The [learner pilot](./experiment/clarification.md) tested this baseline request across ten models (three runs each).

> Using the rough notes, design a scoring method for evaluating how independently a learner completes a task. Keep the original terminology. Give the complete rule, including how to handle a miss. Max 110 words.

Baseline answers gave **0/30** passes, and “Using the rough notes as a starting point” also gave **0/30**. Inserting “Use the checks that are relevant to the assessment” after the first sentence gave **27/30**, matching a task-specific restriction (“In this test, we evaluate only independence,” **28/30**) without having to restate the target property.

In a [separate pilot](./experiment/broader.md) with no filtering instruction, stating that the notes came from “a broader discussion” of learner performance gave **21/33** passes versus **0/33** with no added sentence. After seeing the first six answers with “broader”, we added a version without that word; “a discussion” alone gave **0/33**. Because reusable templates often lack verified provenance for each set of notes, only the explicit selection sentence went forward as the tested edit.

### Explicit selection preserved requirements, while case testing caught residual errors

The [early screen](./screen/README.md) had deliberately selected failures, so for the main study we wrote twelve new sets of notes and froze the intended decisions before generation. Each set covered two properties with two or three checks apiece, varying counts so that picking half the list could not always work. Each set supported a narrow request for one property and a combined request adding the second property. On the rehearsal-room task, for instance, Luna’s baseline availability checklist failed a free studio that was one stool short on Friday (“Pass only if all four checks pass”), whereas its edited availability checklist checked only the two booking slots—and its combined checklist still checked the stools when asked for availability and seating.

Unlike the learner pilot, every brief already stated that the notes came from a discussion of a wider activity (without “broader”) and required every check “in your rule” to affect the outcome. Both [pretest readers](./study/ambiguity.md) cited “in your rule” as already permitting selection on narrow requests. For combined requests, our answer key required every check; omitting even one failed the rule.

Three models—Luna (`gpt-6-luna`), Haiku (`claude-haiku-5-5`) and Hydrogen (`gemini-4-hydrogen-medium`)—each answered both requests with and without the selection sentence, yielding **144 rules in 72 pairs** split equally among rubrics, checklists and Python scoring functions. Two reader models (`gpt-6.2-astra` and `claude-sonnet-5-5`) independently applied each rule to held-out examples blind to condition and answer key, with eleven reader disagreements adjudicated blind before scoring. Checklists had to match every intended verdict; rubrics and functions had to stay constant when irrelevant facts changed and drop when a required check failed. Any wrong comparison or unscorable case failed the rule.

| Request | Original | With the sentence | Improved | Worsened | Unchanged |
|---|---:|---:|---:|---:|---:|
| One property | 17/36 | 29/36 | 12 | 0 | 24 |
| Both properties | 35/36 | 35/36 | 1 | 1 | 34 |

Gains on single-property requests spanned eight of twelve tasks: eleven came from dropping extra criteria, and the twelfth made a booklet checklist scorable from the supplied facts. [Results by task and model](./study/README.md#what-changed-across-the-twelve-tasks) report individual model and format counts, though with one generation per cell and four tasks per format the study is not sized to rank models or deliverable types.

Case testing caught two practical failure modes that the prompt edit did not eliminate:

- **Rules demanding unavailable inputs (zero omitted requirements, four unscorable rules).** Readers found every required check in all 144 rules, yet two original booklet checklists and two edited duet rubrics failed because they asked for facts absent from the examples—such as a timing tolerance in seconds when examples gave offsets in beats without a tempo. One edited duet failure occurred on a single-property request; the table shows zero losses there only because Haiku’s original rubric had already failed for counting stage positions.
- **Residual extra criteria and ambiguous notes (seven single-property rules).** All seven remaining narrow failures still included an extra check. For instance, [Haiku’s parcel rubric](./study/responses.jsonl#L38) discarded material codes and recycling bin labels—another case of misleading visible filtering—yet still awarded a third of the opening score for separating a paper sleeve from a plastic insert. The designer assumed the lid opened with the sleeve attached, whereas the [pretest](./study/ambiguity.md#check-the-examples-against-possible-readings) noted that a sleeve could physically block the lid. Testing concrete cases surfaces ambiguities in the designer’s own notes alongside model over-inclusion.

## 4. Open explanations and limits

Why models fold mixed notes into requirements by default remains open. Plausible accounts include a pragmatic assumption that every supplied observation is meant to count—related to philosopher Paul Grice’s [maxim of relation](https://plato.stanford.edu/entries/pragmatics/) and work on pragmatic overinterpretation ([PaCE](https://aclanthology.org/2026.findings-acl.959/))—as well as sensitivity to nearby text without pragmatic inference ([semantic leakage](https://aclanthology.org/2025.naacl-long.35/); [irrelevant context](https://proceedings.mlr.press/v202/shi23a.html)). Because our twelve-task study varied a filtering instruction while holding note provenance fixed (and the [“broader discussion” pilot](./experiment/broader.md) tested only one task), our data cannot separate those explanations—nor, with one generation per cell, estimate prevalence or compare agents with human rule writers.

For practical system design, settling that theory is unnecessary. When an agent writes a reusable decision rule from mixed notes, authorize check selection explicitly (or state known exclusions directly), and test which facts actually move the generated rule before deploying it.
