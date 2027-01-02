# Review and revise runs on the research program article

> **Pointer added 2027-01-02:** this record omits runs and misdates the stored sweep; see "Corrections to earlier evidence", items 3 and 4 in [gaps.md](../gaps.md).

Source: `kb/workflow-state/data/` (read 2026-12-31 about 18:10 +0100), the captured inputs and logs inside each run, and git. No worker was launched. Runs from `20261231T171130Z` on are this workshop's own experiments and are excluded. Coordinator-side session traces were not read, so this file does not say who asked for a run or why an editor kept or dropped a finding.

Abbreviations:

- `RUNS` = `kb/workflow-state/data/current/review/runs/v2`
- `RESULTS` = `kb/workflow-state/data/current/review/results/kb/articles/research-program.md`
- Run ids are UTC. Local time is +0100, so run `103621Z` started at 11:36 local.
- **Recorded** marks what a file states. **Inferred** marks my reading of text and timing.

## Main result

1. **`commonplace-revise` never ran on the article in the period.** There is no run directory for it under `RUNS/revise/kb/articles/` or `RUNS/rewrite/`, and `commonplace-revise decisions` lists nothing for it. So on this article there was no assessor, plan, automated edit, held candidate, recheck or stop.
2. The machinery did seven single-criterion **report reviews** on 2026-12-31: five composition-friction checks and two critiques. Reports give no pass/warn/fail.
3. **No catalog gate, type review or collection review ran on the two-bet text.** The stored results for those 36 criteria are from 2026-12-25 and judge the article that `0eea6adfe` replaced. `commonplace-review status kb/articles/research-program.md` shows all 36 as `stale (note)`.
4. The eight later commits on 2026-12-30 had no review before or between them. No run directory is dated 2026-12-29 or 2026-12-30.
5. All 21 commits are hand edits by an in-session agent. Several respond to report findings (inferred, see section 3), but none contains output of an automated pass.

## 1. Timeline

### Runs on the article in the period

Each run is one launch with one criterion, and all seven were delivered. "Text reviewed" compares the captured `inputs/note.md` with the commits.

| # | Run (UTC) | Local | Criterion | Model | Text reviewed | Outcome |
|---|---|---|---|---|---|---|
| R1 | `20261231T103621Z` | 11:36 | friction | opus, medium | exactly `88d01292a` | report, SURVIVES |
| R2 | `20261231T104005Z` | 11:40 | friction | fable, medium | uncommitted, between `88d01292a` and `6a946d65d` | report, SURVIVES |
| R3 | `20261231T104005Z-2` | 11:40 | critique | gemini-4-neon, high | same text as R2 | report, attack `lands` |
| R4 | `20261231T114244Z` | 12:42 | friction | fable, medium | uncommitted, just before `065d56aa0` | report, SURVIVES |
| R5 | `20261231T130334Z` | 14:03 | friction | fable, medium | uncommitted, between `f7563c9bb` and `b2f686f4d` | report, SURVIVES |
| R6 | `20261231T130334Z-2` | 14:03 | critique | gemini-4-neon, high | same text as R5 | report, attack `lands` |
| R7 | `20261231T131442Z` | 14:14 | friction | fable, medium | exactly `b2f686f4d` | report, SURVIVES |

Only the latest report per criterion is in `RESULTS`: R7 (`kb/instructions/composition-friction-gate.md`) and R6 (`kb/instructions/critique-note.md`). R1 to R5 survive only in their run directories (`RUNS/<run>/calls/launches/*/writable/outputs/review.md`).

**Correction to the task brief:** many runs between 10:59Z and 14:35Z are on other files (next table). Only R4 to R7 in that window are on the article.

### Runs on related files the same day

| Runs (UTC) | Target | What ran |
|---|---|---|
| `081346Z` to `083753Z` | `kb/theory/recombining-familiar-concepts-can-yield-a-new-distinction.md` | gates, critique, friction, compression, role |
| `092815Z` to `092956Z` | `kb/theory/training-is-cheapest-only-for-use-counts-between-its-break-even.md` (cost note; the article links `with-intermediate-setup-…`) | gates, compression, role |
| `094338Z` to `094626Z`, `123850Z` to `124007Z` | `kb/theory/a-knowledge-base-can-organize-proposals-for-its-own-reorganization.md` | same, twice |
| `095313Z` to `095916Z` | two notes in `kb/theory/questions/` | gates, critique, friction, compression, role |
| `103009Z` | `kb/work/research-program/related-research-programs.md` | critique |
| `105952Z` to `110409Z` | `kb/work/research-program/what-should-the-next-hundred-agent-runs-buy.md` | 34 gates, collection, critique, friction, compression, role |
| `110934Z` to `111040Z` | `kb/work/research-program/research-programs-comparison.md` | 34 gates, collection, critique, friction, compression, role |
| `125646Z` to `125815Z` | `kb/theory/the-bitter-lesson-may-favor-automating-knowledge-organization.md` | gates, critique, friction, compression, role |
| `143436Z`, `143436Z-2` | `kb/articles/research-programs-comparison.md` | friction, critique |

**The supporting notes and the comparison got the gate sweep. The article itself did not.**

### Earlier runs on predecessors

- **2026-12-18, `RUNS/revise/kb/work/research-programme-rewrite/draft-research-article/20261218T102809Z`**: `--full`. Outcome `needs-continuation`, plan with zero passes, no `published.json`. Grounding-alignment failed.
- **2026-12-19, `kb/workflow-state/data/current/develop/program.6OYCl8KW/`**: develop run on the same draft. Candidate 01 blocked, 02 accepted and written.
- **2026-12-23, `RUNS/revise/kb/work/intellectual-generations/research-program/20261223T230611Z`**: `--full` with `--apply-proposals`, the only revise run that changed an ancestor of this article. Details in section 6.
- **2026-12-25, `RUNS/20261225T121959Z`**: 36 criteria on the article (34 gates, type, collection), opus, 9 launches.

## 2. Findings per run

Friction rates inferential joints `UNSUPPORTED`, `THIN` or `HOLDS`. None of the reports proposes an edit plan.

### R1, friction, opus

1. UNSUPPORTED: no reason why more capable starting models favor text over training (bet 2).
2. UNSUPPORTED: autonomy could raise uses per version as well as revisions, so the reinforcement between bets is not shown.
3. THIN: "much of the progress will have to come from methods that change too quickly" is a condition, not argued.
4. THIN: skill at finding counterexamples does not show an agent would turn it on its own methods unprompted.
5. THIN: the three-team comparison names a mixed team but predicts only between the restricted teams; no threshold.

### R2, friction, fable

1. UNSUPPORTED: "if those savings outpace improvements in training" is the only route from cost to bet 2 and has no support.
2. THIN: the few-uses condition in the reinforcement paragraph contradicts the later "million times" example.
3. THIN: the stool case compares a program with a pass count, not text with model weights.
4. THIN: the prediction has no capability threshold and no operational outcome measure.
5. THIN: same counterexample-skill sentence as R1.4.

### R3, critique, Neon

1. "Leaves open … text or in model weights" does not answer the scaling objection (credit assignment, retrieval, explicitness).
2. Generate-and-verify helps only where an external verifier exists.
3. The per-method cost comparison misses that training raises general research skill.
4. The three-team test handicaps the weights-only team by denying it retained code and records.

### R4, friction, fable

1. UNSUPPORTED: bet 2 is about progress; its only argument is about cost under equal effectiveness.
2. UNSUPPORTED: the counterexample-skill sentence, third time.
3. THIN: few uses per version, third time.
4. THIN: "narrow training's advantage from both ends" assumes training cost stays fixed.
5. THIN: recombination answers a weaker objection than the Javed and Sutton one it cites.

### R5, friction, fable

1. UNSUPPORTED: the bet that enough leads will pay off is not sized against what training would teach.
2. UNSUPPORTED: the weights-only team is not defined, since all teams may keep notes and programs.
3. THIN: agents refuting objections filters by defensibility, not importance.
4. THIN: one imagined case does not show *The Bitter Lesson* is silent on retention form.
5. THIN: "the range where training wins could shrink" rests on an unquantified checking asymmetry.

### R6, critique, Neon

1. Explain how a text store scales past credit-assignment, activation and shared-blind-spot limits.
2. Bridge or narrow the step from the cost table to bet 2.
3. Remove two confounds from the bet 2 test: code bundled with prose, and upstream training of stronger models.
4. Separate inspectable code from prose rules a model interprets; the explainability claim is too wide.

### R7, friction, fable

1. UNSUPPORTED: why capability favors text is asserted, and the article lists effects in both directions.
2. UNSUPPORTED: "We're betting that enough of those leads will pay off" reads as if the table prepared it.
3. THIN: "That's how we hope to turn more computation into …" points back to a question, not a mechanism.
4. THIN: a text change may also need checks across tasks.
5. THIN: retention form, same as R5.4.

### The 2026-12-25 sweep (superseded text)

Nine of 36 criteria warned, none failed; findings are in the matching files under `RESULTS`:

- `prose/riddle-and-suspense`: totals "can mislead", without saying how before the reader calculates.
- `prose/mannered-prose`: the heading "Building instruments for our own research".
- `sentence/parsing-ambiguity`: "learn some lessons in writing".
- `sentence/local-redundancy`: two restating phrases.
- `sentence/misleading-link-text`: one link.
- `semantic/underspecified-assertions`: two undefined comparison measures.
- `accessibility/unidentified-references`: Sutton, and Oak Lab with Javed.
- `kb/articles/COLLECTION.md`: a material limit of the pilot omitted.
- `kb/articles/types/article.md`: the description reads as an abstract.

## 3. Runs aligned with commits, and what happened to each finding

| Local time | Event |
|---|---|
| 12-30 09:50 to 13:30 | `0eea6adfe` to `bcb3d43f3`, nine commits, no review |
| 12-31 09:13 to 10:59 | reviews of supporting notes |
| 10:49 | `20e5541ca` |
| 11:32 | `88d01292a` |
| 11:36 | **R1** |
| 11:40 | **R2, R3**, on a text already changed after R1 |
| 11:54, 11:57 | `6a946d65d`, `50c6eabac` |
| 12:09 | gate sweep of the comparison draft |
| 12:17, 12:26 | `89bd887ea`, `b6b777b84` |
| 12:42 | **R4** |
| 12:46 | `065d56aa0` |
| 14:01 | `f7563c9bb` |
| 14:03 | **R5, R6** |
| 14:07 | `b2f686f4d` |
| 14:14 | **R7** |
| 14:21 | `a3f630088` |
| 14:34, 14:49 | `7115d37df`, `9bd7a5f55`: no review afterwards |

The final text `9bd7a5f55` has never been reviewed under any criterion.

**No disposition is recorded for any finding.** I found no accept, reject or defer record for the article. "Response" below is inferred from the next text.

| Finding | Response in the text |
|---|---|
| Why capability favors text (R1.1, R2.1, R4.1, R7.1) | Raised by four of the five friction runs. Wording changed in `6a946d65d`; `a3f630088` added "Our hunch is that …". |
| Few uses per version (R1.2, R2.2, R4.3) | Reworded before R2 and in `6a946d65d`. After R4 raised it again, unchanged to the end. |
| Methods that change too quickly (R1.3) | Sentence gone before R2. |
| Counterexample skill (R1.4, R2.5, R4.2) | Left after R1 and R2. Removed in `065d56aa0`. |
| Bet 2 test design (R1.5, R2.4, R3.4, R5.2, R6.3) | Rewritten before R2, in `6a946d65d` and in `b2f686f4d`. The final text still denies the third team the new code, so the R3/R6 objection stands. |
| Program versus count, not weights (R2.3) | No change to that comparison. |
| Scaling of a text store (R3.1, R6.1) | One sentence added in `6a946d65d`, dropped before R5. Another added in `b2f686f4d`, dropped in `a3f630088`. |
| Generate-and-verify (R3.2) | Example added in `6a946d65d`; the paragraph and both links were gone before R5. |
| General skill from training (R3.3, R6.2) | Partly: a sentence in `6a946d65d`, "The table compares costs for one method" in `b2f686f4d`. |
| Both ends (R4.4) | Reworded in `065d56aa0`. |
| Recombination answers a weaker objection (R4.5) | The passage was expanded with the departure-time story; the objection is not answered. |
| Leads pay off (R5.1, R7.2) | Reworded in `b2f686f4d`; turned into a question in `a3f630088`. |
| Triage of objections (R5.3, R7.3) | Reworded in `b2f686f4d` and `a3f630088`. |
| Retention form (R5.4, R7.5) | Unchanged from `0eea6adfe` to `9bd7a5f55`. |
| Local checking (R5.5, R7.4) | Unchanged after R5. |
| Explainability (R6.4) | "That is the explainability we gain" deleted in `b2f686f4d`. |

**Pattern (inferred):** findings mostly led to rewording, removal, or turning a claim into a question. The central objection came back after each rewording.

## 4. What the machinery never raised

### Substantive changes with no stored finding on this text

| Change | Commit |
|---|---|
| Say what the stool case will show, what it costs the reader and what to read if skipping | `e168235f9` |
| Number the two bets | `4bb5d1cd7` |
| Tie each failure case to its bet; first bet fails on stalled inquiry, not on human help; both framed as suppositions | `af5573409` to `44a441d2b` |
| Say what *The Bitter Lesson* argues against, and that our wiki is the case it would apply to | `52ba96ce5`, `bcb3d43f3` |
| What the team would do with more computation; the unresolved frontier; parallel review of dozens of notes | `20e5541ca`, `f7563c9bb` |
| Levine's reason for updating weights | `20e5541ca` |
| Recombination can yield a new distinction | `20e5541ca` |
| How the two bets could reinforce each other | `88d01292a` |
| Invitation to challenge claims and contribute | `20e5541ca` |
| Cost ranking as a table, replies as a list, less bold | `50c6eabac` |
| Pull quotes, opening reordered, short paragraphs merged, some subheads removed | `065d56aa0` |
| Comparison article linked, then moved to the closing | `89bd887ea`, `b6b777b84` |
| Departure-time story: regrouping reports exposes a new distinction | `b2f686f4d` |
| First bet restated as a research *system* around a fixed model | `b2f686f4d`, `a3f630088` |
| "How should the next investigator acquire it?" opens the training section | `a3f630088` |
| Practical aim in the conclusion stated as what the system would help us do | `a3f630088` |
| A link can surface a finding the agent did not seek | `7115d37df` |
| Writing the wiki versus discovering how to organize it | `9bd7a5f55` |

Limits on this table:

- R3 and R6 raise retrieval and scaling in general terms, which is near the last two rows. Neither asks for those distinctions.
- "Never raised" is not "could not be raised". The relevant gates were not run on this text. `prose/riddle-and-suspense` tests whether a reader knows what to look for in an example, which is close to `e168235f9`.

### Findings ignored, rejected or deferred

No rejection or deferral is recorded, so no reasons exist to report. By text, R2.3, R5.4/R7.5, R5.5/R7.4 and the last repeat of the few-uses finding (R4.3) got no visible response.

### The split-out comparison article

- `110934Z` runs on the workshop draft: 34 gates, collection, four warnings: Commonplace not identified, title broader than body, external projects cited without tracked sources, one ambiguous "while" clause. Critique and friction both said the four entries do not answer one question in the same sense.
- `143436Z` runs on the article: friction rated "Schmidhuber's example raises a question for us" UNSUPPORTED, because the article does not say what the agent setting lacks. The critique asked for explicit comparison axes and reported a mismatched example and citation. The reviewed text matches neither committed version of that file from before the run; `078472206` is the later commit.

## 5. Cost

From `stdout.log` in each launch. Dollar figures are what Claude Code reports; the antigravity (Neon) runs report none. Input is uncached plus cache-creation tokens for Claude, and `input_tokens` for Neon.

| Target | Launches | Worker seconds | USD (Claude only) | Input | Cache read | Output |
|---|---|---|---|---|---|---|
| Article, R1 to R7 | 7 | 656 | 4.22 | 385k | 1.31M | 71k |
| Article, 2026-12-25 sweep | 9 | 513 | 6.70 | 625k | 1.99M | 65k |
| Comparison (draft and article) | 19 | 808 | 7.21 | 715k | 2.96M | 98k |
| `what-should-the-next-hundred-agent-runs-buy` | 17 | 814 | 7.51 | 731k | 2.49M | 99k |
| Five supporting theory targets, listed below | 130 | 6,518 | 58.93 | 5.66M | 20.20M | 791k |

- The five theory targets are the recombining, cost, reorganization and Bitter Lesson notes, and the pair of question notes reviewed together.
- Wall time was 44 to 72 seconds per friction run and about 3 minutes per critique.
- On 2026-12-31 the article received 7 of 174 review launches.
- 16 `commonplace-sub-worker` launches also ran that day: 12 connect-discovery jobs and 4 editorial-feedback jobs on two theory notes (`kb/workflow-state/data/current/sub-worker/`). None targeted the article. Two were told to check a note against it.

## 6. Structural observations

### What reviewers of the article received

- Each launch got `criterion.md`, `note.md` and three output-contract files (`RUNS/<run>/calls/launches/*/inputs/`). **It did not get the write brief, `COLLECTION.md` or the article type.** The prompt names no reader and no purpose.
- The captured note declares `brief: research-program.brief.md`, but tool calls in all seven runs show no worker opened it or `kb/articles/COLLECTION.md`. The prompt limits reading to files the note links to.
- The five Claude workers' transcripts contain the project `CLAUDE.md` text, so its general writing rules were in context. I did not check this for Neon.
- The two criteria look for weak inferences and the strongest opposing case. Neither asks what a reader needs, expects or should attend to. The friction report does end with "For the human", which tells the *author* where to look.

### What a `--full` revise run would have received

Read from `_assessment_request` in `src/commonplace/lib/review_workflows/revise.py` and the 2026-12-23 run's inputs:

- **Purpose and reader: yes.** The assessor gets the write brief, the operator's `--purpose` if given, and `kb/instructions/assess-purpose.md`, whose first step is to name the reader and their question. Edit passes also get `purpose`, `brief`, `must-keep` and `scope`.
- **Collection contract: only indirectly.** It is a review criterion. The assessor sees the resulting review only if it warns or fails; the contract is not an assessor input.
- **Article type:** same, as a review criterion.
- The article's brief states intent, claims to keep and exclusions. It does not name a reader. "Highly technical readers with no KB context" is in `COLLECTION.md`, which the assessor does not receive.

### Human readers, motivation and attention

- A search of `kb/instructions/review-gates/` for "motivat", "attention" and "human reader" finds one relevant hit: a link title in `prose/proportion-mismatch.md`. 23 of 43 files there mention "reader" in some form.
- The closest existing checks are `prose/riddle-and-suspense` (does the reader know what to look for), `compression-bundle/core-claim-obscured` and `kb/instructions/simplification-passes/readability-and-flow.md`. All ask that the point come early. I found none that asks whether the text gives a reason to care or to spend effort.
- **Possible conflict:** `structural/general-before-specific` warns when a section exemplifying a rule comes before the rule. The articles contract prefers "a concrete case before a new abstraction" when the case makes the mechanism easier to see.
- `kb/work/research-program/reader-perspective-pass.md` is a prompt that simulates a first-time reader section by section. It sits in the workshop and is not wired into any run recorded here.

### What the one successful ancestor run shows

`RUNS/revise/kb/work/intellectual-generations/research-program/20261223T230611Z` (26 launches; assessor `gpt-6.3-astra`):

- The assessor proposed a purpose naming "a researcher new to Commonplace", and selected two passes: `readability-and-flow` and `plain-wording`.
- The published edit moved the paragraph stating the program's aim ahead of the worked example, tied the last section to scarce attention, and split one sentence. That is a change of the same kind as `e168235f9`, so **the pipeline can make some reader-orientation edits when it runs**.
- Rechecks: `core-claim-obscured` warn to pass; `marginal-value-redundancy` still warn; `parsing-ambiguity` warn to fail.
- It left local claim defects as questions for the operator. `episode.md` records that the approved corrections were then made by hand.
- By `kb/instructions/simplification-passes/execute-a-revision-pass.md`, passes may not add claims. Most rows in section 4 add a claim, story or distinction, so no pass could have made them (inferred).

## Not established

- Why friction and critique were chosen, and why no gate sweep or revise run was made on the article. That needs the session traces.
- Whether the editor read each report before the next edit. Timing and text fit that reading but do not prove it.
- Findings of the supporting-note reviews were not read in detail. Some article changes may trace to them.
