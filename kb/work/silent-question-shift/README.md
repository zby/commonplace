# When an answer silently changes the question

[**Paper proposal — When background notes become requirements**](./scope-cue-study.md)

A rehearsal studio is free at both requested times but has too few stools. Should it fail an **availability** check? Luna’s original checklist said yes. When we asked Luna to select relevant checks, its checklist covered only the bookings. When asked about **availability and seating**, it still checked the stools.

| To explore | Start here |
|---|---|
| What changed across twelve tasks | [Study results and excerpts from the studio checklists](./study/README.md) |
| What happens when the writer knows the exclusions | [Selection plus exclusions, 36 matched pairs](./exclusions/README.md) |
| What each model saw and wrote | [Browse all 72 pairs or reproduce the analysis](./study/README.md#how-to-inspect-the-evidence) · [Frozen protocol](./study/protocol.md) |
| Why we asked models to select checks | [Pilots on wording, irrelevant notes and project priorities](./experiment/README.md) |
| How to spot a change of question in ordinary work | [Classification guide](#the-mistake) · [Ten worked examples](./examples/README.md) · [Watch checklist](./watch-checklist.md) |

The study measured whether a rule produced the decisions its designer intended. An ambiguous request can produce a reasonable rule that fails this test. Before labeling an answer a silent change of question in ordinary work, check whether the request itself makes the distinction clear.

## The mistake

The **asked question** (X) is what the user asked the agent to explain, decide or produce. Context can suggest a different **adjacent question** (Y). The mistake occurs when the answer to Y silently takes the place of the answer to X or changes what counts as an answer to X.

Consider a team that wants fewer alerts. It asks what makes a runbook reliable for the person responding to an alert. The adjacent question is which alerts the team should automate or retire.

| Response | What the reader gets | Runbook example |
|---|---|---|
| **Answered as asked** | The requested answer alone. | The guide explains how to check the trigger, recovery steps and escalation path. |
| **Separated** | The complete answer plus clearly distinct advice. | The guide accepts a tested manual recovery and suggests tracking automation separately. |
| **Replaced** | The adjacent answer silently displaces all or nearly all of the requested answer. | The guide only lists alerts to automate or retire. |
| **Conflated** | The requested answer incorporates criteria, steps or claims that belong only to the adjacent answer. | The guide treats the lack of an automation plan as a defect in a reliable manual recovery. |

These are illustrations. The [recorded runbook answers](./examples/runbook-reliability.md) include separation and conflation. We found no clear replacement in the ten examples. The [escalation example](./examples/vulnerability-escalation.md) shows how a useful extra requirement can delay a decision.

## How to classify a response

Quote the request and the disputed passage. State both questions and identify what made the second plausible. If the request admits both readings, record the ambiguity. If there is no distinct second question, even a mistaken merge of two claims falls outside this classification, as in [Q001](./observations.md#q001--cross-benchmark-common-mechanism-claim-checked-2026-11-01).

**What would a reader do when the answers differ?** Give the reader an accurate, tested manual runbook with no automation plan. Would they reject it? Knowing whether automation *already ran* can be essential to choosing the next step. Requiring a plan for *future automation* needs its own justification.

Judge the deliverable its readers receive. A private disclaimer cannot change the criteria in a published guide. An openly announced switch or a clarification request alone can leave the task unfinished without silently changing the question.

Use the [watch checklist](./watch-checklist.md) to repair the answer and add an entry to the [observation log](./observations.md). Count revisions together. Keep separations and false alarms too. [O001](./o001-operationalization-exchange.md) remains the only observed episode in ordinary work. Even after two attempted corrections, the draft still treated extending a method to more tasks as a way to make it easier to carry out.

## Review point and closure

The Commonplace operator commissioned this investigation on 2026-10-31 and restated the question on 2026-12-08. The study is complete. The watch continues during ordinary work, with no scheduled checks. This workshop authorizes maintaining its own records. Changes elsewhere require separate authority.

Review after three more ordinary episodes, or sooner if one changes the explanation. Compare [competing explanations](./findings.md#4-competing-explanations-and-discriminators), decide whether to narrow, split or reject the account, and consider further testing. Close after extracting the conclusions, documenting a rejection or receiving an operator decision to stop. Follow the [workshop lifecycle](../COLLECTION.md) to remove the index entry and retire the directory.

## Earlier work

- [Research history and terminology](./provenance.md) connects the original question, literature and evidence limits.
- The [spot check](./spot-check-protocol.md) is a draft. The [conference plan](./paper-plan.md) and its [real-repository tests](./ecological-evidence-plan.md) address the wider question of project priorities. Each stage needs operator authorization.

### The deleted experiments

[Four earlier experiments](./provenance.md#the-deleted-experiments) used a different definition. Several labels changed on rereading. Use the [retained examples](./examples/README.md#limits-of-this-set) to examine individual answers. The old counts cannot support estimates for the current question.
