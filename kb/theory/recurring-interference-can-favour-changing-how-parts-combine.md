---
description: "Two repairs draw the same series of growing ferns. A new detail spoils one rosette and reveals why a learner might drop a requirement an inspector would otherwise have to check."
type: types/note.md
traits: [title-as-claim, has-comparison]
tags: [learning-theory, continual-learning, self-improving-systems, improvement-loop]
---

# Recurring interference can favour changing how parts combine

Two repairs can restore an old skill equally well. One adapts a new skill to meet a requirement of the old one. The other changes how the skills work together so that the requirement disappears. The difference shows up when the next addition breaks the same requirement. The conjecture is that a learner can choose the second repair for the failures it prevents and thereby spare an inspector a repeated check.

## Growth between prints, not within a print

Imagine a drawing program that learns routines from pictures. It can turn a petal into a rosette by drawing it six times. Each petal gets its own 60-degree wedge. The pen starts at the centre and points along the middle of the wedge.

The program learns to draw a series of prints showing a fern growing. Each time the new routine runs, it draws a frond with one more pair of leaflets. Run once per print, it produces the requested series of single fronds. Each frond fits entirely inside one wedge.

Now the artist wants the same series in rosettes. Each frond starts in the right place, but the sixth has five more pairs of leaflets than the first. **The very variation that makes the series work spoils the rosette.**

The program can already copy drawings to make borders. It tries two repairs, starting the series afresh each time:

- **Change the frond routine.** Take the number of leaflet pairs from the print number instead of counting calls. All six calls on a print now draw the same frond.
- **Change the rosette routine.** Make a fresh stamp for each print. Run the original frond routine once and place six rotated copies of the finished drawing around the centre.

Both reproduce the old rosettes and the whole growth series. The pictures give the program no reason to prefer either repair.

## When the trouble recurs

The artist adds a detail: each print should show a different pattern of insect damage, identical on all six fronds. From pictures of single fronds, the program learns a second version of the motif. It cuts a notch in a fresh spot on a visible leaflet each time it draws a frond. With one call per print, that looks just like choosing a fresh spot per print.

The artist wants a rosette preview as soon as each new motif works on its own. The program tries both methods, starting each preview series afresh at the first growth stage. With six calls, the print number still fixes the number of leaflets. It does nothing to keep the notch from moving. With the stamp, the program copies the notch along with the rest of the frond.

Suppose the program compares the previews before making any more edits. It [keeps the method that gets the preview right](./generate-and-test-learning-requires-search-evaluation-and-retention.md), provided the same method still reproduces the earlier pictures. It now uses stamps for future previews. **Among methods that get the pictures right, the pictures alone cannot favour the one that is easiest to inspect.**

## What the next routine need not do

Will opposite fronds still match down to the last detail if the artist turns one through half a turn? In the six-call version, each new routine is free to count calls. Fixing the number of leaflets gives an inspector no assurance that calls three places apart will agree on any new detail. With the stamp, **the routine need never draw the same thing twice.**

Suppose the inspector can check the copier and [how the two routines interact](./definitions/system-decomposition.md), but cannot trace the new frond routine. The frond routine’s only influence on the preview is the finished drawing it supplies. The copier clips that drawing to the inside of one wedge and places six copies by rotating it about the centre in 60-degree steps. No copy can obscure another. Three steps give a half turn, so opposite fronds match for [every drawing the routine could supply](./rules-can-support-questions-we-have-not-yet-thought-to-ask.md).

Using the same fixed drawing for all six copies stopped the notch from moving. That is also why the inspector can ignore what further calls would have drawn. The [argument available within the inspector’s budget](./definitions/decomposition-based-answerability.md) establishes that the fronds match. It cannot tell us whether any of them shows the right stage of growth.

## Scope

If only finished pictures count, the program can patch the notch position too and the two methods can stay tied. A learner that [can change only the motif](./learning-inside-a-fixed-decomposition-inherits-its-mistakes.md) cannot try the stamping repair at all.

Even the first previews could tie. Suppose the program generalizes its first repair: every new routine takes **all** its variation from the print number. Six calls now work as well as a stamp. An inspector who can verify that the program enforces this rule for every new routine can also establish repeatability once for all of them.

A single stamp gives up the freedom to show six successive stages of growth around one centre. If the program brings back six calls for that job, the inspector must check which previews still use the copier. The matching argument depends on the program actually copying a fixed drawing, not on its past success with previews.
