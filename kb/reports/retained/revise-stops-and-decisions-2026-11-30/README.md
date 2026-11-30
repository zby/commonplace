# Where revise and rewrite runs stopped, 2026-11-30

Eight full revisions ran on seven note paths. **All eight left work to continue.** One automatically published a grounding correction before asking about a wording proposal. Two narrower revise runs completed and published automatically, one applying an approved wording change and the other executing a fixed readability plan. A second fixed-plan start has no recorded outcome.

**The operator approved two of three edit proposals** across two notes. All came from the `abstractions` pass. For the rejected proposal, the operator preferred a different wording for reuse of answers to sub-questions. There were no `plain-wording` proposals and no operator votes on review findings. The five criterion fixes that reached a candidate provide evidence of execution. Only one reached publication, and none has a later full review on the edited text.

- [Pass and criterion tables](./pass-and-criterion-tables.md) give all planned entries, the five criteria that received fixes, and the consecutive-run comparison.
- [Stops and failures](./stops-and-failures.md) gives the assessor’s proposed route at each plan stop, the outstanding claim questions, the warning hold, and the edits between the held and published rewrite.
- [Rejections and deferrals](./rejections-and-deferrals.md) gives the complete proposal decisions, including the alternative the operator used and the fate of each approval.

## Population and cutoff

The extraction closed on **2026-11-30 at 14:20:34 UTC**, when the local decision listing was captured. The main repository HEAD was `4cb61d34b927e14e74d1306e0bc84066ab42e10a`. This identifies the inspected code. The workflow evidence came from local working files. The latest included start was at 13:49:02 UTC that day. Another full run started at 14:21:18 UTC and falls after the cutoff.

| Workflow | Starts | Distinct note paths at start | Earliest UTC start | Latest UTC start |
| --- | ---: | ---: | --- | --- |
| revise | 11 | 7 | Nov 24 13:14:04 | Nov 30 13:15:32 |
| rewrite | 1 | 1 | Nov 30 13:49:02 | Nov 30 13:49:02 |
| **Union** | **12** | **7** | **Nov 24 13:14:04** | **Nov 30 13:49:02** |

The archive-size note had both a full revision and a rewrite. Notes are counted by their recorded path, including one in `kb/work/`. Counts cover the active workflow families in `kb/workflow-state/data/current/` only. The separate historical tree beside `current/` is outside the population. The decision listing contained zero retired full-pass operator records, packet entries or fix-report entries within the requested tree.

## How revise runs ended

The outcome columns describe the originating run. The publication columns count ledger entries per run through the cutoff. A run can publish and still need continuation.

| Revise mode | Starts | Completed | Needs continuation | Failed | No report | 0 publications | 1 publication | 2 publications |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| full | 8 | 0 | 8 | 0 | 0 | 7 | 1 | 0 |
| quick | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| answers | 1 | 1 | 0 | 0 | 0 | 0 | 1 | 0 |
| fixed-plan | 2 | 1 | 0 | 0 | 1 | 1 | 1 | 0 |
| triage | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| **Total** | **11** | **2** | **8** | **0** | **1** | **8** | **3** | **0** |

### Full runs by principal stopping point

Each full run appears once here. A plan stop, a proposal wait or a held candidate takes precedence over accompanying claim questions. The next table counts those accompanying items as well.

| Principal ending | Runs | What remained |
| --- | ---: | --- |
| Completed hands-off with zero stops | 0 | — |
| Assessor stopped the plan | 3 | Evidence or scope decisions before selecting an edit |
| Per-item proposals | 2 | Both asked about abstractions before a readability pass |
| Held candidate | 1 | Description length warning after four criterion fixes |
| Claim questions alone | 2 | Both selected no edit pass |
| Interactive entry as principal ending | 0 | — |
| Failed | 0 | — |
| **Total** | **8** | |

### All continuation items

The eight continuation files contain 16 items. Every nonzero kind occurred at most once in a run, so these counts also give the number of affected runs. A continuation describes what was left at the time, including work that later received an answer.

| Kind | Items | Evidence in this population |
| --- | ---: | --- |
| claim-questions | 7 | Two alone, five accompanying another stopping point |
| plan-stop | 3 | One answers file each |
| proposals | 2 | Both `abstractions`, zero `plain-wording` |
| direct-entry | 2 | `readability-and-flow` left behind the two proposal waits |
| held-candidate | 1 | Revise validation warning |
| stale-reviews | 1 | One reminder covering 44 stale results after a publication |
| findings | 0 | No triage continuation |
| failure | 0 | No recorded failure continuation |
| interactive-entry | 0 | No plan entry routed to the interactive path |
| fix-entry | 0 | No pending criterion fix |
| per-item-entry | 0 | No unexecuted per-item entry awaiting another step |
| **Total** | **16** | |

## What happened to the five answers files

The unit here is a distinct originating answers file. A held candidate is a separate publication decision. “Applied” requires a consuming run naming the file and an applied pass. “Recorded” means a kept copy in the originating run without a consuming run. The kept JSON has the same schema on both routes. Matching the origin and the consumer distinguishes them here.

| File kind | Decided and applied by a run | Decided and recorded only | Pending | Overtaken | Total |
| --- | ---: | ---: | ---: | ---: | ---: |
| Plan stop | 0 | 0 | 1 | 2 | 3 |
| Abstractions proposals | 1 | 1 | 0 | 0 | 2 |
| **Total** | **1** | **1** | **1** | **2** | **5** |

The credit-assignment file was applied by run `20261125T045238Z`. The note-value file, with one rejection and one approval, was kept in its originating run. Its episode records the agreed alternatives being applied by hand. The continuation file still describes the original wait in both cases.

The CLI computes “overtaken” if the note path is gone or its bytes differ from what the run last published or started with. The bloat note's original path was gone. The base-competences note still existed with a different text. These observations account for two overtaken plan stops and the one overtaken revise hold. No operator answer is inferred from a hash mismatch.

## Per-item acceptance and finding triage

“Fresh” excludes items with `carried-from`. The CLI already deduplicates identical kept copies by origin and text hash. The approval rate divides approvals by decided items (approved + rejected + deferred). Fresh and total rates coincide here. A dash means a zero denominator.

| Pass | Population | Approved | Rejected | Deferred | Pending | Overtaken | Items | Approval rate |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| abstractions | Fresh | 2 | 1 | 0 | 0 | 0 | 3 | 2/3 (66.7%) |
| abstractions | All | 2 | 1 | 0 | 0 | 0 | 3 | 2/3 (66.7%) |
| plain-wording | Fresh | 0 | 0 | 0 | 0 | 0 | 0 | — |
| plain-wording | All | 0 | 0 | 0 | 0 | 0 | 0 | — |

There were **zero finding decisions and zero unanswered finding files**. A ranking of criteria by operator approval, rejection or deferral therefore has no entries. The five executions of `fix-strategy-taxonomy` covered five different criteria. Grounding alignment was the only one whose edit was published. The other four were applied to the same unpublished candidate.

## Publications and rewrite outcomes

The single rewrite reached `held`, evidenced by its held candidate, diff and later operator publication. The rewrite has no on-disk `report.json`. The counts by evidenced ending are **held 1, blocked 0, stopped 0, unchanged 0, conflict 0**. Its publication fate was **unchanged from held candidate 0, revised 1, still pending 0, overtaken/unpublished 0**.

| Workflow | Automatic publications | Held candidates | Operator published as held | Operator published revised | Still pending | Overtaken unpublished |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| revise | 3 | 1 | 0 | 0 | 0 | 1 |
| rewrite | 0 | 1 | 0 | 1 | 0 | 0 |
| **Total** | **3** | **2** | **0** | **1** | **0** | **1** |

One of 11 revise starts (one of ten with a report) produced a hold. Three of 11 automatically published. The two held candidates had different fates: the revise candidate was overtaken, and the rewrite was published with operator edits. Thus one of four publications used `--revised`, and one of two holds led to publication. Publication is a decision on the whole text. It supplies no per-finding votes.

## Run ledger

Run IDs are UTC start stamps. Note labels identify the subject at the time, including notes that later moved. “Published” below means a recorded write to the working tree.

| Run | Subject | Mode | Recorded result or later fate |
| --- | --- | --- | --- |
| `20261124T131404Z` | Base LLM competences | full | Four fixes held together, candidate overtaken |
| `20261124T131431Z` | Base LLM competences | full | Plan stop overtaken |
| `20261124T133328Z` | Credit assignment without a chain rule | full | Published grounding correction, then asked about wording |
| `20261125T045238Z` | Credit assignment without a chain rule | answers | Approved wording applied and published |
| `20261125T050920Z` | Credit assignment without a chain rule | fixed-plan | Accepted readability plan, no final report or publication |
| `20261125T052020Z` | How do we value notes? | full | Two wording proposals, decisions recorded |
| `20261125T052330Z` | How do we fight bloat? | full | Plan stop overtaken, narrower edits documented |
| `20261125T080149Z` | How do we value notes? | fixed-plan | Readability edit applied and published |
| `20261130T000942Z` | Agent statelessness and routing | full | Plan stop pending |
| `20261130T131003Z` | Reading an archive larger than context | full | Claim questions alone |
| `20261130T131532Z` | Splitting a document with several claims | full | Claim questions alone |
| `20261130T134902Z` | Reading an archive larger than context | rewrite | Held, then published with revised wording |

## Extraction and checks

Temporary Python inventories scanned the nested note paths under `review/runs/v2/{revise,rewrite}/` within the current tree. The run unit was a timestamped run directory, checked against its start note and sweep workflow. Ten revise reports supplied outcomes, plans and pass states. An accepted plan supplied the one extra planned entry in the run without a report. The inventories read the saved assessment inputs and assessments, continuation files, authored answers and kept JSON copies, publication ledgers, held candidates and published texts. Episode records supplied separately attributed follow-up evidence.

The decision query returned 11 rows. Three are decided edit items. Three are file-level placeholders for unanswered stops, each verified to contain one item. Four record publications and one represents an overtaken held candidate. The files retained for the two answered proposal bundles have three items between them. The current listing returned zero invalid entries. All four published texts matched the ledger hashes.

Comparing two full runs on the same note gave one pair, started 27 seconds apart on identical text. The earlier candidate was held. This limits the interpretation of the repeated warnings and failure. The current sample also has just two proposal bundles and one rewrite. It supports case-level analysis of reasons and hand edits. A rate of operator rejection by review criterion, or of recurrence after a published fix, would require observations absent here.

The automation questions that motivated the measurements are documented in [ADR 137](../../../reference/adr/137-revise-publishes-without-a-publication-stop.md) and [ADR 138](../../../reference/adr/138-a-stop-ends-the-run-and-naming-its-output-is-the-approval.md).
