---
description: "Use when an artifact uses a coined or registered abstraction (retained adaptation) where the ordinary word (learning) would carry the sentence, or mixes the abstraction and the ordinary word for one thing"
type: types/edit-operation.md
effort: judgment
decision: per-item
depth: 3
---

# Abstractions

Make each abstraction in the artifact either earn its place everywhere or give
way to the ordinary word everywhere, so that one thing has one name.

Effort: judgment. Whether any sentence needs the distinction the abstraction
draws is a claim question, and the decision is per term, not per occurrence.

## Steps

1. List each abstraction the artifact uses with the ordinary word it stands in
   for: retained adaptation → learning, system-definition artifact →
   instruction file. An abstraction is a term the artifact coins, the KB
   vocabulary registers, or a linked note defines. Do not apply anything yet.
2. For each term, read every occurrence and ask whether the ordinary word
   would change what that sentence claims: by also covering what the
   abstraction excludes (learning that is not retained), or by losing what it
   includes (retention no one would call learning). Note each occurrence where
   it would.
3. Propose one decision per term:
   - **No occurrence needs the distinction.** Replace with the ordinary word
     throughout. A definition the body then no longer uses is reported as a
     candidate cut, not removed; search inbound uses first, since a term
     other artifacts cite this one for stays.
   - **At least one occurrence needs it.** Keep the term throughout, including
     the sentences where the ordinary word would have done. Name the
     occurrence that decided it. If the term is not defined or linked at its
     first use, report that for the opening-and-title pass.
   - **The artifact names two things.** The abstraction is needed for one
     thing and the ordinary word names a different one (learning in the
     training sense next to retained adaptation of a process). Both stay;
     each occurrence gets the word for the thing it names. Report the pair
     and the sentence that separates them.
4. Return one proposal per term whose decision changes the text: the term's
   first occurrence, with enough of its sentence to occur once in the text,
   as its `quote`; the decision as its `change`; and the reason, naming the
   deciding occurrence. Report a term you keep unchanged. The operator
   decides each proposal; a rejection carries a reason.
5. Run again with the operator's `answers` input, apply only the items
   whose `state` is `approved`, each throughout the text.

## Automatic run

When the caller asks for an automatic run (`--apply-proposals`, or an instruction that applies this pass without a stop), apply every change you would have proposed, by the same rules, each throughout the text. Then list each applied change with its passage, replacement and reason. Nobody has decided these changes: do not write an answers file or call them approved.

## Report

Per term, the decision, the deciding occurrence when the term is kept, and
the count of replacements.

## Preserve

Quoted text; a term inside a link title, a filename, or a
frontmatter field; the claim of every sentence. A replacement that would
widen or narrow a claim is a sign the term is needed, not a reason to
reword the claim.

---

Relevant Notes:

- [Minimum viable vocabulary is the naming set that most reduces extraction cost for a bounded observer](../../theory/minimum-viable-vocabulary-is-the-naming-set-that-most-reduces.md) — rests-on: an abstraction earns its place only where it reduces what the reader must extract; otherwise the ordinary word costs less
- [Load-bearing vocabulary collisions should be prevented or visibly scoped at write time](../../theory/vocabulary-collisions-prevented-at-write-time-not-read-time.md) — rests-on: mixing an abstraction and the ordinary word for one thing reads as two referents
