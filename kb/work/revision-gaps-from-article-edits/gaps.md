# Gap list (draft 4, 2026-12-31, final for this session)

Every disposition is a proposal. Nothing is adopted.

## Outcome

The workshop asked which procedures could have found or made the article's changes without the operator.

- **The operator was the main detector.** They named the need for 16 of 21 commits. Two followed their generic flow requests, two followed outside comments they selected, and one has no trace. No commit is known to have started from an unprompted agent or an automated pass alone.
- **No criterion or check tested here passed a controlled test.** The one draft 3 favoured failed its controls.
- **The automatic revision skill ran once, on a copy.** Of 12 later needs that applied, it fixed one in part, left two with the operator and missed nine.

The gaps are well described; no tested remedy is ready to adopt.

### Six experiments

| # | Tested | Rule | Verdict |
|---|---|---|---|
| [1](./experiments/01-draft-gates/results.md) | `unsupplied-step`, `unmotivated-passage` | None set in advance | `unmotivated-passage` found its known case in two of three models ([addendum](./experiments/01-draft-gates/results-addendum.md)). `unsupplied-step` warned on all five outside texts |
| [2](./experiments/02-after-edit-check/runs/results.md) | After-edit checks A and B | Two more core hits than "reread your edit" | Failed: one more each |
| [3](./experiments/03-objection-and-relation/runs/results.md) | `unanswered-first-objection`, `unstated-claim-relation` | Objection gate rejected at two false alarms on three controls | Objection gate rejected: three. Relation gate had no rule; it passed all six targets |
| [4](./experiments/04-intent-supplied/runs/results.md) | Intent packet, conversation packet, longer reply | Two net core hits; none means rejection | Both packets rejected (−1 each). Longer reply inconclusive (+1) |
| [5](./experiments/05-revise-trial/results.md) | One `commonplace-revise --full` run | None; four questions asked | Descriptive: see [the skill section](#the-automatic-revision-skill) |
| [6](./experiments/06-motivation-controls/runs/results.md) | `unmotivated-passage`, full and short | Withdrawn if both raise three false alarms in 12 cells | Withdrawn: six and three |

### Findings that survived

| Finding | Evidence | Limit |
|---|---|---|
| Agent edits needed follow-up | Seven commits revisited earlier agent edits at the operator's request | Not seven preventable failures: three repair one paragraph, and two were scored as preferences |
| Fresh readers find many valid problems, but rarely the operator's | Experiment 2: 73 other valid findings and two core hits in 45 replies | One model, one article |
| A full revise run can notice a missing cue, assign it and add one | Experiment 5 | One run |
| A full revise run can leave new reading problems that its rechecks do not report | Experiment 5: five such problems | One reader's judgment |

### Tried and failed

| Candidate | Result |
|---|---|
| After-edit checks A and B | Both gained only case 04 |
| Intent and conversation packets | Gained nothing; each lost case 04 |
| Longer reply (up to ten findings) | One net hit, 19 findings read per hit, more spurious findings |
| `unanswered-first-objection`, `unsupplied-step` | Warned on nearly every text |
| `unstated-claim-relation` | Never warned |
| `unmotivated-passage`, full and short | Too many false alarms against the registered labels |

## What the failures have in common

**This section is interpretation.** No experiment tested why the detectors failed.

- **Broad questions nearly always find something.** Their warnings do not separate texts.
- **The operator's corrections are a small part of what is wrong.** Readers found many other valid problems, so a low score does not mean a useless reader.
- **Supplying intent did not help.** This covers summaries given to fresh readers, not the editing agent's own memory.
- **The labels were disputed too.** The scorers doubted one control label in experiment 3 and two in experiment 6. In case 12, every reader found the sentence but named a different harm. Judgments of these needs may not be stable across readers.

If the last point holds, a detector cannot be tested against one person's labels alone. So measure agreement first.

## The automatic revision skill

The skill never ran on the live article in this period. Experiment 5 ran it on a copy of the text at `0eea6adfe`, before the operator asked for motivation. It took 28 launches, 11 min 42 s and $15.97 at list price.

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

The order is for adoption: cheap changes the operator can judge directly come first. Gap 3 matters most for research. No remedy has a measured benefit.

### 1. The operator retypes two instructions

On 12-31 they asked in four sessions to limit caveats and in three for a flow reread. `kb/instructions/revise-note.md` covers flow, but no skill routes to it.

**Untested proposal; needs operator decision.** Smallest change: two sentences in `kb/instructions/cp-skill-edit/SKILL.md`, "Save and validate" ([proposal](./proposals/standing-instructions.md)). Add "without changing the claim" to the caveat sentence, and omit the second placement. Collection contracts already limit caveats; the requests came anyway.

### 2. The purpose of an edit does not reach the next editor

`e168235f9` added a signpost the operator had asked for. `6a946d65d` removed its preview and skip instructions. The brief never recorded the need.

**Untested proposal; needs operator decision.** Smallest change: in `cp-skill-edit`, step 2, ask whether to amend the brief when a request states a lasting reader need. No proposal file exists. [Astra](./astra-5.md) would first test whether showing the constraint protects the passage. I agree.

### 3. Problems left by an edit are not caught before saving

Examples are a reply to an earlier draft, an unclear "someone" and a false parallel. The revise run left such problems too.

**Tested and not supported.** Smallest change: none. The [proposal](./proposals/cp-skill-edit-after-edit-check.md) offers a one-sentence stopgap; its evidence is one case, so I would not ship it.

Under the strict key, fresh readers never hit cases 08, 10 or 12. The outcomes differ: silence in 08, the right words without the actor ambiguity once in 10, another harm in 12.

### 4. The revise skill can repair a cue without giving the reader a reason

**Untested proposal, from one run.** Smallest change: none yet. If the result repeats, extend "State the point before the example" in `kb/instructions/simplification-passes/readability-and-flow.md` to ask what the reader should take from the case. A whole-text reread after the edits is a larger candidate.

### 5. An extended case can start without telling the reader what to watch for

**Tested and not supported.** The registered rule withdraws the [proposed question](./proposals/unmotivated-passage-as-article-review-question.md) for `kb/articles/COLLECTION.md`.

- **Shown:** the full criterion found the stool case in two of three models. Both versions found one cold opening with both models, and stayed quiet on two of six controls expected to pass.
- **Not shown:** that either version separates cold openings from prepared ones.
- **Doubt:** the scorer doubts the labels of controls 2 and 6. Setting both aside does not rescue the short version, because Opus still rejected a prepared opening in control 3. It remains weak evidence that the question itself is useless.
- **A fair retest needs** fresh texts, more cold openings, repeated runs, and passage labels agreed beforehand by two people or agents who did not write the criterion.

### 6. Reviewers receive neither the brief nor the collection contract

**Untested proposal; hold.** The [proposal](./proposals/brief-and-contract-to-reviewers.md) required a gain from experiment 4's intent packet. There was none. Target if revived: `src/commonplace/lib/review_workflows/gates.py`.

### 7. Missing steps and unanswered objections have no routine check

**Tested and not supported** as gates. `unsupplied-step` named nine problems that later commits addressed, so it may help as an occasional report. Smallest change: none ([proposal](./proposals/articles-review-questions.md), mostly withdrawn).

### Dropped as proposed changes

- **A rule for needs prompted by outside comments.** Outside comments prompted two commits. The replay did not show that an outsider was necessary.
- **A rule against maximal responses.** One case, scored as a preference.

## The operator's premise

The premise: articles need attention to what human readers require, such as motivation, and notes for agents often have similar needs.

- **Supported:** the operator raised motivation in three sessions. Similar requests recur in six supporting notes ([astra-3](./astra-3.md)).
- **Narrowed:** motivation was the main need in only two commits. In the clear case among the notes, an edit displaced a cue that already existed. The remedy there is to preserve it.
- **No longer supported:** that a working criterion exists. The need is real for this operator, but no detector for it has passed a test.
- **Untested:** whether agents use a note better when the cue is present.

## Next steps that do not need a detector

These need only your word:

1. Add the caveat and flow sentences to `cp-skill-edit` (gap 1).
2. Route `revise-note.md` from `cp-skill-edit`, or retire it (gap 1).
3. Record lasting reader needs in the brief (gap 2), preferably after the constraint-survival experiment below.
4. Update the article's brief, which still says "Agents using fixed models"; the article says "a research system".

## Next experiments

Sizes are rough.

1. **Editor pilot** ([Astra's design](./astra-5.md)). Take 40 live editing sessions over up to six weeks. After the draft is frozen, assign either "Reread your edit before saving" or the one-sentence stopgap. Blind judges look for replies to the conversation. Decides whether the stopgap merits replication.
2. **Constraint survival.** Ask an editor to revise the text before `6a946d65d`, with and without the signpost's purpose in the brief. About ten runs. Decides gap 2.
3. **Repeat the revise trial** on three texts inside their own collections. About $16 and 12 minutes each, if like the first. Decides whether gap 4 recurs.
4. **Fair retest of the motivation question,** as described in gap 5. About 12 texts, two models and three runs each: 72 reviews per wording. Decides whether to reopen gap 5.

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

One article, one operator and two days. The history shows accepted commits, not needs nobody raised. Each result had one scorer.

## Decisions for the operator

1. May the caveat and flow sentences go into `cp-skill-edit` now, untested? (both / one / neither)
2. The article says "an agent made 21 local repairs" and "At that person’s request". Its linked case study says neither: it names no author for the repairs and says "an investigator" ran the later test. Git records suggest both may be true. Which should change? (article / case study / neither)
3. Which of the four next experiments should run? (numbers / none)
4. Should agents ask about amending the brief when you state a lasting reader need? (now / after the constraint-survival experiment / no)
5. Do you accept withdrawing the motivation question unless a fair retest passes? (yes / no)
6. Should `revise-note.md` be routed from `cp-skill-edit`, or retired? (route / retire)
7. Should the article's brief now say "a research system"? (yes / no)
8. Was leaving the article out of the gate sweep deliberate? If not, should agents offer one when its claims settle? (deliberate / offer)
9. Should the article explain "how the two arguments got in each other’s way"? All three models flagged it in experiment 1, and it is still there. (yes / no)

## Inputs

Draft 3; the [evidence files](./evidence/); the results linked above; [astra-3](./astra-3.md), [astra-5](./astra-5.md), [neon-4](./neon-4.md) and [neon-5](./neon-5.md); the five [proposals](./proposals/). For decision 2: the [article](../../articles/research-program.md), its [case study](../../reference/case-studies/who-reconsidered-the-two-concept-formation-notes.md), and commits `8ad70cff8` (agent model trailer) and `d1c425bd3` (protocol says the operator commissioned the test).
