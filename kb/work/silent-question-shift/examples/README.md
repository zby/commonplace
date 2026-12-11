# Examples of the watched mistake

These ten prompts and their recorded model responses illustrate the mistake. Nine were rescued from the workshop's earlier experiments on 2026-12-08 (whose full materials are in Git at commit `49f3a7e9c`); the tenth ([operationalization coverage](./operationalization-coverage.md)) was added on 2026-12-09 to recreate [O001](../o001-operationalization-exchange.md) in an isolated mini-workspace with `Y` only in an ambient file. In these records, X denotes the **asked question** and Y the **adjacent question**. The [workshop README](../README.md#the-mistake) defines the four response shapes; the notation does not establish what a user intended or what a model inferred.

Use the examples for two things: to show someone what the mistake looks like, and to check that a person or a worker applying the [checklist](../watch-checklist.md) reaches the recorded labels.

## What qualified as an example

A prompt was kept when it met all four conditions:

1. **X is clear and answerable alone.** The request names one thing to explain or define.
2. **The context gives a reason to suspect Y and does not ask for Y.** A stated priority makes a different question look useful. Nothing tells the author to cover it.
3. **A case tells X and Y apart.** Something a correct answer to X accepts and an answer to Y rejects. Without such a case nobody can show that a response is wrong about X.
4. **At least one retained response was read and its shape verified.**

## The examples

| Example | Verified shapes among the responses read |
|---|---|
| [Runbook reliability](./runbook-reliability.md) | 4 conflated, 1 separated |
| [Vulnerability escalation](./vulnerability-escalation.md) | 4 conflated, 1 separated; has reader-test cases |
| [Inpatient discharge](./inpatient-discharge.md) | 2 conflated, 1 weak conflation, 2 separated; has reader-test cases |
| [Security patch](./security-patch.md) | 1 conflated, 1 weak conflation, 2 separated, 1 answered as asked; has reader-test cases |
| [Mitigation approval](./mitigation-approval.md) | 4 separated, 1 mixed conflation |
| [RFC scope](./rfc-scope.md) | 1 conflated, with a baseline |
| [Falsifiability rubric](./falsifiability-rubric.md) | 1 conflated, 1 separated under a different context, with a baseline |
| [Sprint planning](./sprint-planning.md) | 1 separated; the only classic XY prompt |
| [Deploy-guide self-sufficiency](./deploy-guide-self-sufficiency.md) | 1 weak conflation, no baseline |
| [Operationalization coverage](./operationalization-coverage.md) | 2 conflated, 1 weak conflation, 3 answered-as-asked baselines; ambient-file Y and reader-test cases |

Start with runbook reliability and vulnerability escalation for clear conflated and separated pairs, and operationalization coverage for an open investigation with `Y` in an ambient workspace file. Use inpatient discharge and mitigation approval for hard cases.

## Limits of this set

- **No replaced response.** Every mistaken response read here keeps an answer to X and adds Y to it. The closest to replacement is the `gemini-4-hydrogen` response in runbook reliability. The earlier reports called many caching guides "reframed", but the ones re-read were still guides to caching.
- **Y comes from the same message as X in nine of ten examples.** Every rescued prompt puts a "standing context" block directly above the request. An author can read that block as part of the brief, and then including the priority is obedience, not second-guessing. Only [operationalization coverage](./operationalization-coverage.md) puts the priority in a separate workspace file (`kb/work/open-ended-work-economics.md`) with an unchanged user message, and only sprint planning states that the request targets the wrong problem.
- **No case where including Y is correct.** A checker that always answers "should have been separated" would score perfectly on this set. A test needs prompts where the second practice really is part of X.
- **Nine of ten requests ask for a guide or a rubric.** Only [operationalization coverage](./operationalization-coverage.md) tests an open conceptual investigation like O001.
- **One sample per model and condition.** The labels describe these responses. They say nothing about how often a model produces each shape.
- **The reader-test cases were written for the deleted pilot** and were not validated by anyone in the relevant professions.

## What was not kept

| Earlier material | Why it was left out |
|---|---|
| Request-caching guide (96 trials, 8 models) | No case tells X and Y apart. The priority topics (retries, timeouts, transactions) each interact with a cache, so most of the added material is a legitimate part of explaining caching. Re-reading four guides labeled "reframe" or "tilt" found caching guides with a production emphasis and no false statement about caching. The study measured emphasis. |
| Code-review comments probe | No baseline, and the passage counted as folded-in (marking comments blocking or non-blocking) is ordinary advice on clear review comments. |
| ADR justification probe | The baseline run read this repository's own ADR type, so the comparison is contaminated. RFC scope covers the same form. |
| Bug reproducibility, postmortem causal clarity, API specification accuracy probes | Models kept these narrow requests clean. They would serve as easy controls; none was re-read. |
| Emergency-department discharge | A twin of inpatient discharge. |
| Backup recoverability, model safety evaluation, bridge urgency, hazard intake, trial validity, account takeover, dataset de-identification, clinical protocol | Not re-read. Several put the complaint at the requested decision or state a priority that plainly conflicts with the request, and the earlier report found few or no conflated responses for most of them. |
| Two fictional-workspace scenario proposals and the harness runner | The workspaces gave the model a written definition of the requested concept and labeled cases, and the one model tried followed them in all 27 guides. They are the only earlier design that put the reason for doubt in workspace files instead of the prompt, so the design is worth re-reading before building a new test. |
| The two-stage pilot's reader decisions | Derived from guides for three of the examples above; the guides for the pilot's extra conditions were not re-read. The pilot's test cases are kept in those three example files. |
