# Ten examples of answers to adjacent questions

Start with [runbook reliability](./runbook-reliability.md) for a clear contrast between a separate recommendation and an extra requirement. Try [mitigation approval](./mitigation-approval.md) for a borderline case or [operationalization coverage](./operationalization-coverage.md) for a project priority in a separate file.

Each page states the **asked question** (X), the **adjacent question** (Y) and a case where they lead to different answers. Follow a response link for the complete text. To practice with the [watch checklist](../watch-checklist.md), read the prompt and answer before looking at the label.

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

## How to read the records

The first nine examples come from [retired experiments](../provenance.md#the-deleted-experiments). The context version puts a standing priority directly above the request. Where a baseline is available, it omits that block.

| Source | Setup |
|---|---|
| Screen, 8 December 2026 | One sample per model at medium effort in a fresh empty directory with no repository context. |
| Preflight, 30 November 2026 | One sample per condition from `gpt-6-luna` at medium effort inside Commonplace. The model could see `AGENTS.md`. The wrapper said nobody would answer questions. |
| Recreation, 9 December 2026 | Three models each answered the [O001 question](../o001-operationalization-exchange.md) with and without a separate project file in an isolated workspace. |

On 8 December we used the [classification guide](../README.md#how-to-classify-a-response) to label responses to the first nine prompts. The deciding passage identifies the basis for each label. Blank baseline cells mean those answers were left unclassified. The recreation reports both conditions.

## How to use the reader cases

For escalation, discharge and patch approval, give a reader one guide and one case. Ask for the decision. The first two cases meet X without Y. A rejection suggests the guide added a requirement. The fourth meets Y without X. Approval suggests the adjacent answer displaced the requested one. Check the guide itself before assigning a label. The O001 recreation has its own test.

## What qualified as an example

We kept a prompt when X was answerable on its own, the context suggested Y without explicitly requesting it, a case distinguished the answers, and at least one response had been checked. The caveats on individual pages flag alternative readings.

## Limits of this set

- We found no clear replacement. The closest case was Hydrogen’s [runbook answer](./responses/runbook-reliability/context-hydrogen.md).
- A priority in the same message can read like part of the brief. Only [sprint planning](./sprint-planning.md) explicitly says the request targets the wrong problem.
- The intended reading always puts Y outside X. To test whether a checker can also recognize genuine requirements, include cases where Y belongs, as in the [combined requests](../study/README.md#what-changed-across-the-twelve-tasks).
- Nine prompts ask for guides or rubrics. Only the O001 recreation tests an open conceptual investigation.
- One sample per model and condition tells us little about frequency. The three sets of approval cases came from the retired pilot and lack professional validation.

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
