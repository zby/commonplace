# Gap list (draft 6, 2027-01-02)

Every disposition is a proposal. Nothing is adopted. Draft 6 adds experiment 7, on narrowing a review to one section or paragraph. "Later" means the last 21 of the 48 commits studied (12-30 to 12-31) and "earlier" means the first 27 (12-24 to 12-29).

## Outcome

The workshop asked which procedures could have found or made the article's changes without the operator.

- **The operator was the main detector in both periods.** They named the need for 16 of 20 traced later commits and 10 of 14 traced earlier ones. The other 14 of the 48 commits have no trace. One traced commit, a changed link text, started from an agent's unprompted proposal. None started from an automated pass alone.
- **Reviewers also found needs when the operator asked for a review.** Earlier consultations led to one commit (`68c770e16`) and contributed to others. Nothing shows that they would have found what the operator later raised.
- **No criterion or check tested here passed a controlled test.** The one draft 3 favoured failed its controls.
- **The automatic revision skill never ran on the article itself.** This workshop ran it once, on a copy. Of 12 later needs that applied, it fixed one in part, left two with the operator and missed nine.
- **Narrowing the review did not pass either.** A reviewer given one paragraph criticized the operator's sentence in all 15 core runs, but usually for another reason. It also found as much to say about paragraphs nobody later changed.

No tested remedy is ready to adopt.

### Seven experiments

| # | Tested | Rule | Verdict |
|---|---|---|---|
| [1](./experiments/01-draft-gates/results.md) | `unsupplied-step`, `unmotivated-passage` | None set in advance | `unmotivated-passage` found its known case in two of three models ([addendum](./experiments/01-draft-gates/results-addendum.md)). `unsupplied-step` warned on all five outside texts |
| [2](./experiments/02-after-edit-check/runs/results.md) | After-edit checks A and B | Two more core hits than "reread your edit" | Failed: one more each |
| [3](./experiments/03-objection-and-relation/runs/results.md) | `unanswered-first-objection`, `unstated-claim-relation` | Objection gate rejected at two false alarms on three controls | Objection gate rejected: three. Relation gate had no rule; it passed all six targets |
| [4](./experiments/04-intent-supplied/runs/results.md) | Intent packet, conversation packet, longer reply | Two net core hits; none means rejection | Both packets rejected (−1 each). Longer reply inconclusive (+1) |
| [5](./experiments/05-revise-trial/results.md) | One `commonplace-revise --full` run | None; four questions asked | Descriptive: see [the skill section](#the-automatic-revision-skill) |
| [6](./experiments/06-motivation-controls/runs/results.md) | `unmotivated-passage`, full and short | Withdrawn if both raise three false alarms in 12 cells | Withdrawn: six and three |
| [7](./experiments/07-focused-scope/results.md) | Review of one section (S) or one paragraph (P) against the whole article (W) | Two more core cases than W, at most 2.0 findings per control section or 1.0 per control paragraph, and at most 0.25 spurious per control | Focus does not help: cases found W 0, S 0, P 1 of 5; controls drew 2.25 (S) and 2.6 (P) findings |

### What draft 6 changes

| Item | Change | Why |
|---|---|---|
| Gap 3 | Still not supported; now also tested with a narrow scope | Experiment 7 |
| Gaps 1, 2 and 4 to 8 | Unchanged | Experiment 7 does not test them |
| Interpretation | Competition for attention now has direct evidence | Experiment 7 |
| Next experiments | 6 added | The retest experiment 7 proposes |
| Decisions | 3 updated, 12 added | The same |

Draft 5, in commit `999af81bb`, added the 27 earlier commits, gap 8, next experiment 5 and decisions 10 and 11.

### Findings that survived

| Finding | Evidence | Limit |
|---|---|---|
| Agent edits needed follow-up | Seven later commits and two earlier ones revisited agent edits at the operator's request | Not nine preventable failures: of the seven, three repair one paragraph and two were scored as preferences |
| Fresh readers find many valid problems, but rarely the operator's | Experiment 2: 73 other valid findings and two core hits in 45 replies | One model, one article |
| A full revise run can notice a missing cue, assign it and add one | Experiment 5 | One run |
| A full revise run can leave new reading problems that its rechecks do not report | Experiment 5: five such problems | One reader's judgment |
| A paragraph review looks at sentences that a whole-article review passes over | Experiment 7: operator's sentence criticized in 15 of 15 runs against 0 of 15; operator's reason given in 4 | The right paragraph was chosen for the reviewer, and each has only three or four sentences |
| Repeating a whole-article review mostly repeats its findings | Experiment 7: one finding recurs in 14 of 15 runs | One model; versions of one article |

### Tried and failed

| Candidate | Result |
|---|---|
| After-edit checks A and B | Both gained only case 04 |
| Intent and conversation packets | Gained nothing; each lost case 04 |
| Longer reply (up to ten findings) | One net hit, 19 findings read per hit, more spurious findings |
| `unanswered-first-objection`, `unsupplied-step` | Warned on nearly every text |
| `unstated-claim-relation` | Never warned |
| `unmotivated-passage`, full and short | Too many false alarms against the registered labels |
| Section scope | No core case found; nine of 15 runs reached the sentence for another reason |
| Paragraph scope | One more core case than the whole article. A sweep would return about 123 to 144 findings per article version, for about $10 |

## The earlier 27 commits

**What was compared.** Git diffs, session traces and stored review runs, as before ([ledger](./evidence/change-ledger-earlier.md), [requests](./evidence/operator-requests-from-traces-earlier.md), [runs](./evidence/review-and-revise-runs-earlier.md)). The article passed through four versions in this period. None is the two-bet text studied in drafts 1 to 4.

Who asked is counted over traced commits only: 13 of the 27 have no trace, and they include three of the four largest rewrites. Edit counts leave out three administrative commits and the four wholesale rewrites, one of them later.

| Measure | Earlier | Later |
|---|---|---|
| Operator named the need | 10 of 14 traced; 7 of 10 without moves, renames and relocated content | 16 of 20 traced |
| Agent diagnosis after a generic request | 3 of 14 | 2 of 20 |
| Outside comment the operator selected | 0 of 14 | 2 of 20 |
| Agent unprompted | 1 of 14 | 0 of 20 |
| Defect visible in the text: yes / partly / no | 4 / 14 / 3 of 21 | 8 / 8 / 4 of 20 |
| Motivation or layout as main reason | 2 of 21 (1 + 1) | 6 of 20 (3 + 3) |
| Motivation as any substantial part of the edit | 6 of 21 | 5 of 20 |
| Operator asked to correct recent agent text | 2 of 14 traced | 7 of 20 traced |
| Most removed words came from the same period | 14 of 21 | 18 of 20 |
| The same, not counting words from wholesale rewrites | 9 of 21 | 11 of 20 |
| Reviews found | One 36-criterion sweep, six consultations, one comment on a related report, one review inside a session | Five friction reports, two critiques |
| Response to findings | All 23 findings of the last sweep and consultation have a matching change in the next commit | Mostly rewording; three points got no visible response, and the central objection returned |

I computed the later figures for removed words with a script that first reproduced the earlier ledger's counts.

**What it shows**

- **The operator led in both periods.** The difference in rates is small for these numbers.
- **Agents reworked recent agent text in both periods.**
- **Motivation was not a late need.** It was part of as many edits early as late. It was the main reason less often, because early edits bundled it with changes to the argument.
- **Reviews stopped when the argument changed.** Until 12-25 the article was reviewed in short cycles. The last 16 commits have no stored run. The traces show one review there, by Fable, about an hour after the rewrite `8648e02c4`. It ran on a timer the operator had asked for, and its findings led to `92b7bfd5a`.

**Why this does not show that the consultations worked better**

- The comparison is uncontrolled. The instrument, models, article version and kind of edit changed together.
- The prompts differed in more than the brief. Three of the six consultations named an outside reader. The stored prompt shared by E1 and E2 also said where to look: the wiki choice and the transitions. Several of their findings are about those.
- The 12-25 sweep got no brief as far as the searched prompts show, and all 12 of its warnings also have a matching change. So uptake does not isolate the effect of the brief.
- A matching change shows that the passage changed. It does not show that the finding was right or the text better.
- Experiments 2 and 4 tested something else: whether a reader finds the operator's own need after one edit.

**Other limits.** Links from a review to a commit are inferred from text and timing. The untraced commits were made in another checkout, and reviews there or in cloud sessions may have left no record here. They are mostly one continuous stretch, not a random sample.

### Corrections to earlier evidence

The older files keep their text; some now start with a pointer to this list.

1. **Two conjectures already existed.** The later ledger's entry 1 says "One main conjecture became two separate bets". The replaced text (`b540c8edc`) already opened with the fixed-model conjecture and "a second, more ambitious conjecture". `0eea6adfe` changed the first from getting better with a fixed model to agents directing their own inquiry, and said that either could fail alone.
2. **`39d40ade1` does change prose.** Its message says "No prose changes" and its trailer names Opus. Its diff splits the first conjecture into 1a and 1b and adds tests for both. Commit `c8b20e855`, from Astra 11 seconds later, says those edits "were included in concurrent commit 39d40ade1". Do not attribute them to Opus.
3. **The later run record omits runs.** It leaves out eight predecessor sweeps and all the consultations. This reverses no draft 4 statement. "No catalog gate, type review or collection review ran on the two-bet text" still holds for the live article file. It does not hold for copies: this workshop ran gates on those in experiments 1 and 5. The skill also ran once on a predecessor draft, on 12-24, and published an edit.
4. **The stored sweep is older than that record says.** It calls the swept text "the article that `0eea6adfe` replaced". The sweep read the text of `b7b58361d`, which `b86cd04a0` replaced on 12-26, three wholesale rewrites before `0eea6adfe`.
5. **One rewrite was reviewed.** The earlier run record says `8648e02c4` had no stored review. That is true of stored runs, but the traces show the Fable review described above.

## What the failures have in common

**This section is interpretation.** Only experiment 7 tested a cause directly, and only in part.

- **Broad questions nearly always find something.** Their warnings do not separate texts.
- **The operator's corrections are a small part of what is wrong.** Readers found many other valid problems, so a low score does not mean a useless reader.
- **Supplying intent did not help.** This covers summaries given to fresh readers, not the editing agent's own memory.
- **Findings compete for attention, but that is only part of it.** With less text to review, the same model reached sentences it otherwise never mentioned. In 11 of 15 paragraph runs it still gave another reason than the operator's.
- **The labels were disputed too.** The scorers doubted one control label in experiment 3 and two in experiment 6. In case 12, the edit checkers and the focused reviewers found the sentence but mostly named a different harm. In experiment 7 the second scorer counted six of those replies as hits, and by its scores P would meet the detection condition. Judgments of these needs may not be stable across readers.

If the last point holds, a detector cannot be tested against one person's labels alone. So measure agreement first.

## The automatic revision skill

The skill never ran on the live article in either period. It ran once on a predecessor draft, on 12-24. Experiment 5 ran it on a copy of the text at `0eea6adfe`, before the operator asked for motivation. It took 28 launches, 11 min 42 s and $15.97 at list price.

**Observed in that run**

- **It noticed the stool case, by a narrow route.** The gate `core-claim-obscured` passed the text with an INFO finding. The compression synthesis carried that finding to the assessor.
- **It assigned the need to `readability-and-flow`,** which already says "State the point before the example".
- **The cue says what the case is, not why it matters:** "The case shows one discovery kept both as an explanation and as a program that tests it." The operator had asked what readers lose by skipping it.
- **It missed nine of the 12 applicable needs.** Three of those called for new ideas, so they are weak evidence against the skill.
- **Its edits left new problems.** The trial's reader found five, such as a closing question that lost its setup. Each recheck read the whole text for one criterion, and none reported them.
- **It found a sourcing problem the hand edits left** (decision 2).
- **Assessors and pass workers received the brief and purpose, but no collection contract.**

**Read from the instructions, not observed:** `--quick` runs no synthesis, and INFO-only results do not go to the assessor. A quick run would probably have lost the stool finding.

**Corrections to draft 3.** It said no pass has the job of adding orientation. That was too strong. Its gap 5 is now observed: the run found and routed the need, but met it only in part.

**Limits.** One run, one model family. The copy sat outside `kb/articles/`, so the articles contract was never applied. Workers could read today's linked notes, which affects one of the two needs left with the operator. The scorer knew the later history. The skill is meant for settled claims, and these were still changing.

## Gaps, re-ranked

The order is for adoption: cheap changes the operator can judge directly come first. Gap 3 matters most for research. No remedy has a measured benefit. Gap 8 is new and keeps the last number so that the others stay stable. For adoption I would place it third, after gap 2.

### 1. The operator retypes two instructions

On 12-31 they asked in four sessions to limit caveats and in three for a flow reread. `kb/instructions/revise-note.md` covers flow, but no skill routes to it.

**Untested proposal; needs operator decision.** Smallest change: two sentences in `kb/instructions/cp-skill-edit/SKILL.md`, "Save and validate" ([proposal](./proposals/standing-instructions.md)). Add "without changing the claim" to the caveat sentence, and omit the second placement. Collection contracts already limit caveats; the requests came anyway.

### 2. The purpose of an edit does not reach the next editor

`e168235f9` added a signpost the operator had asked for. `6a946d65d` removed its preview and skip instructions. The brief never recorded the need.

**Narrowed in draft 5.** The brief is sometimes used this way. `b7b58361d`, `4e39807ec` and `92b7bfd5a` recorded the operator's direction in it. Recording did not always protect the point: `a10ded720` reworded the entry from `4e39807ec` within 20 minutes. Who decided that is unknown.

**The brief also drifts from the article.** `8648e02c4` and `b540c8edc` changed what the article leads with and left the brief asking for the old lead. A review against the brief would have defended the wrong text. The [write-brief type](../../types/write-brief.md) already says to update the brief "in the same write" when a request conflicts with it. So the rule was missed, not missing. Both commits are untraced, so why is unknown.

**Untested proposal; needs operator decision.** Smallest change: in `cp-skill-edit`, step 2, ask whether to amend the brief when a request states a lasting reader need. For drift, the smallest change is a line in the same skill's "Save and validate" step: if the edit changed the lead or main claim, compare the brief's intent with it (decision 11). No proposal file exists. [Astra](./astra-5.md) would first test whether showing the constraint protects the passage. I agree.

### 3. Problems left by an edit are not caught before saving

Examples are a reply to an earlier draft, an unclear "someone" and a false parallel. The revise run left such problems too.

**Tested and not supported.** Smallest change: none. The [proposal](./proposals/cp-skill-edit-after-edit-check.md) offers a one-sentence stopgap; its evidence is one case, so I would not ship it.

Under the strict key, the readers in experiments 2 and 4 never hit cases 08, 10 or 12. The outcomes differ: silence in 08, the right words without the actor ambiguity once in 10, another harm in 12.

**A narrow scope does not close the gap.** In experiment 7, three paragraph runs on each of these cases gave one hit, in 10. I recommend against adding a section or paragraph pass to `commonplace-revise` or `cp-skill-edit`. A paragraph review is still useful when someone already doubts a passage: it costs about $0.20 and needs no change to the software. Treat its reason as a lead. What is missing for a sweep is a tested way to pick the few findings that matter (next experiment 6).

### 4. The revise skill can repair a cue without giving the reader a reason

**Untested proposal, from one run.** Smallest change: none yet. If the result repeats, extend "State the point before the example" in `kb/instructions/simplification-passes/readability-and-flow.md` to ask what the reader should take from the case. A whole-text reread after the edits is a larger candidate.

### 5. An extended case can start without telling the reader what to watch for

**Tested and not supported.** The registered rule withdraws the [proposed question](./proposals/unmotivated-passage-as-article-review-question.md) for `kb/articles/COLLECTION.md`.

- **Shown:** the full criterion found the stool case in two of three models. Both versions found one cold opening with both models, and stayed quiet on two of six controls expected to pass.
- **Not shown:** that either version separates cold openings from prepared ones.
- **Doubt:** the scorer doubts the labels of controls 2 and 6. Setting both aside does not rescue the short version, because Opus still rejected a prepared opening in control 3. It remains weak evidence that the question itself is useless.
- **When to ask, if a question ever passes:** once the main claims and the main example have settled. Earlier orientation edits seldom lasted: 8 of 24 new sentences in `cbfbfcab5`, 9 of 43 in `bf7a00f3d` and 22 of 57 in `d7859e92a` survived to the last version before the next wholesale rewrite. This is an inference about wasted effort. Readers of an unsettled draft still need orientation.
- **A fair retest needs** fresh texts, more cold openings, repeated runs, and passage labels agreed beforehand by two people or agents who did not write the criterion.

### 6. Reviewers receive neither the brief nor the collection contract

**Untested proposal; hold.** The [proposal](./proposals/brief-and-contract-to-reviewers.md) required a gain from experiment 4's intent packet. There was none. Target if revived: `src/commonplace/lib/review_workflows/gates.py`.

**Draft 5 keeps the hold but weakens its basis.** The gap is about gates and reports. Earlier consultations were told to use the brief or allowed to read it, and three of six named an outside reader. They returned located problems with suggested fixes, and most had a matching change in the next commit. That is a reason to test the consultation form, not to change the code: the sweep without a brief was followed just as closely. Experiment 4 also tested something narrower, a short packet of intent for checking one edit, not a whole-article review against the brief. Next experiment 5 separates these.

### 7. Missing steps and unanswered objections have no routine check

**Tested and not supported** as gates. `unsupplied-step` named nine problems that later commits addressed, so it may help as an occasional report. Smallest change: none ([proposal](./proposals/articles-review-questions.md), mostly withdrawn).

### 8. Nothing offers a review after a rewrite

Four commits replaced most of the article: `b86cd04a0`, `6df2d4d3d`, `8648e02c4` and `0eea6adfe`. None has a stored review of the new text before it was committed. `0eea6adfe` got its first review a day and ten commits later. `8648e02c4` got one within about an hour, because the operator had set a timer. For the other two no review is recorded, which may reflect missing records.

Only one rewrite clearly discarded freshly reviewed text: `b86cd04a0`, 23 hours after a sweep and a whole-article consultation. I did not find this in the later period. The text `0eea6adfe` replaced had one recorded review, three days earlier.

I found no step in `cp-skill-edit`, `cp-skill-write` or the articles contract that offers a review at this point. `commonplace-review status` marks old results stale, but someone has to ask.

**Untested proposal; needs operator decision.** Smallest change: in `cp-skill-edit`, after an edit that replaces most of a document, offer one consultation that names the reader and the brief. Offer it when the operator says the argument has settled, since a rewrite may be replaced within a day. The four earlier Fable consultations cost $3.28 together; the sweep cost $6.70. The benefit rests on one case, `92b7bfd5a`.

### Dropped as proposed changes

- **A rule for needs prompted by outside comments.** Outside comments prompted two commits. The replay did not show that an outsider was necessary.
- **A rule against maximal responses.** One case, scored as a preference.

## The operator's premise

The premise: articles need attention to what human readers require, such as motivation, and notes for agents often have similar needs.

- **Supported:** the operator raised motivation in three sessions. Similar requests recur in six supporting notes ([astra-3](./astra-3.md)).
- **Narrowed:** motivation was the main need in only two later commits. No explicit operator request for it was found among the 14 traced earlier ones, although six earlier edits include some. In the clear case among the notes, an edit displaced a cue that already existed. The remedy there is to preserve it.
- **No longer supported:** that a working criterion exists. The need is real for this operator, but no detector for it has passed a test.
- **Untested:** whether agents use a note better when the cue is present.

## Next steps that do not need a detector

These need only your word:

1. Add the caveat and flow sentences to `cp-skill-edit` (gap 1). The earlier traces include two generic flow requests, so the flow request is not new to 12-31.
2. Route `revise-note.md` from `cp-skill-edit`, or retire it (gap 1).
3. Record lasting reader needs in the brief (gap 2), preferably after the constraint-survival experiment below.
4. Update the article's brief, which still says "Agents using fixed models"; the article says "a research system".
5. Offer one consultation when a rewritten article settles (gap 8).
6. Compare the brief with the article after a change of lead (gap 2).

## Next experiments

Sizes are rough.

1. **Editor pilot** ([Astra's design](./astra-5.md)). Take 40 live editing sessions over up to six weeks. After the draft is frozen, assign either "Reread your edit before saving" or the one-sentence stopgap. Blind judges look for replies to the conversation. Decides whether the stopgap merits replication.
2. **Constraint survival.** Ask an editor to revise the text before `6a946d65d`, with and without the signpost's purpose in the brief. About ten runs. Decides gap 2.
3. **Repeat the revise trial** on three texts inside their own collections. About $16 and 12 minutes each, if like the first. Decides whether gap 4 recurs.
4. **Fair retest of the motivation question,** as described in gap 5. About 12 texts, two models and three runs each: 72 reviews per wording. Decides whether to reopen gap 5.
5. **Replay of the consultation form** (new). Use the article at `0eea6adfe` and `bcb3d43f3`, each with its brief from that commit. Compare three prompts: the whole-article consultation E8 with its passage hints removed; the same prompt without reader and brief; and the friction criterion. Two models and three runs each: 36 reviews, about $30 if each costs what the earlier Fable consultations did. Score blind, counting the operator's later needs separately from other valid findings. Fix the rule before the runs; I suggest that the reader and brief must add at least two of the operator's needs in both models. Decides gap 6 and which review gap 8 should offer. It cannot show whether editors act on the findings.

6. **Sweep, then select** (new). Review every paragraph of two or three unseen article versions before anyone knows what the operator will correct. A separate worker, blind to the corrections, picks the ten findings most worth an author's time. Compare how many operator corrections survive with ten findings from a whole-article review. About 50 launches and $10 for one version. Two people or agents should agree the labels first. Decides whether a paragraph sweep is ever worth offering.

Experiments 1, 3, 4 and 6 need new material. The [runbook](./RUNBOOK.md) says how to prepare it and which scripts to run.

## Method notes for the next workshop of this kind

- **Rules fixed before the runs worked.** They overturned the top remedies of drafts 2 and 3.
- **Held-out keys and masked scoring worked, imperfectly:** some replies echoed their check.
- **Whoever writes a criterion should not choose or label its controls.** One session did both in experiment 6.
- **Test on outside controls early.**
- **Workers saw recent commit subjects** through the harness. Some hinted at the answers. Run them in a checkout without that history.
- **Old copies still link to today's notes.** Freeze linked files too.
- **Check worker permissions first.** Neon's independent worker could not run `git`.
- **One run per cell cannot separate a small effect from variation.** Use fewer arms and more repeats.

## Limits

One article, one operator and eight days, with no trace for 14 of 48 commits. Only two one-run cells per arm, in experiment 7, used earlier versions of the article. The history shows accepted commits, not needs nobody raised. Each result had one scorer.

## Decisions for the operator

1. May the caveat and flow sentences go into `cp-skill-edit` now, untested? (both / one / neither)
2. The article says "an agent made 21 local repairs" and "At that person’s request". Its linked case study says neither: it names no author for the repairs and says "an investigator" ran the later test. Git records suggest both may be true. Which should change? (article / case study / neither)
3. Which of the six next experiments should run? I would run next experiment 5 before reopening gap 6, and 6 before offering any paragraph sweep. (numbers / none)
4. Should agents ask about amending the brief when you state a lasting reader need? (now / after the constraint-survival experiment / no)
5. Do you accept withdrawing the motivation question unless a fair retest passes? (yes / no)
6. Should `revise-note.md` be routed from `cp-skill-edit`, or retired? (route / retire)
7. Should the article's brief now say "a research system"? (yes / no)
8. The only sweep of the article ran on 12-25, four wholesale rewrites ago. Was leaving the later text out deliberate? If not, should agents offer one when its claims settle? (deliberate / offer)
9. Should the article explain "how the two arguments got in each other’s way"? All three models flagged it in experiment 1, and it is still there. (yes / no)
10. After an edit that replaces most of an article, should agents offer one consultation naming the reader and the brief? This differs from decision 8, which is about the gate sweep. (when you say it has settled / after every rewrite / no)
11. When an edit changes the lead or main claim, should `cp-skill-edit` require comparing the brief with it before saving? The type spec already asks for the update. (yes / no)
12. Do you accept adding no section or paragraph pass to `commonplace-revise` or `cp-skill-edit`, unless next experiment 6 supports one? (yes / no)

## Inputs

Drafts 3 to 5; the [evidence files](./evidence/); the results linked above; [astra-3](./astra-3.md), [astra-5](./astra-5.md), [neon-4](./neon-4.md) and [neon-5](./neon-5.md); the five [proposals](./proposals/). For decision 2: the [article](../../articles/research-program.md), its [case study](../../reference/case-studies/who-reconsidered-the-two-concept-formation-notes.md), and commits `8ad70cff8` (agent model trailer) and `d1c425bd3` (protocol says the operator commissioned the test).
