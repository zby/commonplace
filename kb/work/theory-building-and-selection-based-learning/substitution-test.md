# Substitution test of "theory builder" in the theory notes

Run 2026-12-15 by an agent (Claude Fable 5.2) at the operator's request, as a first test of fruitfulness. One rater, no second check. Revised 2026-12-16: the test substituted "selection-based learner", a term that no longer names anything, since [selection-based learning](../../theory/definitions/generate-and-test-learning.md) is now a view. What was substituted in effect was the property that term carried: a system whose proposed changes can be rejected and whose accepted changes later work uses, which is a [proposal-selection loop](../../theory/generate-and-test-learning-requires-search-evaluation-and-retention.md). The judgments were made on that property, so the counts stand. The sentences were not re-read against the notes as reworded in `5e32186b9`.

## The test

A narrower term is fruitful when it lets the KB state claims that the broader term cannot. So take each use of "theory builder", read it as asserting only that the system runs a proposal-selection loop (in the test's original wording, "selection-based learner"), and sort it:

- **Breaks.** The sentence becomes false, becomes undecided, or stops doing its job in the argument, for example because it refers to a condition a proposal-selection loop does not have.
- **Survives.** The sentence stays true and does the same job.
- **Mention.** The term appears in a footer link, a title of another note, or a link path, and no claim is made with it.

The test reads the term against the definitions as they stand. It was run before any revision of either definition.

## Sample

`kb/theory/` has 46 files containing the term. Five were set aside because they define or directly elaborate it: the definition, its checks, the selection-based-learning checks, the program note, and the precedents note. That leaves 41 notes.

| Kind of occurrence | Count |
|---|---|
| Notes with the term only in the `tags:` line | 21 of 41 |
| Notes with the term in the body | 20 of 41 |
| Occurrences only inside a link path | 11 |
| Footer links and titles of other notes (mentions) | 13 |
| Sentences that use the term in a claim | 26 |

## Result

| Outcome | Sentences |
|---|---|
| Breaks | 20 |
| Survives | 6 |

**The six survivors say one thing.** Each states that being a theory builder does not establish learning. The definition of learning says the same: it names a process, not a successful outcome. The narrower term adds nothing to that claim.

**The twenty breaks rest on different conditions.**

| What the sentence relies on | Sentences | Could another existing term carry it? |
|---|---|---|
| Stated, localized content (condition 1) alone | 6 | Yes: localized content, the minimum grade of addressable theory |
| Criticism of what a theory says (condition 3), alone or with others | 6 | No existing term names this alone |
| Iteration and the persistence grades (condition 4) | 5 | No. These lean on builders at the grade of one run, where it is open whether a proposal-selection loop runs |
| The reflective qualifier | 1 | Partly: reflective system, without the placement in criticism |
| The four conditions as a set | 1 | No |
| The product: a system that builds theories for external users | 1 | No. This is a different sense from the definition's |

## What it suggests

1. **The term carries claims.** Twenty of twenty-six claim-bearing sentences cannot be restated with the broader term. On this test the theory builder is fruitful in the library, not decorative.
2. **It is used as a bundle.** Only six of the twenty breaks need criticism of content, the condition [reading.md](./reading.md) identified as the differentia. Six need only stated content, which another term already names. Five need the persistence grades.
3. **Criticism of content is the unnamed commitment.** It is the one condition that carries claims and has no name except "theory-builder condition 3". This agrees with the operator's remark that selection-based learning leaves part of Commonplace's commitments unnamed, and the remark holds for the view and the loop as much as for the earlier definition.
4. **The persistence uses are where the open question bites.** The five condition-4 sentences treat a reconstructor that works within one run as "still a builder at that run's grade". Whether such a builder runs a proposal-selection loop at that horizon is the question [reading.md](./reading.md#do-theory-builders-use-a-proposal-selection-loop) leaves open.
5. **The tag is not a use of the definition.** Twenty-one notes carry the tag and never use the term. The tag marks a topic area.
6. **One note uses a second sense.** [A theory builder becomes a software house](../../theory/new-domains-can-turn-theory-builders-into-software-houses.md) argues from a system that "builds, tests, and revises natural-language theories for external users". Its argument turns on the product and the user, not on the four conditions. That is closer to the ordinary and mathematical sense recorded in [orientation.md](./orientation.md).

## Limits

- One rater judged each sentence from a paragraph extract of up to 900 characters, and re-read two notes in full where the extract was not enough. A second rater may sort borderline cases differently. The table below is kept so the judgments can be checked.
- "Stops doing its job" is a judgment. Sentence 31 is the clearest example: "both arms are theory builders" stays true with the broader term but no longer says that neither arm is the trial-and-error baseline.
- Only `kb/theory/` was sampled. The articles, the tag heads and the 803 analysis records were not.
- The test measures whether the term carries claims the library makes. It does not measure whether those claims are true or worth making.
- A sharper version would substitute each condition's own name for the term, not the broader term. That would show directly which uses need the bundle.

## Sentence judgments

Numbers follow the order of extraction. Footer and title mentions (13 items) are omitted.

| # | Note | Use of the term | Outcome | Relies on |
|---|---|---|---|---|
| 1 | a-claim-without-external-assessment-carries-three-obligations | A theory builder can have some of its claims assessed from outside its boundary | Breaks (weakly) | Stated content |
| 3 | a-complete-theory-path-does-not-establish-improved-capacity | The definition does not require that this improves anything | Survives | — |
| 4 | same | The reflective qualifier places the connection in consumption and criticism | Breaks | Reflective qualifier |
| 5 | same | Iteration is a theory-builder condition, and reconstruction from retained criticism meets it | Breaks | Condition 4 |
| 9 | bitter-lesson-selects-against-unearned-reach-not-against-structure | A system that tests theories and lets criticism shape the next round is a theory builder; whether it learns is separate | Survives | — |
| 10 | competing-causal-theories-can-guide-distinguishing-experiments | For Commonplace's theory builder, retained theories should help determine what evidence to seek | Breaks | Condition 3 |
| 11 | definitions/addressable-theory | A theory builder requires only the minimum grade | Breaks | Condition 1 |
| 13 | definitions/tentative-theory | A theory builder works only with the stated ones | Breaks | Condition 1 |
| 15 | disconnected-witnesses-do-not-establish-a-causal-path-through-theory | A connected path through a theory builder establishes learning only when capacity improves | Survives | — |
| 17 | evidence/missing-rationale-does-not-exclude-a-builder-weights-do-across-runs | Title: weight-only retention excludes a theory builder across runs | Breaks | Condition 1 |
| 18 | same | The two retention patterns bear on condition 1 differently | Breaks | Condition 1 |
| 19 | same | No builder spans the Apodex runs | Breaks | Condition 1 |
| 20 | same | Classifying a theory builder requires evidence that stated theories guide decisions and are criticized | Breaks | Condition 3 with 1, 2, 4 |
| 22 | factory-construction-does-not-establish-knowledge-acquisition | A theory builder's conjecture and criticism listed beside program search and trial and error | Breaks | Condition 3 |
| 23 | new-domains-can-turn-theory-builders-into-software-houses | A theory builder becomes a software house | Breaks | Product sense |
| 25 | open-ended-knowledge-work-shares-one-epistemic-layer-across-roles | Theory building is a kind of knowledge work the layer supports | Breaks | Condition 3 with 1 |
| 28 | open-ended-theory-learning-and-factory-learning-close-the-same | Iteration is a condition of being a theory builder | Breaks | Condition 4 |
| 29 | proposals/retained-theories-compared-with-retained-traces-under-resource-limits | The theory-builder research program treats sample efficiency as a conjecture | Survives | — |
| 30 | same | The storage container does not decide membership; both arrangements meet the iteration condition | Breaks | Condition 4 |
| 31 | same | Both arms are theory builders | Breaks | Condition 3 |
| 33 | revising-retained-theory-should-take-fewer-samples-than-reconstruction | The arrangement is a theory builder with two design choices above the definition's minimums | Breaks | Condition 4 and grades |
| 34 | same | Weights or missing rationale do not settle whether a system meets the theory-builder conditions | Breaks | The four conditions |
| 35 | same | A reconstructor that criticizes within a run is still a builder at that run's grade | Breaks | Condition 4 |
| 37 | selecting-theories-by-explanatory-reach-should-beat-source-fit | Isolates the evaluation step of selection-based learning (and of a theory builder) | Survives | — |
| 38 | theory-and-capacity-building-make-the-same-kind-of-commitment | A theory builder works one path, beside search and optimization | Breaks | Condition 3 |
| 39 | same | Being a theory builder does not settle whether it learns | Survives | — |
