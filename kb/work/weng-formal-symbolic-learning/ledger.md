# Source, writing and review ledger

2027-01-01. First integration complete. Coordinator owns this ledger. The operator redirected the inquiry to [scaling and answerability](./scaling-plan.md). The [three independent brainstorms](./scaling-brainstorm.md) informed the [coordinator’s selection](./decisions.md). See the [second pass](#second-pass) for the standing question and partial answer. The [H–J evidence decision](./threads.md#first-integration-decisions) and two incumbent examples below remain secondary.

## Evidence and discovery

| Input | Result | Decision |
|---|---|---|
| S1 [Learning Beyond Gradients](https://trinkle23897.github.io/learning-beyond-gradients/) | [Ingest](../../sources/learning-beyond-gradients.ingest.md) | Grounded the Breakout repair and its later restriction. Connect suggests the readable-artifact note. Check whether a pointer to N1 adds more than repeating the example. |
| S2 [Beating Neural Nets with Code](https://trinkle23897.github.io/beating-neural-nets/) | [Ingest](../../sources/beating-neural-nets-with-code.ingest.md) | Grounded the adjustment and final selection rules. Connect suggests the fixed-decomposition note. Check whether its account of reachable changes needs a reverse link to N1. |
| S3 [Original skill](https://trinkle23897.github.io/beating-neural-nets/prompts/imagenet/6.3/original/explore-policy/SKILL.md) and [revision](https://trinkle23897.github.io/beating-neural-nets/prompts/imagenet/6.3/revised/explore-policy/SKILL.md) | [Revised skill ingest](../../sources/weng-imagenet-6-3-revised-explore-policy.ingest.md) | The revision adds a trigger table. Retained the Chinese instructions with separate translations. No separate history claim, causal comparison or original-version ingest. |
| S4 [Prompt](https://trinkle23897.github.io/beating-neural-nets/prompts/imagenet/6.3/revised.md), [task](https://trinkle23897.github.io/beating-neural-nets/prompts/imagenet/6.3/round-2/task.md) and [appendix](https://trinkle23897.github.io/beating-neural-nets/#en-appendix-prompts) | Inspected; selection and refit covered by S2 | Defer a separate protocol ingest unless the replay proposal needs the task’s paired prediction files or freeze requirements. A winning session cannot isolate the skill’s effect. |
| N1 [An executable rule can exclude a repair before a trial](../../theory/an-executable-rule-can-exclude-a-repair-before-a-trial.md) | Combined C–F | Connected to evaluation of redirected search. Safe repair was peripheral and inspection limits already linked. No evaluation tag after cutting the study design. |

Each published ingest has snapshot and post-ingest connect reports under `kb/workflow-state/data/current/connect/sources/` named `<slug>.connect.md` and `<slug>.ingest.connect.md`. N1 has the corresponding theory report. Two initial handoffs closed on `Unknown agent: "worker". Available agents: none.` Retried with fresh project-scoped `commonplace-worker` drafters. All published files validated; S3 has an off-list genre warning for `procedural-instruction`, retained for accuracy.

## Review evidence

Workjig comment runs under `kb/workflow-state/data/current/sub-worker/`. Each pair read the same pre-edit text. Fable returned `claude-fable-5-2`, Neon `gemini-4-neon-high`.

| Target | Fable | Neon |
|---|---|---|
| S1 and S2 | `076a1ab6348a433ca701303a1fa65917` | `4363664023ab4b8480104cc423225c66` |
| S3 | `1fdc9e71dae744eea7b5df24d9190d83` | `0fae31cbca5b4b83ab4911603efa1bfa` |
| N1 | `85dce3a538b242df95632896099eeca3` | `f493489b6152418aa5313d39f71d26d6` |

Neon’s S3 and N1 guards saw changes outside their targets: another session’s separate ingest and this workshop’s S3 editor respectively. Both answers were available and used.

Review runs under `kb/workflow-state/data/current/review/runs/v2/`, prefix `20270101T`, suffix `Z`. Numbers are UTC times. These assess drafts, not a claim that every result is fresh after editing.

| Target | Catalog, type, collection | Critique, friction, premises, compression | Role / synthesis |
|---|---|---|---|
| S1 | 123915, semantic 125601 | 124436 | 124631 / 124705 |
| S2 | 123915 | 124436 | 124736 / 124812 |
| S3 | 125006, semantic 125601, grounding 125836 | 124436 | 124848 / 124925 |
| N1 | 125220 | 125358 | 125444 / 125518 |

## Editorial decisions

- S1–S2: the article packet contained 12 Fable and 8 Neon comments. Kept the controller’s two repairs, distinguished inspection from verification, cut the Ant aside and retained the Montezuma limit. Kept the development-access caveat in S2 with context rather than importing it into S1. Separated selection from fitting without claiming that the search discovered the cutoff in a particular round. Limited retained quotations to evidence needed by the argument.
- S3: 12 Fable and 9 Neon comments. Separated changing the policy from choosing a test and retaining a method. Used a single missed link instead of inventing thresholds. Preserved the stated occasion and avoided unsupported version history. Twelve initially blocked semantic checks across S1 and S3 completed after grounding. Recast two S3 attributions to match the retained passages; grounding recheck passed.
- N1: 13 named comments and 52 review results. Answered six warnings by bringing the exclusion test forward and deriving the exact rank boundary. Kept a shorter Breakout case to show actual retention; the hypothetical ranks alone cannot do that. Moved the follow-up experiment out of the argument. No role report identified live dependents or a paired brief.

## Second pass

[Standing question](../../theory/questions/how-can-a-learner-afford-to-check-which-skills-still-work.md) (Q, author session `01a2d183-af17-77c8-ae88-c9c45f399fde`) and [partial answer](../../theory/recurring-interference-can-favour-changing-how-parts-combine.md) (R, `01a2d17e-f6ff-7473-890b-cffd46ec5e8f`). Separate writers ran fresh orientation and connection discovery. R’s first draft made the second skill the first real test of a repair. Fable pointed out that it never showed the failure recurring. The revision lets two repairs survive that test, then uses a new demand to separate them. Q now shows how feedback on visible errors can also protect against a missing proposal the user would never see.

| Draft | Catalog | Critique, friction, premises and compression | Role / compression synthesis |
|---|---|---|---|
| R | 135015 | 135225 | 140300 / 140344 |
| Q | 135907 | 140133 | 140419 / 140507 |

Run names use the UTC convention above. Fable’s joint Workjig consultation `ca2adba3ab7f4e5098d24d166014e2bd` returned five findings. Neon’s joint call `561e18b1409e46d8a250582427c2d4fc` stopped after a denied command, without an answer. No permission changes or retry. A fresh reader (`7eba156d`) read the revised pair without the workshop or review history and recovered both the argument and its limit.

**Revised texts.** Workjig catalog run 141144 supplied a separate critique from Neon (`gemini-4-neon-high`) on each rewritten note. Fable (`claude-fable-5-2`) checked premises in 141419. The other stale checks ran in 141411 and 141530. All four runs completed with clean guards. The named reviewers’ draft and revision comments are different evidence; the failed joint call supplied none. No role report identified an unresolved commitment to a paired brief.

### Final editorial pass

The authors kept the same decision and tools on both sides of Q’s comparison. The KB supplies identifiers and a set operation. The agent learns where to use them. The case of the unidentified letter shows why better retrieval can make the unresolved part decisive. R now compares fresh preview series and explains why copies cannot obscure one another. A general six-call solution can tie. We did not require a permanently frozen copier or enumerate every alternative. The argument concerns previews that actually use the copier.

Reader `01a2d1a2-16ed-76a4-86f8-da7e76e5d8a8` recovered the connection from the notes alone: a visible false alarm can favour a rule that also prevents a silent loss. Targeted review 142345 prompted clarifications about untested uses, available time and comparison before patching. The next Astra sweeps were 142914 (75 catalog results renewed, four fresh) and 142914Z-2 (14 supplemental results renewed; suffix includes Z). Both guards flagged only my addition to [decisions](./decisions.md#next-decision-who-benefits-from-an-understandable-rule), outside both targets. R and Q role reports 143218 and 143218Z-2 found the uses supplied. Q and R compression syntheses 143259 and 143302 proposed no further cuts. Those four guards were clean.

After review I made Q’s assumptions explicit: matches attest to genuine misses, and every new search is checked against the archive alone in the first repair. That explains exactly why an appeal can duplicate a summary. I kept discovery of the general principle after the example, since the opening already asks about one rule covering many combinations. In R I cut two reminders, retaining the distinction between an obligation removed and one we can afford to discharge. Neither note measures savings. Both final texts validated without warnings. Reviews cover successive drafts, not the last wording: 35 catalog checks on Q and 39 on R reported stale after these edits.

**Keep the workshop open.** Both notes received individual Neon critiques and Fable premise reviews through Workjig, but the separate joint Neon consultation failed. That leaves step 4 of the [integration plan](./plan.md) incomplete. Do not retry the denied call automatically. If a new consultation is authorized, use the same settled pair for both named readers and refresh stale reviews before closure. Final discovery reports for Q and R (`e186553d5cc04d2c88e530ac91d7d49f`, `c83df0a715424418ad57e785a4b5a96e`) match the settled note hashes. Both published with model checks unknown. No connect report was applied.

**Next research decision:** pursue [whether using a rule to improve a program also renews the ability to reason about its successor](./decisions.md#next-decision-who-benefits-from-an-understandable-rule). Do not commission another note merely showing that an understandable parent helps produce a better child.

## Third pass: two opposing pressures

Operator continuation, 2027-01-01. [Research plan and selection](./renewal.md). All times below are review run names with prefix `20270101T`; keep the Z and any disambiguating suffix. Use the run’s target capture for the reviewed wording. Report dates supplied by discovery workers proved unreliable. Compare note hashes.

| Note and author | Independent comments through Workjig (Fable / Neon) | Catalog / additional checks / role / compression synthesis |
|---|---|---|
| P [New partners](../../theory/work-with-new-partners-can-renew-a-premise-for-later-revisions.md), `01a2d221-0087-7725-957a-e51e7757bd7e` | `889819ce12b9454285da130ca501d6ec` / `2ed5a181b3024166a97a2bd775143b39` | 165013Z / 165013Z-2 / 165134Z / 165211Z |
| M [Redundant work](../../theory/removing-redundant-work-can-make-the-same-change-harder-to-check.md), `01a2d225-167f-7672-aa1b-3a292fd58c06` | `7702f907b57548a3ab3ddd56f9665ebc` / `ba1d4e0e98ed44d3b4dd7e8bb2059719` | 165409Z-2 / 165409Z / 165550Z / 165625Z |

Each writer used fresh orientation. Each named pair read the same enclosed draft. The models were `claude-fable-5-2` and `gemini-4-neon-high`. Both P comments flagged the separate author’s M draft; Neon’s M comment flagged the parallel mathematical investigations inventory. The same paths, plus that inventory’s index, explain initial review guard changes. None changed its target. The two notes received 43 catalog, seven other checks and two reports each. Here and below, the additional checks were critique, friction, premises and all four compression criteria.

- P: Fable 1–8 and Neon 1–4 converged on separating the partner’s incentive from the machine’s enforcement. State the difference early. Distinguish the new exclusion about A from that exclusion’s renewal on successive versions. Keep the title, the exact rival and the denied-read argument. Decline extra examples because the rival isolates the decisive condition. Keep the artifact-analysis tag: whether the ticket governs only joint admission or every access changes the maintenance inference.
- M: Fable 1–6 and Neon 1–3 led to distinguishing what was true from what the agent had proved. Bring out the price of eliminating the **last** shared scan rather than discounting the alternative. Keep the title and concrete eligibility rules. Do not invent a reason a shared scan is unavailable. Keep passage links separate from the desks’ inputs. Ignore proposed cuts referring to absent text.

R’s refresh at 164716Z and 164716Z-2 saw only P’s creation. Clarified that the frond fits the wedge, the damaged motif is a second version and the same method must still reproduce the earlier pictures. Q now routes to P and M. Reader `59cff414` recovered the tension, applying it to payment retries.

### Read the four together

170252Z renewed 154 catalog checks with 11 fresh. 170252Z-2 renewed 28 additional checks. Roles and syntheses: P 170716Z / 170802Z, M 170842Z / 170925Z, R 170716Z-2 / 170813Z, Q 170853Z / 170938Z. All guards clean. No unsupported dependent use was found. R’s opening describes an obligation the copier removes, not a measured saving; checking an opaque motif might have been impossible. Caching within the motif is not the stated change to the rosette routine. No further R edit.

P’s writer required the same reservation to cover reads on behalf of the solo filter and distinguished denial from a successful read. M’s writer clarified where a shared scan must run and compressed the repeated contrast. Q’s writer moved the two new links out of the counting argument, gave a rival that survives all the visible examples and protected the set against loss through buffer reuse. None changed the underlying question. Neither the comparison with fitted weights nor the cost trend is settled.

171649Z renewed 113 catalog checks with nine fresh. 171649Z-2 renewed 21 additional checks. Roles for M, P, Q: 172011Z, 172011Z-2 and 172011Z-3. Syntheses: 172056Z, 172059Z and 172057Z respectively. All guards clean; dependent uses supplied. Final reader `ad1f593d` recovered the three distinct effects without workshop context and reported no blocker. I clarified the requirement to run every job in replay and to count only the completed set of matches for one error. I kept the order of the argument: Q asks about reasoning from parts before the example but introduces the full comparison after it. P gives the solo consequence first, then explains why the restriction recurs.

172257Z-2 renewed 74 catalog checks with five fresh. 172257Z renewed 14 additional checks. P and Q role reports 172533Z / 172533Z-2 and syntheses 172617Z / 172619Z completed. All guards clean. No role report required a brief. Kept the general question about rules before the repairs and the explicit test for both learners after them. Kept indirect access separate from permission lifetime. Q’s unit is a match for one review and one error, not a document containing several reviews. P’s test concerns a change that leaves the relevant permissions intact, not one that also grants new access. Avoiding pairwise comparisons need not be a net saving; avoiding a patch is explicitly conditional on the selection policy.

**Final status for the four library texts:** all 165 catalog results and 28 supplemental results fresh (164 catalog passes, 15 supplemental passes, 12 reports and two editorial warnings). Retained Q’s example-first explanation and P’s separate condition on indirect reads as noted above. No failing or missing result in those sweeps. This count excludes the separate role and synthesis reports and named consultations.

Final discovery reports for P, M, Q and R match their source digests. The generated dates are inconsistent with the run date and the discovery worker identity checks were unknown. The named consultations have independent model evidence. No discovery recommendations were applied.

### Why stop revising these examples?

The [article investigation](../revision-gaps-from-article-edits/gaps.md#what-the-failures-have-in-common) warns that broad questions keep finding problems. In this pass the most productive challenge was to keep the successes fixed and change what a later investigator could infer. The machine that lends a free bank and the desk that counts hits both pass the earlier tests. Losing those contrasts in a shorter explanation would lose the result.

For local findings, distinguish a missing reason from a different problem. A read made by a helper could change the solo picture even if the filter never read A directly. That exposed a real gap. A change that also grants the filter a new permission is outside the stated rounding change. We clarified the first without cataloguing every version of the second. The remaining warnings concern presentation, not a failure of either comparison. This is an editorial decision, not a measurement of reviewer accuracy.

### Research criticism and remaining limit

Fable `d0cd16df5bc345518524b2f5ad001205` and Neon `60e04f15163148e3a62e8c626b83ad65` challenged the hypothetical histories in [renewal](./renewal.md#the-discriminating-change-who-may-lower-which-score), not the library. Both gave answers with checkout changes. The worker targets were the unchanged enclosed workshop passages. The two authors updated P and M. The unrelated changes to HEAD, `kb/reports/retained/README.md`, `kb/reports/retained/mathematical-investigations-inventory-2027-01-01.md`, `kb/theory/error-correction-works-above-chance-oracles-with-decorrelated-checks.md` and (Neon only) `kb/reference/proposals/sub-worker-checks-without-copying-run-or-launch-ids.md` are accounted for by other sessions’ commits `33b490915`, `a9d369c8e` and `152ecd98f`.

Fable 1, 3 and 5: charge for checking access and installed versions as the number of specialists grows. Use independent checks, not invented timing data. Fable 2 and Neon 1: distinguish exhausting useful repairs under the rule from paying for the new rule. Fable 4: state the threshold for silence. Neon 2: drop the flat-table digression, compare a changed obligation and charge for archive adoption. Do not infer the necessity of a single enforcing operation: independent checks under a shared agreement are a counterexample. No empirical comparison run.

[Next decision](./renewal.md#next-decision): require an attainable new success as well as a protection that still holds. A routine that changes nothing can satisfy the protection for every possible exception. The earlier joint Neon consultation on Q and R remains incomplete. No retry or substitution. These later reviews do not close that requirement. No report applied, procedure changed or commit requested.

## Fourth pass: experience before another example

Operator commission, 2027-01-01, 18:28–19:28 UTC: investigate the four fields below, summarize and commit; finish and commit remaining ingests. No benchmarks, procedure changes, retries of the earlier Neon call or general inference from Commonplace as a software population. [How can Commonplace tell what experience it lacks?](../../theory/questions/how-can-commonplace-tell-what-experience-it-lacks.md) supplies the search rule. Fable `a08f1f6643d74aa2955cbbf0a7a1a763` and Neon `c7777f7f98f5402593d06eb028221623` commented on that question. The author separated missed consequences from unencountered working conditions; a paper may suggest a distinction without supplying a local rate. Draft reviews 175906 and 175906-2, role 180046, synthesis 180129; revision 180508 and 180508-2, role 180634, synthesis 180713. Kept the concrete opening, the explicit reversal and replay as a way to find unreported failures despite two order, two repetition and one detail warning.

**Selection.** Four independent Astra readers investigated software evolution (`c5e2dfef`), construction of programs (`c0340a67`), learning in weights (`a0c4ac66`) and evolution in artificial networks (`e636b354`). I looked separately for migration histories and repeated edits by coding agents. This is a purposive comparison, not a systematic review. Prefer a contrast in the same project or a common task to a large collection of end scores. Seek outcomes that might reverse a judgment: abandoned changes, expensive exceptions, a rival matching the useful result, or a component helping one consumer but not another. Ignore popularity in the search results. Compare rates only within a stated population. No votes across papers.

Workjig consultations Fable `e32232983e2344fcadcc39667936e7d8` and Neon `336ddf72c145465ab2fd516546d1bc94` were analytic advice, not sources. They independently urged looking for frozen agreements; Fable asked which attempts disappear and Neon distinguished prediction before execution from detection after it. We added two questions to the comparison. Did an earlier success have to remain available? Could the developer change every consumer at once?


### What changed after review

[Which changes can a growing system still afford?](./comparison.md) is a workshop assessment, not a new library theory. The orientation reader found an existing account of [locality](../../theory/localized-retention-pays-where-change-is-sparse-in-a-matching.md) and of [opportunities missing from records](../../theory/even-complete-records-may-not-show-that-we-were-too-cautious.md). Two independent Astra readers, both named reviewers and Commonplace reviews changed the emphasis. The evidence supports a head start on new work more directly than the discovery of cheap checks. Choosing easy changes is a rival explanation for apparent progress, not the best-established result. A choice made in anticipation of cost leaves different evidence from an attempt abandoned at a deadline. Resuming a fixed queue need do neither. The comparison now distinguishes all three.

Kept the opening deferral and the mixed-system comparison. Cut the digression into predicting maintainability from code scores. Narrowed the Linux conclusion to exposure and migration, the library comparison to specific consumers and the interval argument to what containment actually establishes. Kept first-person judgments to mark what changed in this inquiry. The text contract for workshop drafts takes no frontmatter; the retrieval description belongs in the workshop README. An intermediate try with just a description failed validation and was withdrawn.

Writers integrated the named comments and review packets by source, not by accepting every requested cut:

- **Software:** separate moving together from finding all uses, proof work from code size and release boundaries from effort. Keep the seL4 latency decision because it reveals work absent from the shipped changes. On agent histories separate missed tests from regressions; don't treat a structural correlation as an effect of refactoring.
- **Program construction:** show both consumers and the table discrepancy in LILO. Distinguish demonstrations rerun from individual successes protected in ReGAL. Keep the tests of reuse, including restoration costs, rather than proposing a new workflow.
- **Learning in weights:** distinguish a training-set bound from a stopping estimate, transfer from retention and preparation from a restricted later update. Keep the counterexamples to universal reuse. Don't infer policy preservation from preserving a critic.
- **Evolution:** preserve the difference between selecting starting networks and continuing a treatment, and between a detectable answer and what the network uses. Retain the rival explanation involving fewer connections; neither a nonsignificant difference nor a cluster score identifies a cause.

### Review record

All times below are UTC on 2027-01-01. Read each group as catalog / supplemental / role / compression synthesis under the review runs directory (prefix `20270101T`, insert `Z` before any collision suffix). Arrows mark successive passes. Supplemental includes critique, friction, premises and all four compression checks. Named comments were independent Workjig calls. Checkout alerts covered parallel ingests and the comparison or separate OpenCog and related work; no change to the enclosed target was accepted. Report discovery for the sources was rerun after editing; no connections applied. An early discovery attempt for Clune failed its checksum guard; the later run published.

| Source or comparison | Fable / Neon | Review runs |
|---|---|---|
| [google-large-scale-changes](../../sources/google-large-scale-changes.ingest.md) | `d13fc6aa1c2a47448870fd1938ee9786` / `4e22cb30965d49b1ac1e002a19e5187b` | 183930 / 183930-2 / 184101 / 184136 → 190553 / 190553-2 / 190802-4 / 190858 |
| [comprehensive-formal-verification-of-an-os-microkernel](../../sources/comprehensive-formal-verification-of-an-os-microkernel.ingest.md) | `92c441594aa54c2686143f18c63977b7` / `3a78e207f53240a98be3ac1803b788af` | 184522 / 184523 / 184640 / 184721 → 190621 / 190621-2 / 190847-2 / 190940 |
| [lilo-learning-interpretable-libraries](../../sources/lilo-learning-interpretable-libraries.ingest.md) | `7aa39447c8894fbea5852bd246a1987f` / `bcf3c85dee7f4ee2823451d9f79c798e` | 184150 / 184150-2 / 184452 / 184529 → 190553-3 / 190553-4 / 190802-3 / 190857 → 191115 / 191115-3 / 191308-5 / 191356 |
| [evolutionary-origins-of-hierarchy](../../sources/evolutionary-origins-of-hierarchy.ingest.md) | `1d55cffe6fa44f75ab83fc126ec76429` / `28ad414206d5423785e8481a204a1222` | 185024 / 185024-2 / 185142 / 185220 → 190913-2 / 190913 / 191115-4 / 191157 |
| [continual-learning-via-weight-interval-constraints](../../sources/continual-learning-via-weight-interval-constraints.ingest.md) | `5492dc16640f415fba3ed4ba2ebeaf51` / `28171546b87447b2abd63535051096f8` | 184737 / 184737-2 / 184856 / 184933 → 190621-4 / 190621-3 / 190847 / 190941 |
| [keeping-up-with-the-kernel-linux-driver-adaptation](../../sources/keeping-up-with-the-kernel-linux-driver-adaptation.ingest.md) | `68b7097dde3a438a8dd8baa292f06a41` / `0ff821a8da2b497999da71c8041848fe` | 185301 / 185301-2 / 185422 / 185458 → 190913-3 / 190913-4 / 191115-2 / 191155 |
| [disentangling-transfer-in-continual-reinforcement-learning](../../sources/disentangling-transfer-in-continual-reinforcement-learning.ingest.md) | `40836d252f014c83a34ac3f1bf07795a` / `08dc37c701334f50b30ee329ece4f979` | 185530-2 / 185530 / 185714 / 185753 → 191006-2 / 191006 / 191219 / 191256 → 192003 / 192003-2 / 192128 / 192205 |
| [slopcodebench](../../sources/slopcodebench.ingest.md) | `0d3094bad7ea441f8b552ca75c70359e` / `abdab8747b9648aa9c3e34c7cef8fab4` | 185833 / 185833-2 / 190043 / 190124 → 191006-3 / 191006-4 / 191219-2 / 191303 |
| [driscoll-multitask-recurrent-networks-shared-dynamical-motifs](../../sources/driscoll-multitask-recurrent-networks-shared-dynamical-motifs.ingest.md) | `6e03cf695a374a3ca32868eb295be54b` / `e50a1b7443054784ac31925b01d42041` | 190158 / 190158-2 / 190332-3 / 190415 → 191308-2 / 191308 / 191523 / 191603 → 192144 / 192144-2 / 192347-2 / 192444 |
| [the-evolutionary-origins-of-modularity](../../sources/the-evolutionary-origins-of-modularity.ingest.md) | `70c2d25ac01f47edaffa5bca19fb30d1` / `9cdb7654c53f4c48a6a70bccc06897d9` | 190332 / 190332-2 / 190457 / 190534 → 191308-4 / 191308-3 / 191523-2 / 191605 → 192145-2 / 192145 / 192347-3 / 192449 |
| [regal-refactoring-programs-for-generalizable-abstractions](../../sources/regal-refactoring-programs-for-generalizable-abstractions.ingest.md) | `5882f331bd204f6b851f05c51e4fef67` / `22bced4cccb9461e9ee0e1c73379ddb7` | 190802 / 190802-2 / 190948 / 191052 → 191504 / 191504-2 / 191949 / 192027 |
| [Comparison](./comparison.md) | `9ff053afff0a4428bd87bad99b7dbf6e` / `1bd67a080b614ef5af0555eb42599178` | 191246-2 / 191246 / 191504-3 / 191545 → 192154-2 / 192154 / 192347 / 192441 |

**Stopping decisions.** For the eleven new sources in the comparison, 396 fresh catalog results (354 passes, 42 warnings) and 77 fresh supplemental results (26 passes, 33 reports, 18 warnings). All role and synthesis reports returned. Kept qualifications, study identifiers and concrete tests despite remaining density, reference and compression warnings. For LILO, added exact support for post-hoc extraction, checks, the compression limit and a documentation error. For the control tasks, neural preparation and connection costs, detailed conclusions require comparing material scattered across the paper. Kept bounded quotes and explicitly marked the broader snapshot requirement; verified the three source URLs and file hashes. This accounts for three source validation warnings; the earlier skill genre warning is unchanged.

The workshop comparison has no frontmatter by design. Its description gate therefore fails even though the file validates. The semantic bundle (also 192623 on retry) reported that its worker could not compute the three file hashes. My separate checks of the pinned bytes do not replace its judgment. The other five criteria ran separately (192719): four passes and an underspecification warning. Grounding alone remains blocked. Keep the distinction between an unassessed review and an adverse finding. The earlier joint Neon requirement remains open.

**Follow-up selection.** Two further papers qualify for separate ingestion. A survey reaching developers who wanted but could not undertake a refactoring bears on missing proposals. A Maven study comparing breaking library changes with the clients exposed to them tests whether counting potential users tells us who is affected. Neither is counted in the comparison above. Other leads remain search candidates, not an instruction to ingest an entire bibliography.

### Two follow-up ingests

The survey reached people who had *wanted* to reorganize software. Their reasons for not doing it and the consequences they reported are not paired by decision. The Maven study distinguished the users of a library from those relying on a changed declaration. It simulated the next upgrade, not the process of successfully migrating. Both sharpen what to count in the next investigation. Neither establishes that the cost of checking caused the choices made.

| Source | Fable (failed) / Neon | Review runs, same order as above |
|---|---|---|
| [industry-experiences-with-large-scale-refactoring](../../sources/industry-experiences-with-large-scale-refactoring.ingest.md) | `eb0c825d3bb34c459beb4f970e8ea2a6` / `739cd088d64c49bcbc5ff05c056dedbe` | 192756-2 / 192756 / 192914 / 192953 → 193223-2 / 193223 / 193406 / 193443 |
| [breaking-bad-semantic-versioning-maven-central](../../sources/breaking-bad-semantic-versioning-maven-central.ingest.md) | `65c36c2447364d96963d861110c57caf` / `b27329714d5c44be80f544278bf20804` | 192756-4 / 192756-3 / 192919 / 192956 → 193233 / 193233-2 / 193406-2 / 193443-2 |

Both Fable invocations ended in `launch-failed` without an answer. Claude Code reported it could not use the subscription. No retry or substitution. Both Neon invocations returned comments with checkout alerts: HEAD and the files in b21651c07 and 38689310c, parallel grounding of the Maven ingest during the survey call, and separate work on the column-major change, behavioral diversity and MeTTa-MOSES ingests. Neither enclosed target changed.

The survey writer separated the populations, counted investigation and checking, and allowed small cleanups on both paths. The Maven writer separated use from predicted breakage, kept the trend as a primary result, and included the cost of deciding which workflows to replay. The earlier compilation-error rate would compare different outcomes. Both writers integrated Neon and Commonplace reviews after targeted quote additions. Kept qualifications on effort, reliability and detector accuracy over further cuts. Final checks: 72 fresh catalog results and 14 fresh supplemental results, 12 warnings and no failures. Role and compression synthesis returned for both. Both validate cleanly. All thirteen fourth-pass connection reports match the final note hashes. No links applied.

**Still open:** obtain the two missing Fable comments if access and a new authorization become available. This is separate from the earlier joint Neon call and from the comparison's blocked grounding review.
