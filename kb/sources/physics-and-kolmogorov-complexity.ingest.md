---
description: "Elmoznino imagines a universe where a natural process reliably emits one particular million-bit string. What physics supplies changes which reference machine is reasonable."
source: https://ericelmoznino.github.io/blog/2026/11/27/laws-of-physics-and-kolmogorov-complexity/
captured: "2026-12-05"
capture: article-html-extraction
capture_scope: full-source
genre: conceptual-essay
snapshot_sha256: eb6b09604b0053fec06ec70b61d2ecc915bbf3200804928d43ba521706612b90
ingested: "2026-12-05"
type: types/ingest-report.md
domains: [Kolmogorov complexity, reference machines, invariance theorem, physical computation]
---

# Ingest: Why the Laws of Physics Matter to Kolmogorov Complexity

## Classification

Eric Elmoznino presents the [essay](https://ericelmoznino.github.io/blog/2026/11/27/laws-of-physics-and-kolmogorov-complexity/) as a philosophical argument. He draws on David Deutsch’s account of physical computation and distinguishes his proposal from earlier physical measures of complexity. He claims no new theorem.

## Summary

Imagine a universe where a naturally occurring device emits the same million-bit string every time it is triggered. An engineer can wire a one-bit instruction to the trigger without ever specifying those million bits. What matters is not that the process produces a million bits of noise, but that it reliably reproduces this particular sequence. In that universe the sequence is like a physical constant. In the contrasting machine, the designer must supply the entire string to make the same instruction work. The invariance theorem bounds the difference in shortest program lengths between two fixed universal Turing machines by a constant, but that constant can be as large as the string under discussion. Elmoznino proposes keeping program length as the measure and looking to the physical cost of building each machine to judge which is a reasonable yardstick. Deutsch’s hypothetical Infinity Hotel illustrates a separate point: if different physical laws made an ordinary halting test available, they would change not just the cost of an interpreter but what it could compute.

## Quotes

No source quotes have been retained yet.

## Connections Found

The two machines give a worked analogy for [comparing explanation lengths under a fixed vocabulary](../theory/comparing-explanation-lengths-requires-fixing-the-unit-vocabulary.md). A new term can make an explanation one word long because its definition contains the whole account. The note already explains how to compare such accounts: use the same vocabulary, or count the dictionaries under a common code. The essay adds a reason to ask whether a dictionary was independently available or devised for this example. Its construction cost is not a measure of a reader’s inspection effort.

## Extractable Value

1. **Ask who or what supplies the bits.** Both machines print the same string from the same one-bit program. In one, the designer has moved the description into memory. In the other, a physical process supplies the sequence without the designer encoding it anywhere. The first instruction is tailored to the string; the second is a reasonable starting operation given the laws of that world. This is a distinction about the choice of reference machine, not a new way to count program bits. [just-a-reference]
2. **Distinguish a shared primitive from a tailored abbreviation.** Ask what an inspector would have to be given to expand the short explanation. Holding the wording fixed while varying whether the inspector already has the dictionary isolates what the apparent saving depends on. [quick-win]

## Limitations (our opinion)

The essay does not show how to rank machines when supplied bits, construction time and energy favor different designs. Its examples disqualify an apparently cheap shortcut more convincingly than they select a unique reference machine. The hotel argument also needs an explicit subscript: a device that decides whether ordinary programs halt can compute shortest lengths for an ordinary reference machine. That procedure does not compute shortest lengths for programs that can themselves call the device.

## Recommended Next Action

Use the two-machine example in [the fixed-vocabulary note](../theory/comparing-explanation-lengths-requires-fixing-the-unit-vocabulary.md) to ask where the information in a short description comes from. Keep the limit of the analogy explicit: a shared dictionary may have cost someone a million bits to write; in the imagined universe, nobody has to write them.
