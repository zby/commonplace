# Running the tests on new cases

Use this to test new commits to the research program article, or edits to another article. Commands run from the repository root. `W` is this directory and `RUN` is a new directory outside the repository:

```sh
W=kb/work/revision-gaps-from-article-edits
RUN=/path/outside/the/repository/run-name
```

Launching costs money. Every launcher has `--dry-run`, which prints the cells and stops.

**Order of work:** build cases, write the protocol, launch, audit, mask, score, record.

## 1. Build a case

A **case** is one article version that contains one known defect, or none for a control. Work from a commit that corrected something.

1. Read the commit's diff and the operator's request. Decide what the defect was and quote the words that carried it.
2. Find the version to test. For the text just before correction `X`, use `X^`. To test a check on an edit, use the commit whose edit introduced the defect.
3. List that version's paragraphs, then create the case:

   ```sh
   python3 $W/tools/make_case.py --article kb/articles/research-program.md --commit X^
   python3 $W/tools/make_case.py --article kb/articles/research-program.md --commit X^ \
     --out $W/experiments/08-short-name/cases/20 --passage "First words of the paragraph"
   ```

4. Write `request.md` by hand if an after-edit test will use the case. Paraphrase the request that led to the tested edit, not the later correction.
5. Write the key row, outside the repository.

### Case layout

Use this layout for every new experiment. A case ID has letters and digits only.

| File in `cases/ID/` | Content | Needed by |
|---|---|---|
| `after.md` | The version under test, with the defect | Every test |
| `before.md` | The version before the tested edit | After-edit tests |
| `request.md` | The request for the tested edit, paraphrased | After-edit tests |
| `intent.md`, `conversation.md` | One kind of earlier author context each, text only, no source line | The matching arm |
| `passage.md` | The paragraph with the defect, exact | Arms S, P, P0 |
| `control-passage.md` | A control paragraph, exact | Arm CP |
| `control-section.txt` | The heading of a control section, without `## ` | Arm CS |
| `source.md` | Article path, commit and seed | The record |

Article text sits inside a four-backtick fence, so that validation does not read it as a live article. The scripts add and remove the fence.

### Key

The key is a Markdown table with two columns. Start each row with its group: `Core`, `Context`, `Preference`, `Earlier` or `Control`.

```markdown
| ID | Expected finding and correction |
|---|---|
| 20 | Core: “someone” does not say whether a person or an agent takes up the work, so the reader cannot tell who acts; corrected in abc123def. |
```

A row must say:

- which words carry the defect and where they are;
- what the reader wrongly concludes or cannot tell;
- which commit corrected it;
- any fair argument that it is not a defect.

Each scorer sees only its own row, so do not write "same as 03". Record beside the key whether the defect is visible in `after.md` alone. If the correction needed a new idea or a later event, no reviewer could have found it. Report such a case, but do not count it as core.

### How the earlier experiments map

| Experiment | Where its cases are | Difference |
|---|---|---|
| 1, 3 | `01-draft-gates/fixtures/`, `03-objection-and-relation/controls.md` | Whole texts, no cases |
| 2 | `cases/01` to `15`, `key.md` | Same layout without passages. The key has an extra commit column; drop it before `score.py` |
| 4 | `cases/ID/` holds only the packets | Uses the article files of experiment 2. Its `intent.md` ends with a source line that was not sent |
| 5 | One article copy and its brief | See "Revise trial" |
| 6 | `controls.md` | Live notes with expected outcomes |
| 7 | `cases/ID.md` | One file holds passage, section and controls. The article versions are in Git |

## 2. Pick controls

- **Control passages.** `make_case.py` draws one at random from the paragraphs of at least 40 words that stay word for word in every later version. It leaves the target out. With fewer than three later commits it draws none, because survival then shows little. Choose by hand in that case, before any run, and say so in the protocol.
- **Control sections.** The script prints the sections in which no paragraph changed. Often there are none.
- **Control cases** for after-edit tests are edits that the operator accepted and that no later commit repaired.
- **Control notes** for criteria are texts from outside the article. Have two people or agents who did not write the criterion agree the expected outcome of each.

An unchanged passage is not proven good. Controls measure the reading cost and the rate of false alarms.

## 3. Choose the test

| Question | Test | Arms | Earlier result |
|---|---|---|---|
| Does a draft criterion find a known defect and stay quiet elsewhere? | Draft criterion | – | Experiments 1, 3, 6 |
| Does a check catch what an edit broke? | After-edit reread | `reread` and your check | Experiment 2 |
| Does earlier author context help? | Intent supplied | `reread`, `intent`, `conversation`, `uncapped` | Experiment 4 |
| Does a narrower scope help? | Focused scope | `W S P P0 CP CS` | Experiment 7 |
| What does the revision skill do with this text? | Revise trial | – | Experiment 5 |

**Profiles.** Use `opus` by default and `codex-sol` for replication. Astra (`codex-astra-6-3`) was near its usage limit on 2027-01-02, so ask first. As a sub-worker, `neon` can read files but can run no shell command except `rg`. Put everything it needs in the brief.

**Cost and time, from the logs:**

| Launch | Opus cost | Time |
|---|---:|---:|
| After-edit or intent reply | $0.25 to $0.26 | about 20 s, at most 42 s |
| Scope reply, whole article | $0.24 | 24 to 33 s |
| Scope reply, section or paragraph | $0.20 | 14 to 24 s |
| Scorer, one case | $0.28 | 17 to 39 s |
| Criterion on one note | $0.30 | about 20 s; Neon 28 to 185 s |
| Full revise run | $15.97 | 11 min 42 s |

Sol took 22 to 36 s per reply and 48 to 64 s per score; its log gives no price. Experiment 7 as a whole took 109 launches and $20.71 of Opus.

### After-edit, intent and scope tests

```sh
# Scope
python3 $W/tools/briefs.py $W/experiments/08-short-name/cases $RUN --arms W P CP
# After an edit: plain reread against your check, here called mine
python3 $W/tools/briefs.py $W/experiments/08-short-name/cases $RUN --arms reread --check mine=$W/experiments/08-short-name/check.md
# Earlier context, on top of the same check as experiment 4
python3 $W/tools/briefs.py $W/experiments/08-short-name/cases $RUN --arms intent conversation uncapped \
  --base-check $W/experiments/02-after-edit-check/check-a.md
```

Use one of these per run directory. The script skips a case that lacks a file the arm needs, and says so. Read one brief of each arm before launching.

```sh
python3 $W/tools/launch.py $RUN --repeat 3 --seed 1 --dry-run
python3 $W/tools/launch.py $RUN --repeat 3 --seed 1
python3 $W/tools/launch.py $RUN --profile codex-sol --only '*-W' '*-P'
python3 $W/tools/audit.py $RUN > $RUN/run-log.md
```

Cells are named `CASE-ARM-PROFILE-N`. Run the same command again to retry only the cells without an answer.

### Scoring

```sh
python3 $W/tools/score.py mask $RUN $W/experiments/08-short-name/cases /path/to/key.md --seed 2
python3 $W/tools/launch.py $RUN/scoring --profile opus
python3 $W/tools/launch.py $RUN/scoring --profile codex-sol      # optional second scorer
python3 $W/tools/audit.py $RUN/scoring > $RUN/scoring-log.md
python3 $W/tools/score.py table $RUN > $RUN/scores.md
```

`tools/templates/scorer.txt` was written for scope tests. For after-edit tests, or for `uncapped` replies with more than three findings, adapt a copy and pass it with `--instruction`.

### Draft criteria and motivation controls

Write the criterion as a gate file in the experiment directory; [`short.md`](./experiments/06-motivation-controls/short.md) is an example. Then run it on the targets and controls:

```sh
python3 $W/tools/criteria.py $RUN --profiles opus codex-sol \
  --criterion-files $W/experiments/08-short-name/my-criterion.md \
  --notes kb/notes/first-control.md kb/notes/second-control.md
```

Each cell runs `commonplace-review NOTE --criterion-file GATE --profile PROFILE --force --timeout 1500`. The reviews are at `RUN_DIRECTORY/artifact/reviews/*/results/*/review.md`. Score them against the expected outcomes by hand or with a separate worker; `score.py` does not read them.

To test an old article version, write it unfenced to a `fixtures/` directory with `git show COMMIT:PATH`. Its relative links will not resolve there. To repeat the motivation test, use the gates of experiment 6 with fresh control notes, because its own labels are disputed.

### Revise trial

`commonplace-revise` writes the file it is given, so give it a copy. Copy the article and its `.brief.md` from the same commit into the experiment directory, and keep an untouched fenced copy. Fix the relative links: from `experiments/NN-name/`, `../` becomes `../../../../`. Then:

```sh
commonplace-revise $W/experiments/08-short-name/research-program.md --full --main-profile opus --timeout 1800 \
  --purpose "Who the reader is and what they should understand."
```

It can end with `needs-continuation` and exit code 0. A copy here is reviewed against `kb/work/COLLECTION.md`, not the articles contract.

## 4. Method rules that mattered

**Before launching**

- Write `protocol.md` first: question, cases, arms, runs per cell, decision rule, and what you expect, controls first. Do not change it after the first launch.
- Keep the key outside the repository until scoring ends. Put its SHA-256 in the protocol.
- Use few arms and at least three runs per cell. One run cannot separate a small effect from variation.
- Whoever writes a criterion should not choose or label its controls.
- Examples in a draft criterion must not mirror the article under test.

**During and after the runs**

- Mask before scoring. The scorer is a separate worker that does not know arms, models or the protocol.
- Read every audit line that is not `clean`. Discard and rerun a cell whose worker opened repository files.
- Record every deviation. Do not change a score after unmasking.
- Treat a verdict that turns on one disputed label as undecided. Case 12 is the example.

**Known limit on isolation.** Workers see `AGENTS.md`, the Git status and the last five commit subjects. They can read the repository, including the corrected article. So give experiment directories neutral names and compare the commit subjects before and after the runs. The audit detects reading; nothing prevents it.

**Pitfalls already hit**

- A draft gate needs `type: types/review-gate.md` and `reading-scope: linked-files`, or the review fails.
- Background one-liners of the form `( ... ) &` failed. Use the scripts here, or a script file with a function and `wait`.
- Run headless-worker commands outside the sandbox. A long batch can exceed a tool call's time limit, so run it in the background.
- `checkout-changed` is acceptable when the changed paths belong to other sessions. `audit.py` lists them.
- The key row of case 14 only pointed to case 03, so its scorer refused. `score.py mask` warns when a row names another case.
- `audit.py` can flag a Codex command that uses a relative path to its own answer file. Check it by hand.
- Old article versions link to today's notes, which may already contain the correction.

## 5. Record the results

1. Copy `replies/`, `masked/`, `mask-map.json`, `run-log.md` and the scores from `RUN` to `experiments/NN-name/runs/`, and the key beside the protocol. Do not copy transcripts.
2. Write `results.md` in the experiment directory: the verdict first, the rule applied literally, expectations against outcomes, deviations and limits.
3. Update `gaps.md`: a row in the experiments table, the affected gaps, next experiments and decisions. Keep the numbers stable. Update "Where things stand" in `README.md` if a conclusion changed.
4. Run `commonplace-validate` on the files you wrote. Commit only when the operator asks.

## What has been checked

On 2027-01-02 no paid worker was launched with these scripts. They are generalized from the ones that ran experiments 2, 4, 6 and 7.

| Script | Check |
|---|---|
| `make_case.py` | Found the same versions, target paragraphs and number of control candidates as experiment 7 |
| `briefs.py` | Rebuilt all 45, 30 and 93 briefs of experiments 2, 4 and 7, byte for byte |
| `audit.py` | Read the real logs of experiment 7: same cost, same single flagged command. It audits Claude and Codex workers only |
| `score.py` | Rebuilt the masking and all ten scorer briefs of experiment 7, and reproduced its score counts. The handling of `Control` rows is new and unused |
| `launch.py`, `criteria.py` | Ran only against a stand-in command, including a failed launch for `launch.py`. Never run with a real worker, so start with one cell |
