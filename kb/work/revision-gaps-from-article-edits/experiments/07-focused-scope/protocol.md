# Experiment 7: does a narrower scope help a reviewer find the defect?

Written on 2027-01-02, before any launch.

## Question

Earlier fresh readers found few of the defects that the operator later corrected. The operator proposed to tell the reviewer to work on one section or one paragraph. The hypothesis: the defects are visible but lose out to other findings when attention is spread over the whole article, so narrowing the scope raises detection.

**A correction to the background.** In experiments 2 and 4 the reader received the whole article before and after an edit, and was told to assess the changed passages in context. That was already a partial focus. No earlier experiment asked for a plain review of the whole article. Arm W is therefore a new baseline, and the earlier results are only an indirect comparison.

## Cases

"Before-version" means the article just before the operator's later correction was first due: the `after` text of the experiment 2 case, in which the defect is present.

| Group | Cases | Role in the decision |
|---|---|---|
| Core | 03, 04, 08, 10, 12 | Decide |
| Context | 01, 07, 14 | Reported only. 07 is a fault of order across paragraphs. 14 repeats the sentence of 03 |
| Earlier | E4 (before `d02d4e636`), E5 (before `9790f5b08`) | Reported only. The operator quoted the E4 sentence. An agent found E5 after that example, so E5 shows whether the method can find a defect an agent is known to find |

The five core cases are not independent. 04, 08 and 12 concern successive wordings of one paragraph.

Left out: the two preference cases, which concern a link and the amount of formatting; the experiment 2 controls, which have no target; `90c122c24`, whose duplication was made by the previous agent edit; and `1f98cd7d4`, which has no trace and mixes several changes.

## Arms

All arms use one prompt, one cap ("at most three distinct findings, most important first") and one output format. They follow experiment 4's page arm, with the edit framing and check A removed, because check A names kinds of defect. Only the scope sentence and the supplied text differ.

| Arm | Scope sentence | Text supplied |
|---|---|---|
| W | Review the whole article | Article |
| S | Review only the named section, repeated after the article. The rest is context; report only problems in the section | Article, then section |
| P | The same, for one paragraph | Article, then paragraph |
| P0 | Review only this paragraph, taken from a longer article that is not supplied | Paragraph |

The opening has no heading. It is treated as a section and named "the opening, from the title to the first section heading". S and P differ from W in two ways: the instruction and the repetition of the passage at the end of the brief. The design cannot separate them.

## Controls

- **CP, a control paragraph with arm P.** One per core and context case. It is drawn at random from the paragraphs of at least 40 words that stand verbatim in every later version up to the live article (`b4caf5133`, 2027-01-02), leaving out the target.
- **CS, a control section with arm S.** "Who directs the next investigation?" is the only section that stays entirely unchanged, and only in the versions of 03 and 14. Those two cells run twice and are the strict section controls. In the other six versions no section qualifies: that section has 2 of 5, 2 of 6 or 3 of 5 unchanged paragraphs. It runs once there, only to count findings per section. This falls short of the intended control for every case.
- The earlier cases have no controls, because later rewrites replaced almost all of their text.

An unchanged passage is not proven good. For 03 and 14 it survived only six and five later commits.

## Runs

| Group | Cells | Launches |
|---|---|---:|
| Core, W, S and P, Opus, three runs each | 5 × 3 × 3 | 45 |
| Core, P0, Opus, one run | 5 | 5 |
| Context, W, S and P, Opus | 3 × 3 | 9 |
| Earlier, W, S and P, Opus | 2 × 3 | 6 |
| Controls, CP 8 and CS 10, Opus | | 18 |
| Core, W and P, Sol | 5 × 2 | 10 |
| Scoring | 10 by Opus, 5 second scores by Sol | 15 |
| **Total** | | **108** |

- Every core arm gets three runs, not only the best, so no arm is favoured after seeing results.
- The replication uses profile `codex-sol` and not `codex-astra-6-3`. The operator asked for this before this protocol was written, because Astra is near its usage limit. No Astra worker is launched.
- The replication arm is fixed now as P, the narrowest focus with context. W is replicated too, because P alone would have no baseline in that model.
- Launcher: `commonplace-sub-worker run --profile PROFILE --brief PATH --timeout 900`, six at a time, in an order shuffled with seed 20270103. Technical failures are retried unchanged, up to the ceiling of 120 launches.
- Any worker that read repository files or used search is discarded and rerun. Claude transcripts are checked call by call. For Sol I check whatever log the launcher keeps.

**Held out.** The key, the passages and the control list stay outside the repository until scoring ends. Their SHA-256 values now:

| File | SHA-256 |
|---|---|
| key | `16925e0f0b150a68360a98d1dd954cfdfdd2ffb91f2f895d3899753f3f4c9a50` |
| scoring instruction | `968a9c692b034f2da4aaad1a593668657cbdda1801a585082e563a61e2af0274` |
| cases and controls | `e0e084e8f286e0dd9b724a259372aa456cb16b0b217a518b256f380c3965347e` |
| brief builder | `73edc942bb5825fcdf1d79b4a989b860db4f37c8a6c2dbf691d85bc76ec41698` |

The experiment 2 key and the corrected live article remain readable in the repository, because I may not move them. The audit is the only guard.

**Known leak.** Workers see `AGENTS.md`, the Git status and the latest five commit subjects. The exposure is the same for every arm. At the time of writing none of those subjects concerns the article. The status names this directory, whose name hints at a test of scope. I compare the subjects again after the last run.

## Scoring

All replies for a case, including controls and Sol replies, are shuffled together under opaque names (seed 20270104). A fresh Opus worker per case receives the article, the key row and the replies. It does not receive arms, models, controls or this protocol. Scope may still show through the passages quoted.

The rules follow experiment 2: a hit needs the right passage and the specific reader consequence. **Partial** means the right words with another or an incomplete consequence; earlier reports called this a near-miss. Other findings are valid or spurious. Opus scores decide. Sol scores the five core cases again, and I report agreement. I do not change scores after unmasking.

## Decision rule

A core case counts as found by an arm when at least two of its three Opus runs are strict hits.

**Detection.** For each of S and P:

- supported if the arm finds at least two more core cases than W;
- rejected if it finds no more than W;
- inconclusive at one more.

**Cost.** The sweep is affordable if the strict control passages average:

- at most 1.0 finding per paragraph for P, or 2.0 per section for S; and
- at most 0.25 spurious findings per passage.

**Focus helps** only if the same arm passes both. Detection without an affordable cost means the focus works only when someone already knows where to look.

Also reported, without changing the verdict: run hits out of 15, hits with partials credited, hits per case across runs, the rank of the key finding, P0, context and earlier cases, and Sol.

## Expectations, controls first

1. Control paragraphs: about 1.5 findings each, mostly valid but minor. I expect P to fail the cost limit.
2. Control sections: about 2.5 findings each. I expect S to fail too.
3. Spurious findings: under 0.25 per passage.
4. W: no core case found.
5. S: no or one core case. P: one or two, most likely 04 and 10.
6. 12: partial in most P runs, because earlier readers found the sentence and named another harm.
7. 08: missed everywhere.

## The asymmetry that remains

In the target runs I chose the passage knowing that it holds the defect. A real reviewer would not know. So the results give two separate numbers:

- detection given the right passage;
- the projected cost of a sweep: paragraphs of at least 15 words, or sections, multiplied by the findings per control passage.

A hit in P is not a prediction that an undirected review would find the defect. It bounds what a full sweep could find.
