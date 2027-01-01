---
description: "How to translate a regression test’s inputs and expected answers across a format change without hiding a migration error."
type: types/note.md
traits: [title-as-claim, has-comparison, has-external-sources]
tags: [evaluation, observability, kb-maintenance]
---

# Keeping the same test can require changing its input

[Keeping the same tests](./verifiability-gradient.md) helps us compare two implementations against one requirement. To keep the same case, preserve **the facts, the question and the required answer**. The test may need a new way to express the facts it supplies, the answer it expects, or both. Use the new format rules to translate each one. Taking either from the revised system alone risks copying its mistakes into the test.

Suppose an agent asks a knowledge base, *Which notes link to Tides?* The test uses two notes. Harbors links to Tides. Tides has no links. The answer must be Harbors alone.

The old index puts the note containing the link first: `(Harbors, Tides)`. The new format puts the destination first. A test that supplies an index entry directly must therefore supply `(Tides, Harbors)`.

**With the old pair, a faulty lookup passes and a correct one fails.** A lookup that still reads the second name as the destination finds Tides there and returns Harbors. A correct lookup reads the old pair as a link *from* Tides *to* Harbors and returns an empty list.

With the new pair, the correct lookup returns Harbors and the faulty one returns an empty list. The test can tell them apart because the link goes only one way. If the notes linked to each other, reading both pairs backwards would leave the answer unchanged.

Now suppose the lookup returns note numbers instead of titles. The catalog lists Harbors as note 17, so the test should expect `17` alone. The catalog justifies changing how the test expresses the answer, just as the destination-first rule justified swapping the names. Accepting the empty list because the revised lookup returned it would change **which answer counts as right**.

## When the writer and reader disagree

A test that starts with the original notes can leave them unchanged and run the index builder and lookup together. If the builder puts the destination first but the lookup still expects it second, Harbors disappears from the answer. If both keep the old order, the test passes. A separate test can catch the outdated lookup by supplying `(Tides, Harbors)` directly, provided the test author reads the format rule correctly.

Two reports about the MeTTa-MOSES evaluation pipeline illustrate how changing expected answers can hide such a disagreement. A loader prepares input tables for a scoring engine. [Change #495](../sources/feat-store-input-tables-in-column-major-forma-495.ingest.md) reported switching from row to column storage, updating unit tests and passing all existing tests. [The follow-up, #498](../sources/fix-complete-the-column-major-itable-migratio-498.ingest.md), reported that the loader wrote columns while the scoring engine still read rows. Its author said that #495 had changed expected scores to match faulty output and that #498 restored earlier expectations.

These are the authors’ reports, not an independent reproduction. The unchanged test input was a risk in the link example, not a reported cause of the scoring error.

## Scope

If the test always called for all incoming links but expected an empty list, the link in Harbors justifies correcting the test. If the requirement changes to *incoming links from active notes only* and Harbors is archived, an empty list is now correct. To catch the reversal under that new rule, the test needs an active note linking to Tides.

---

Relevant Notes:

- [MeTTa-MOSES #495](../sources/feat-store-input-tables-in-column-major-forma-495.ingest.md) — abstracted-from: the reported test updates during the layout change.
- [MeTTa-MOSES #498](../sources/fix-complete-the-column-major-itable-migratio-498.ingest.md) — abstracted-from: the account of why the expected scores needed restoring.
