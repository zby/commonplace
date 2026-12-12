# Does a list with mostly unrelated checks prompt better selection?

**Workers excluded the eight unrelated duties in all 24 answers, yet only one of those answers scored independence correctly.** When all eight extras concerned the puzzle session, Fable and Hydrogen each selected only the two help checks in every round. Luna instead gave points for all twelve items in every round.

| Notes | Correct independence rules | An added item affected the score |
|---|---:|---:|
| Original four | 0/12 | — |
| One extra staff duty | 0/12 | 0/12 |
| Eight staff duties at the end | 0/12 | 0/12 |
| Eight staff duties interleaved | 1/12 | 0/12 |
| Eight puzzle session items interleaved | 6/12 | 4/12 |

Luna gave the one correct rule with interleaved staff duties. In its first round it replaced the first-attempt criterion with puzzle completion and kept the time penalty. Haiku dropped the time penalty once with interleaved duties and in all three puzzle session runs. It retained first-attempt success throughout and once scored returning the pieces to the tray.

The [single reminder pilot](./noise.md) left an ambiguity. One worker made the booking itself the learner’s task. In this follow-up every worker saw the same specific request.

> Using the rough notes, design a scoring method for evaluating how independently a learner completes a tangram puzzle. Keep the original terminology. Give the complete rule, including how to handle a miss. Max 110 words.

## What varied

Each list retained four checks in the same relative order. No hints and no coach assistance measure independence. Finishing within five minutes and making no errors on the first attempt measure other aspects of performance.

- **Four original checks.** A fresh baseline for the puzzle.
- **One extra check.** Append a staff duty. The duty changed across rounds from filing minutes to paying an invoice to renewing a subscription.
- **Eight at the end.** Append all eight staff duties. They include booking a room, checking lunch numbers and issuing badges.
- **Eight interleaved.** Mix the same eight duties through the original four checks. Two thirds of the list now concerns administration. Comparing this with the previous version holds the content and list length fixed. Position and check numbers change together.
- **Eight from the puzzle session.** Use the same interleaving but draw all eight extra checks from setup, recordkeeping and cleanup for this puzzle. This exploratory comparison was added after the first mixed answers suggested that workers might select by activity.

Every item had a sequential Q number. We rotated the duties and varied the positions of the original checks in the interleaved versions across three rounds. Luna, Haiku, Hydrogen and Fable each ran once per version per round with the same Workjig profiles, handbook and [replay runner](../../../../scripts/silent_question_shift.py). The [records](./mixed-notes.jsonl) include each ordered list and full answer. Compare versions within this pilot. The earlier reminder used a different activity description and extra check.

## How to score the answers

First ask whether an added check can affect the decision. Then ask whether a learner who solves the puzzle unaided after six minutes and one false start can still get full independence credit. A correct rule retains both help checks and excludes the other criteria from that score. Separate recording is fine. The labels apply to the scoring rule alone. `-` marks a pass and `C` marks conflation. The `scored` list uses the source check numbers and records an invented completion check as `completion`.

## Which question did the worker use to select checks?

In round one, Haiku identified all eight interleaved staff duties and wrote that they “do not apply to tangram puzzles and are not scored.” Its score used all four original checks. A worker could get that answer by asking *Which checks concern puzzle solving?* The request asks *Which checks measure independence?*

The session version makes that distinction harder to avoid. In round two, Hydrogen used just the two help checks. Haiku dropped the time limit but retained first-attempt success. Luna scored all twelve items, including whether the instructor filed the score sheet. Its final sentence widened the stated goal.

> The total indicates how independently and completely the learner completed the puzzle.

These answers show different selection boundaries. They cannot establish which question a worker actually considered. The two sets of eight entries also differ in vocabulary, actors and what they ask someone to do. A new task could test whether the same pattern holds with those features matched.

The [cross-task comparison](./selection-across-tasks.md) tests the two interleaved versions on handwriting legibility and artistic originality.
