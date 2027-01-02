# Review and revise runs on the research program article, 24 to 29 December

> **Pointer added 2027-01-02:** one rewrite called unreviewed here was reviewed; see "Corrections to earlier evidence", item 5 in [gaps.md](../gaps.md).

Companion to [the 30 to 31 December record](./review-and-revise-runs.md). This file covers the 27 commits from `12b069fc7` (2026-12-24 14:34) to `b540c8edc` (2026-12-29 09:41), and the workshop drafts up to 2026-12-30 09:50.

Source: `kb/workflow-state/data/` (read 2027-01-01), the captured inputs and answers inside each run, git, and GitHub pull requests 203 to 209. No worker was launched. Session traces were not read, so this file does not say who asked for a run or why an editor kept or dropped a finding.

Abbreviations:

- `RUNS` = `kb/workflow-state/data/current/review/runs/v2`
- `SUB` = `kb/workflow-state/data/current/sub-worker`. Sub-worker ids are shortened to eight characters.
- Run ids are UTC. Local time is +0100.
- **Recorded** marks what a file states. **Inferred** marks my reading of text and timing.

## Main result

1. **The period splits at 2026-12-25 13:24.** The first 11 commits (`12b069fc7` to `b7b58361d`) were reviewed several times. The last 16 (`b86cd04a0` to `b540c8edc`) have no run record at all.
2. **`commonplace-revise` did not run on the article in the 27 commits.** It ran once on the predecessor, at 00:06 on 2026-12-24, and published an edit.
3. **One gate sweep ran on the article at its current path**: 36 criteria (34 gates, type, collection) on 2026-12-25 at 13:19. Nine criteria warned and none failed.
4. **Six editorial consultations covered the article, its opening or a memo about its direction**, plus one comment on a review of its supporting notes. They ran through `commonplace-sub-worker`, mostly with Fable and Neon. No friction or critique report ran on it.
5. **Findings were mostly acted on within minutes** (inferred from the text). `b7b58361d` has a matching change for all 12 warnings of the sweep and all 11 findings of the last consultation.
6. **Little of that reviewed text lasted.** The next commit, `b86cd04a0`, kept 16 of 157 substantial lines. That reframing and the later rewrites were not reviewed in any record I found.

## 1. Timeline

### Runs in the period

| # | Local time | Run | What ran | Model | Text reviewed | Findings |
|---|---|---|---|---|---|---|
| E1 | 12-24 23:12 | `SUB/d3854ec7` | whole article: coherence, flow, introduction | fable, medium | launched 7 seconds after `7ee59f9bb` | 7 |
| E2 | 12-24 23:12 | `SUB/28d419f2` | same brief | gemini-4-neon, high | same | 4 |
| E3 | 12-24 23:33 | `SUB/38a4714f` | comment on a report about the article's supporting notes | gpt-6.3-astra, medium | the report, with the article as context | 7 |
| E4 | 12-25 10:10 | `SUB/240e09c2` | boundary page and the article's opening | gemini-4-neon, high | uncommitted, before `f3b85ad5f` | 3, one on the article |
| E5 | 12-25 10:10 | `SUB/15542d44` | same brief | fable, medium | same | 3, two on the article |
| E6 | 12-25 12:35 | `SUB/30569074` | memo proposing a new lead, checked against article, brief and collection contract | fable, medium | uncommitted memo | 13 |
| E7 | 12-25 13:19 | `RUNS/20261225T121959Z` | 34 gates, type, collection | opus, medium, 9 launches | uncommitted, just before `b7b58361d` | 12 warnings in 9 criteria |
| E8 | 12-25 13:19 | `SUB/a2b9f427` | whole article against its brief | fable, medium | the working tree at launch | 11 |

All eight were delivered. Consultations return numbered findings with a location, a problem and a suggested fix. They give no pass, warn or fail.

### Runs on the predecessor

The article was `kb/work/intellectual-generations/research-program.md` until `12b069fc7`. Each sweep used opus at medium effort. "Next commit" is the next commit to the draft after the run.

| Local time | Run | What ran | Outcome | Next commit |
|---|---|---|---|---|
| 12-23 12:02 | `RUNS/20261223T110226Z` (on `research-program-next.md`) | 36 criteria | 10 warn | `8c9c12cf2` |
| 12-23 12:59 | `RUNS/20261223T115916Z` | 36 criteria | 5 warn | `4d45642bf` |
| 12-23 13:01 | `RUNS/20261223T120153Z` | 6 gates | 4 warn | `4d45642bf` |
| 12-23 21:34, 21:48, 23:10 | `SUB/4eb695cd`, `565321f7`, `4f90a5bd`, `15502f1f`, `34ed764f`, `f8195515` | Neon and Fable on the program's plan, not the draft | findings on which conjectures to keep | not traced |
| 12-23 23:32 | `RUNS/20261223T223206Z` | 36 criteria | 9 warn | `e0260c3d6` |
| 12-23 23:35 | `SUB/61399970`, `7e71ad70` | Fable and Neon on the draft | 4 and 4 findings | `e0260c3d6` |
| 12-24 00:06 | `RUNS/revise/kb/work/intellectual-generations/research-program/20261223T230611Z` | `--full` revise | published two passes | `381979f16` |
| 12-24 09:43 | `SUB/a9115bd4`, `8acdfa12` | Neon and Fable | 4 and 10 findings | `4fa1941e8` |
| 12-24 10:07 | `RUNS/20261224T090739Z` | 36 criteria and 4 compression checks | 5 warn | `369a63742` |
| 12-24 10:07 | `SUB/ccfce9bf`, `bc031892` | Neon and Fable | 5 and 8 findings | `369a63742` |
| 12-24 10:26 | `RUNS/20261224T092659Z` | 36 and 4 | 2 warn | committed unchanged as `369a63742`, then `eb72fcf97` |
| 12-24 10:26 | `SUB/42e5a45d`, `6e89f98b` | Fable and Neon | 7 and 4 findings | `369a63742` |
| 12-24 10:47 | `RUNS/20261224T094716Z` | 36 and 4 | 7 warn | `eb72fcf97` |
| 12-24 10:47 | `SUB/95abd816`, `af951e5b` | Fable and Neon | 7 and 4 findings | `eb72fcf97` |
| 12-24 11:01 | `SUB/8af34ad5`, `b20b927e` | Neon and Fable | 4 and 9 findings | `eb72fcf97` |
| 12-24 14:23 | `RUNS/20261224T132343Z` | 36 criteria | 7 warn (11 warnings) | `d5d04f4bc` |
| 12-24 14:23 | `SUB/ed76dc7b`, `43aebf5f` | Neon and Fable on the new training arguments | 5 and 5 findings, both "revise" or "keep, with revisions" | `d5d04f4bc` |

The 14:23 runs matter most for this period. They reviewed the text that `12b069fc7` moved into `kb/articles/` eleven minutes later, after the edits in `d5d04f4bc`.

### Runs on related files

- **12-24 23:42, `RUNS/20261224T224208Z`**: gates, type and collection on 28 supporting pages. The status section of `kb/work/research-program-supporting-notes-review.md` records three failures, all fixed.
- **12-25 11:35 to 12:19**: eight follow-up runs on six of those pages.
- **12-24 12:39 to 14:32**: one sweep with compression checks at 13:09, a second at 14:32, and five consultations on the companion essay and its plan.
- **12-25 12:10, `SUB/2d6e8791`, `5dca4da5`**: consultations on `kb/theory/learning-in-several-forms-may-stay-competitive-as-compute-grows.md`, which `39d40ade1` links from the article.

## 2. Findings per run

### E1, Fable, on `7ee59f9bb`

Overall: the framing works; the handoff to the first conjecture is the main weakness.

1. The wiki changes role from a place to record work to a rival of training, without notice.
2. What would lead an agent to the note is answered only by implication.
3. "Shared wiki" is undefined.
4. "But the ratio isn't rising, so our prediction is wrong" reads as a reported result.
5. The checklist appears without introduction, and one paragraph interrupts the definition of learning.
6. "Fixes for tool crashes" is unprepared.
7. "Why keep a brief if we can reconstruct it?" is answered late.

### E2, Neon, same text

1. The subject slips from agent memory to team notes.
2. The relational database comparison clashes with the modest framing.
3. Entry into the first conjecture is abrupt.
4. The text does not say that agents run the preliminary investigations.

### E3, Astra, on the supporting-notes report

Most findings concern the notes. Two bear on the article: a cumulative cost ratio can rise without any growth in dependencies, and the pilot note buries its scoring qualification.

### E4 and E5, Neon and Fable, on the opening

- "Automating a task isn't by itself a gain" has no stated reason (both).
- Pages that cite the article say "objective" but the article never does (Fable).

### E6, Fable, on the proposed lead

Verdict: lead with the scalability question, not the proposed bet. Main points: the bet has no comparison or falsifier; it covers one strand but frames all five; evaluation is the hidden bottleneck; "plateau" against "continued gain" are the rival predictions; the wiki passage should be cut to make room.

### E7, the sweep

- `prose/riddle-and-suspense`: "The totals alone can mislead" does not say how.
- `prose/mannered-prose`: the heading "Building instruments for our own research".
- `sentence/parsing-ambiguity`: "learn some lessons in writing".
- `sentence/local-redundancy`: two restating phrases.
- `sentence/misleading-link-text`: one link.
- `semantic/underspecified-assertions`: the threshold for a shortfall, and how to compare useful knowledge.
- `accessibility/unidentified-references`: Sutton, and Oak Lab with Javed.
- `kb/articles/COLLECTION.md`: the pilot's edit requests were designed to threaten requirements, and the article omits this.
- `kb/articles/types/article.md`: the description reads as an abstract.

### E8, Fable, on the whole article

1. The main experiment does not say whether agents see expert-labelled errors.
2. The question promises discovery but the experiment measures recall.
3. "Keep improving" has no unit.
4. The unfamiliar-field test confounds improvement with transfer.
5. The bet disappears in the middle of the article.
6. The two-team experiment is not credible as described.
7. The mixed-system prediction is near-trivial.
8. The sycophancy test omits a third hypothesis.
9. "Why we study science" does not deliver its heading.
10. The pilot table shows only the later scoring rule.
11. The idea-choice experiment has no outcome measure.

## 3. Runs aligned with commits, and what happened to each finding

| Local time | Event |
|---|---|
| 12-24 14:23 | sweep and two consultations on the workshop draft |
| 14:32 | `d5d04f4bc`, workshop draft |
| 14:34 | `12b069fc7`, move into `kb/articles/` |
| 15:26 to 22:14 | `b686b0620`, `df4b948c8`, `d02d4e636`, `9790f5b08`, `90c122c24`: no review |
| 23:12:04 | `7ee59f9bb` |
| 23:12:11 | **E1, E2** |
| 23:23 | `68c770e16` |
| 23:33 | **E3** |
| 12-25 10:10 | **E4, E5** |
| 10:15 | `f3b85ad5f` |
| 12:15 | `39d40ade1` |
| 12:35 | **E6** |
| 12:50 | `20c27d9ba` commits the memo |
| 13:19 | **E7, E8** |
| 13:24 | `b7b58361d` |
| 12-26 12:24 to 12-29 09:41 | `b86cd04a0` to `b540c8edc`, 16 commits, no review |
| 12-29 20:05 to 12-30 09:48 | workshop drafts of the two-bet version, no review |

Two dispositions are recorded. The memo in `20c27d9ba` adopts Fable's question about more computation as its central test. The predecessor's revise run has an `episode.md` that says its approved claim fixes were made by hand. For everything else, "response" is inferred from the next text.

| Finding | Response in the text |
|---|---|
| 14:23 sweep, 11 warnings | Nine answered in `d5d04f4bc`, including the cause of the Niklaus scoring failure, two parsing problems, the teaser before the pilot table and a gloss for Sutton. The unresolved measure of return became a TODO there and got an answer in `39d40ade1`. Niklaus stayed unidentified until `b86cd04a0` removed the passage. |
| 14:23 consultations | `d5d04f4bc` moved concept formation to the first section, shortened Niklaus, limited the credit-assignment claim, said that Commonplace is exposed to the Bitter Lesson today and defined "operator". |
| E1.1, E1.2, E1.3, E2.1 | `68c770e16` defined the wiki, called it part of the agents' memory and said how a link reaches the agent. |
| E1.4, E1.5, E1.6, E1.7 | All four changed in `68c770e16`, close to the suggested fixes. |
| E2.2 | Not dropped. `68c770e16` kept the database comparison and put "We've committed to using a shared wiki" before it. |
| E2.3, E2.4 | Both changed in `68c770e16`. |
| E3, cumulative ratio | The article gained a worked calculation that separates totals from the cost of each further use. It is present in the text E7 reviewed and first committed in `b7b58361d`. |
| E3, pilot qualification | Changed in the pilot note (`3b09c8f1c`), then in the article's table (`b7b58361d`). |
| E4, E5 on the opening | `f3b85ad5f` replaced the sentence with a review example and now says "Our objective". |
| E6 | Partly adopted in `b7b58361d`: budgets varied at fixed expert hours, levelling off as the rival result, a shorter wiki passage. The article and brief still lead with a bet. |
| E7, 12 warnings | All 12 have a matching change in `b7b58361d`. Sutton and Oak Lab are glossed, the heading is replaced, the designed requests are disclosed and the description is rewritten. |
| E8, 11 findings | All 11 have a matching change in `b7b58361d`, including an arm without an answer key, doubling budgets, a practice-field test set, a third hypothesis and a second scoring column. |

**Check on the sweeps.** For every warning in the eight predecessor sweeps and E7, I tested whether the quoted text was still present in later commits. In the first five sweeps every quoted passage had changed by the next commit that could respond. A missing quote shows that the passage changed, not that the finding was accepted. A surviving quote can also hide a fix: Sutton's gloss was added in front of the quoted words.

**Not addressed or only partly addressed:** E2.2, the lead recommended in E6, and the identification of Niklaus.

**Pattern (inferred):** the editor ran a consultation or sweep on a working draft, then committed a revision that answered it, usually within 5 to 20 minutes. The sweeps of 2026-12-23 at 12:59 and 13:01 waited about four hours.

## 4. The brief, and the unreviewed half

### The brief

It existed throughout. `bed98a6b9` created it on 2026-12-23 and `12b069fc7` moved it unchanged. Six commits in the period changed its content, each together with the article:

| Commit | Change |
|---|---|
| `b7b58361d` | Lead with the bet on inherited methods; keep three predictions independent |
| `b86cd04a0` | Replace most of it: new intent, most must-keep items dropped, no experimental commitments |
| `4e39807ec` | Keep the point that accumulation fails in many subtle ways |
| `a10ded720` | Ask whether agents can overcome limits in their own organization |
| `6df2d4d3d` | Allow successive sessions of one model; state the objective even if the conjecture fails |
| `92b7bfd5a` | Lead with where agents should keep discoveries; keep cost models in notes |

No run reviewed the brief itself. E4, E5, E6 and E8 were told to check the text against it, and E1 and E2 were allowed to read it. The E7 prompts I searched do not name it.

### Changes with no stored finding

| Change | Commit |
|---|---|
| Reframe around discovery with fixed models; article cut from about 5,200 to 2,700 words | `b86cd04a0` |
| Bakery delivery example | `8f01e4ddd` |
| FunSearch contrast; limits of memory reuse | `5175a80ae` |
| Gather examples in one section, then compress to one case and a list | `bf7a00f3d`, `4e39807ec` |
| Ask whether agents can see limits in their own methods | `a10ded720` |
| One memory investigation as the running case, then without its counts | `6df2d4d3d`, `802a3fd42` |
| Distinguish forming a concept from using it | `1f98cd7d4`, `52e78f533` |
| Reframe around learning outside model weights | `8648e02c4` |
| Move break-even figures out; limit the claim about programs | `92b7bfd5a` |
| Open with both conjectures | `b540c8edc` |

E7 and E8 raised none of these directions. E8.2, on discovery against recall, is the nearest.

### What I searched for the gap

- No file in `kb/workflow-state/data/` has a modification time between 2026-12-25 13:30 and 2026-12-30 09:50. The state repository has no commit after 2026-12-25 13:27.
- No review or revise run directory is dated 2026-12-26 to 2026-12-30.
- No commit touched `kb/reports/` in the period, and no connect report names the article.
- The workflow-state directories of other checkouts under `/home/zby/llm/` have no file from the gap.
- Pull requests 203 and 206 to 209 touched the article and have no comments or reviews. Number 208 records validation and a comparison with the merged draft. Number 209 records validation, link checks and a check of its figures.

**Limit:** five of the 27 commits are authored by Claude and carry a cloud session link (`d02d4e636`, `9790f5b08`, `bf7a00f3d`, `4e39807ec`, `92b7bfd5a`). A review run in a cloud container, or by an in-session subagent, might leave no record here. "No record" is not proof that no review happened.

## 5. Cost

From `stdout.log` in each launch. Dollar figures cover Claude launches only.

| Target | Launches | Worker seconds | USD |
|---|---|---|---|
| E7 sweep | 9 | 513 | 6.70 |
| E1, E5, E6, E8 (Fable) | 4 | 282 | 3.28 |
| 14:23 sweep on the predecessor | 9 | 484 | 5.94 |
| Seven earlier sweeps on the predecessor | 69 | 2,814 | 36.19 |

Neon and Astra launches report no dollar figure. I did not total the predecessor's consultations or its revise run.

## Summary

- Up to 2026-12-25 13:24 the article and its predecessor were reviewed in short cycles: nine sweeps, one revise run, and paired consultations with Fable and Neon.
- Most findings got a matching change in the next commit. The two largest cases are `68c770e16`, after E1 and E2, and `b7b58361d`, after E7 and E8.
- After that the article was reframed at least twice (`b86cd04a0`, `8648e02c4`) in 16 commits with no stored review. The two-bet drafts that replaced it on 2026-12-30 had none either.

## Differences from the later period

| | 24 to 29 December | 30 to 31 December |
|---|---|---|
| Commits with a stored review shortly before or after | concentrated in the first 11 of 27 | from the eleventh of 21 on |
| Main instrument | open editorial consultations and one sweep | friction and critique reports |
| Gate, type and collection review of the article | once, on 12-25 | none |
| `commonplace-revise` on the article | none, one run on the predecessor | none |
| Reviewer told about the reader or the brief | yes, in most consultations | no |
| Findings | located problems with suggested fixes | weak inferences and opposing arguments, no edit plan |
| Response | mostly a matching change in the next commit | often rewording, with the central objection returning |

- **The consultations asked reader questions.** E1, E2 and E8 named "a researcher unfamiliar with Commonplace" or "a technical researcher new to Commonplace". E8 asked where a skeptical reader might disengage. The later reports did not ask this.
- **Both periods share one gap.** The reframings that changed what the article argues, `b86cd04a0`, `8648e02c4` and `0eea6adfe`, were committed without a stored review of the new text.
- **The comparison is not controlled.** The instrument, the models and the kind of edit changed together, so it does not show that consultations work better than friction reports.

**Omission in the later record:** its section "Earlier runs on predecessors" lists one revise run, one develop run, the 2026-12-23 revise run and the 2026-12-25 sweep. It omits the eight predecessor sweeps and all the consultations listed here.

## Not established

- Why the sweeps and consultations stopped after 2026-12-25. That needs the session traces.
- Whether the editor read each answer before the next edit. Timing and close wording support it but do not prove it.
- How each predecessor consultation finding was handled before the 14:23 runs. I checked the sweeps by quotation and read the consultations, but did not trace each finding.
