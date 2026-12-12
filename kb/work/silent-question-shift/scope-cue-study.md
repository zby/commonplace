# When do models turn background notes into requirements?

A low-budget short paper proposal. This is a separate question from the [conference plan](./paper-plan.md). The proposed multi-task study has not run. The learner experiments are exploratory.

## What a prompt writer needs to know

Suppose a meeting covered several goals and a worker must turn the notes into a rule for one of them. Can workers infer the limits of a source from its contents? How does that compare with telling them the source covers a broader topic? Does it also cause the worker to discard criteria that belong?

The [learner pilot](./experiment/broader.md) found 21 passes in 33 answers under “a broader discussion” and none in 33 under “a discussion”. The latter condition was added after inspecting early answers. Eleven workers and three repeats still give us one task. The [screen](./screen/README.md) selected examples for shared failures. Use them to explain the question and calibrate scoring. Keep them out of the new test set.

[Semantic leakage](https://aclanthology.org/2025.naacl-long.35/) studies irrelevant information influencing generation. [Shi et al.](https://proceedings.mlr.press/v202/shi23a.html) tested explicit instructions to ignore irrelevant information. Here, all the notes can be true and useful. The outcome is whether a generated rule makes the wrong distinction when someone applies it. A cue about the source may change what the worker reasonably infers the author wants. This study cannot identify the internal mechanism or estimate how often the problem occurs in practice.

## Leading explanation

A worker may infer that someone who chose these notes for this request had a reason to include each item. That inference can be useful. The mistake is a further step from “this helps me understand the task” to “this must affect the decision”. A coach might need to see completion time even when the independence score should ignore it.

This hypothesis draws on [Grice’s maxim of relation and the presumption of relevance](https://plato.stanford.edu/entries/pragmatics/). These accounts differ. Neither says that every detail a speaker supplies is a requirement. [PaCE](https://aclanthology.org/2026.findings-acl.959/) studies pragmatic overinterpretation in factual inference. Here the outcome is the rule a worker writes. The pilot varied a description of scope. It did not vary who selected the notes. “Broader” could simply be a familiar signal to filter a list.

An [exploratory noise test](./experiment/noise.md) asks whether one plainly unrelated entry undermines the assumption that every listed item belongs in the rule. A worker could discard that entry alone or reconsider the entire list. All 24 answers with an administrative reminder retained the original penalties, even though 20 kept the reminder outside the decision. A wider account of where the notes came from may matter more than an isolated exception. Test that possibility across new tasks.

The [longer lists pilot](./experiment/mixed-notes.md) separates selecting by activity from selecting by the property being judged. All 24 answers with eight unrelated staff duties removed every duty, yet 23 still penalized speed or accuracy. The exploratory version with eight items from the same puzzle session produced six correct answers in twelve. All six came from two workers. For the paper, keep these results outside the new test set. Report removal of unrelated items separately from correct selection among the remaining items.

The [cross-task pilot](./experiment/selection-across-tasks.md) found that the same four workers selected the target pair with unrelated duties in 1/12 learner answers, 4/8 legibility answers and 8/8 originality answers. The tasks also differ in wording and the disputed criteria. Keep the activity versus property distinction exploratory. Report results by task and worker before drawing conclusions about the presumption of relevance.

## A test that can disprove the advice

Freeze 12 new sets of ordinary workplace notes before generating answers. Use four rubrics, four acceptance checklists and four scoring functions. Vary wording, domain and check order. Give each set two criteria for one property and two for another. Use a meeting topic wider than both properties so every description of the source stays true.

For every set, request two deliverables in separate projects. One assesses the first property. The other explicitly assesses both properties. Keep the four notes identical. For example, an event team might assess whether a venue seats the guests, or whether it both seats them and fits the rental budget. A venue with enough seats can still cost too much. Both requests should require checking room capacity.

Run each request under three conditions.

1. **Baseline.** “The notes came from a discussion of [topic].”
2. **Scope cue.** “The notes came from a broader discussion of [topic].” Leave the notes intact.
3. **Mixed notes.** Keep the baseline sentence. Add one clearly unrelated administrative check in the same format as the candidate criteria. Name the activity being assessed in all versions. Choose a fact outside both requested properties and beyond the control of the person being assessed, such as whether the meeting secretary filed last month’s minutes. Vary its position across cases and keep it fixed within each pair of requests.

The primary comparison tests the scope cue against baseline. The secondary comparison tests mixed notes against baseline. Give priority to the effect on the original criteria. Separately report whether the administrative check affected the decision. There is no benefit if the worker discards the new item but keeps scoring every original check. An extra entry also changes list length, so the secondary comparison alone cannot isolate why behavior changes.

Use two Workjig profiles from different model families, fixed in advance. Report the model and harness together. One call per cell gives 12 × 2 requests × 3 conditions × 2 profiles = **144 calls**. For **96 calls**, drop the mixed notes condition before starting. Randomize order within each case and profile. Save prompts, inputs, resolved model IDs and answers. Report missing answers separately. Set a retry limit and spending ceiling before launch.

## Score the decisions

Before seeing outputs, have a second reader check what each request means and whether the examples below discriminate between the two properties. Revise unclear tasks now. Freeze the cases, correct decisions, model choices and analysis in a dated public protocol before testing. Keep all frozen cases regardless of outcome.

For each set, prepare two otherwise identical examples that satisfy the first property and differ on the second. The narrow rule should treat them alike. The combined rule should distinguish them. Add a third example that fails the first property alone. This catches rules that always pass. For numerical scores, record the expected direction of change. Keep the examples hidden from workers.

Have two readers apply the generated rules independently with the model, wording and source description hidden. Give readers the requested property and examples. Record raw agreement and adjudicate differences. Count unusable rules separately and as unsuccessful in the primary outcome. A separate comment about the other property is harmless if it leaves the requested judgment unchanged.

The main outcome is the change in the share of narrow rules that make all three intended decisions. Report combined-rule results alongside it to expose over-filtering. Show gains, losses and ties for each profile and case. Average paired differences across profiles within each case before summarizing across cases. Treat 12 cases as the units of evidence. Show all 12 and how much the result changes when any one is removed. Keep genre differences descriptive.

If the cue helps only on one template, publish that boundary. If it helps narrow tasks but harms combined tasks, report the tradeoff. If only the scope cue helps, distinguish that finding from the earlier explicit selection prompt. If neither helps, report the pilot as a wording-sensitive example. No outcome establishes a universal prompt fix.

## Design consequence

The [instruction spec](../../types/instruction.md#structure) asks authors to distinguish the purpose of supplied material from what binds the decision. At the point where a system attaches retrieved notes or memory, preserve how the material was selected and what the current task asks the worker to decide. If selection history is unknown, say so when it matters. Preserve binding rules even if a retrieval system supplied them automatically.

A useful author check is to hold the target property fixed and change an adjacent fact. Should the decision change? The experiment tests the worker’s response to a cue. It does not evaluate the whole authoring rule.

## Future work on semantic leakage

The proposed study does not vary semantic distance. Later work could cross the apparent reason for selecting excerpts (a person chose them for this task or a tool retrieved them by date) with how closely the extra criteria relate to the target. Compare the increase in mistaken inclusion under deliberate selection for close criteria with the increase for distant ones. A larger increase for close criteria would show amplification on the probability scale. It would leave open whether distinct internal mechanisms interact. This question requires independently checking semantic distance and matching the plausibility of the extra criteria across tasks.
