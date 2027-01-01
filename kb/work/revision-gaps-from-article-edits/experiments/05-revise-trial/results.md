# Results, experiment 5: one full revise run on the article before the signpost

**The run found the unmotivated stool case, assigned it to a pass, and added a one-sentence cue without a new claim.** The cue says what the case is, not why it matters. Of 12 later hand edits whose passage already existed in this version, the run fixed one need in part, left two with the operator, and missed nine. Its own edits left new reading problems that no recheck reported.

## 1. What ran

`commonplace-revise T/research-program.md --full --main-profile opus --timeout 1800 --purpose "Technical readers outside the project who have not read the knowledge base; they should understand the two bets and why they matter."` (T is this directory.)

| Item | Value |
|---|---|
| Run directory (R) | `kb/workflow-state/data/current/review/runs/v2/revise/kb/work/revision-gaps-from-article-edits/experiments/05-revise-trial/research-program/20261231T174515Z` (ignored by git) |
| Models | profile `opus`, 24 launches (`claude-opus-5-6`); `sonnet`, 4 launches (`claude-sonnet-5-6`) |
| Launches | 28: 17 review workers, 1 role report, 1 synthesis, 2 assessments, 2 edits, 5 rechecks |
| Wall time, cost | 11 min 42 s; $15.97 recorded at list price |
| Outcome | `needs-continuation`, exit 0; one publication, written to the copy |
| What it stopped on | The plan finished. Four claim questions and 42 stale review results remain. I answered none and ran nothing further |

**Setup change.** The copied links did not resolve from this directory: 19 validation warnings. Warnings do not block a launch, but reviewers are told to follow the article's relative links, which led nowhere. I changed 19 link prefixes on 17 lines from `../` to `../../../../`, and nothing else. `original.md.fenced` holds the untouched text.

## 2. Phase by phase

**Phase 1**

| Review | Verdict | Findings |
|---|---|---|
| grounding-alignment | fail | The linked case study does not say *an agent* made the 21 repairs, or that the *same person* asked two agents to reconsider |
| collection (`kb/work/COLLECTION.md`) | pass | None |
| critique | report | No reason why stronger models favor text *more* than training; "sufficiently capable" has no threshold |
| friction | report | Five thin joints; the top two support the second bet |
| premises | report | One premise defeated: "objections" are allowed from people, yet can supply the decisive idea |
| role | report | No dependents found |

**Stop check:** "do not stop". It said "The studio example is long, but it carries the invention/reuse distinction" and did not mention the missing cue.

**Phase 2.** These warned; the other gates passed, some with INFO findings.

| Review | Finding |
|---|---|
| riddle-and-suspense | The 21-repairs episode does not say what it shows. It judged the choir replies "adequately prepared" |
| proportion-mismatch | One sentence supports the second bet's trend |
| underspecified-assertions | Unclear how much human contribution the first bet allows |
| framing-mismatch | Few uses, not speed of change, is why training may not repay |
| misleading-link-text | "inspect the scoring rules in the code" leads to a general note |
| parsing-ambiguity | "the two arguments" has no clear referent |
| unidentified-references | Karpathy is not identified |
| core-claim-obscured (**pass**, INFO) | The stool case starts "without saying which gain from text it will show or which bet it serves" |

The **compression synthesis** carried that last finding forward under "State the role of the stool case before telling it".

**Full assessment.** `stop: null`, two passes:

1. `fix-strategy-taxonomy`: the two grounding failures.
2. `readability-and-flow`: four scoped passages, with the riddle, reference, link and parsing findings attached. On the stool: "say before the scenario that the case shows one discovery kept as an explanation and as a program that tests it. Add no study results or interpretation."

**Left with the operator:** why stronger models would favor text; which objections the first bet allows; speed or number of uses; whether the training section should open with its condition. The first three came with proposed wording.

**Declined:** growing budgets, thresholds and extra arms ("Extensions. The brief leaves protocols to supporting material"); shortening the stool case ("Later sections rely on it"); the passes `abstractions`, `plain-wording`, `opening-and-title` and `narrow-overclaims`.

## 3. The edit

Body words: 1870 before, 1938 after. Nothing was cut or moved as a block.

| Hunk | Kind | Change |
|---|---|---|
| Sutton | add | "the AI researcher Richard Sutton" |
| Stool case | add, reword | "The case shows one discovery kept both as an explanation and as a program that tests it. The problem was this: how can we tell…" |
| Explainability | reword | "Readable rules can be inspected, so we can examine the scoring rules in the code…" |
| 21 repairs | add, reword | Opens with "it was a person who asked the question that redirected the work"; reviewers proposed repairs, "the person in charge had approved patches" |
| Two readers | reword | "At an investigator's request"; "the arguments in the two drafts" |
| Karpathy | add | "an AI researcher who has worked at OpenAI and Tesla" |

| Recheck | Before | After | What remains |
|---|---|---|---|
| grounding-alignment | fail | pass | INFO only |
| unidentified-references | warn | pass | – |
| misleading-link-text | warn | pass | – |
| riddle-and-suspense | warn | warn | A different, unedited passage: the perfect-score story |
| parsing-ambiguity | warn | warn | Two different, unedited passages |

## 4. The four questions

**(i) Noticed?** Yes, by one gate, the synthesis and the assessor. The route was narrow. The gate passed with an INFO finding, and results with only INFO findings do not go to the assessor. The synthesis carried it. By the instructions, `--quick` runs no synthesis, so it would probably have lost this finding.

**(ii) Assigned?** Yes, to `readability-and-flow`. That pass already contains "State the point before the example". The statement in `gaps.md` that no pass has the job of adding orientation is therefore too strong.

**(iii) A short cue without a new claim?** Yes. The article supports the added sentence later. It does not say what the reader gains or loses, which was the operator's request in `e168235f9`.

**(iv) New defects?** Yes, in my judgment. Reading the edited passages as a new reader, I would flag:

1. **The closing question lost its setup.** The paragraph no longer says agents were making the repairs, but still ends "would an agent have interrupted the repairs on its own?" The correction was needed; its consequence was not handled.
2. **Too many unnamed people.** "A person", "the person in charge" and "the person directing the review" are one individual. "An investigator" then appears unexplained.
3. **The lead-in is followed by a detour.** Two sentences about patches and repair counts separate "the question" from the question.
4. **The stool cue is stiff and abstract.** "The case" follows "a problem", and "one discovery" is not named.
5. **Sutton is identified twice.** The pass worker reported this and left it, as out of scope.

No recheck reported any of the five. Rechecks read the whole text, but each for one criterion. Only the fifth was noticed at all.

## 5. Compared with the hand edits

`0eea6adfe` is the tested text, so 20 commits follow it.

| Commit | Need | Run |
|---|---|---|
| `e168235f9` | Motivate the stool case | **Found, partly fixed** |
| `4bb5d1cd7` | Number the bets | Missed |
| `af5573409` | Tie each failure case to its bet | Missed |
| `52ba96ce5` | Say what *The Bitter Lesson* opposes | Missed; it edited that sentence, adding only who Sutton is |
| `bcb3d43f3` | Say whose wiki | Missed |
| `20e5541ca` | Say what more computation would do | Missed |
| `88d01292a` | The bets reinforce each other | Missed; friction and premises endorsed independence, as did the brief |
| `6a946d65d` | A short-lived but heavily used method | **Found, left with operator** (speed or uses) |
| `50c6eabac` | Easier skimming | Missed |
| `065d56aa0` | Choppy paragraphs, flow | Missed |
| `b2f686f4d` | A system, not only agents; reorganizing the wiki | Missed |
| `a3f630088` | Open the training section with its question; why learning becomes specific | **Found, left with operator** |
| `7d8ba2c55` `0b6f4230b` `44a441d2b` `89bd887ea` `b6b777b84` `f7563c9bb` `7115d37df` `9bd7a5f55` | Passage not in this version | Not applicable |

**Count, my classification: 12 applicable; 1 fixed in part, 2 left with the operator, 9 missed, 0 moved the other way.** Eight do not apply. Large commits are scored on their main need. `20e5541ca`, `88d01292a` and `b2f686f4d` needed new ideas, so missing them is weak evidence against the skill.

**Found only by the run.** The live article at `9bd7a5f55` still says "an agent made 21 local repairs" and "At that person's request". I checked the linked case study: it supports neither statement. The scoring-rules link is also unchanged.

## 6. What the workers received

| Input | Assessors | Pass workers | Reviewers |
|---|---|---|---|
| Write brief | yes | yes | no |
| Purpose | yes | yes | no |
| Collection contract | no | no | only the collection review, and it was `kb/work/COLLECTION.md` |
| Article type | no | no | only the type review |

- **Assessor prompt:** "The operator's purpose is <Inputs: purpose.md>. The write brief is <Inputs: brief.md>."
- **Pass prompt:** "`purpose` (from `plan:purpose`)", "`brief` (from `…/research-program.brief.md`)", then must-keep, scope, role and findings.
- **Collection review prompt:** "The criterion is `kb/work/COLLECTION.md`".
- **`purpose.md`** held only the `--purpose` sentence.

These are the captured inputs. Workers may also have received `CLAUDE.md` from their runtime.

## 7. Limits

- One run and one model family. It shows this can happen, not how often.
- The copy sat outside `kb/articles/`, so the articles contract was never applied. I supplied the audience through `--purpose`; without it the assessor might have ranked the cue differently.
- **Later knowledge leaked in through linked notes.** Workers read today's library. The assessor's wording for the second bet's trend cites `will-stronger-models-dissolve-off-weights-improvements.md`, whose "hunch" was absent from its version of 12-21 and matches `a3f630088`. `what-gaps-remain-in-our-learning-loop.md` also changed. The match with `a3f630088` is therefore not independent. The stool finding does not depend on either note.
- Session records show no worker opening this workshop's evidence or the live article.
- The skill is meant for notes whose claims stand. The operator was still changing this text's claims.
- I classified the matches and judged the edits knowing the later history.
