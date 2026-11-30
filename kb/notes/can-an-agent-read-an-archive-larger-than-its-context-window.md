---
type: types/note.md
description: "Use this worked counterexample when deciding what an independent mapper over one part of an archive may discard before a joint question, such as semantic overlap between documents, is answered."
---

# Can an agent read an archive larger than its context window?

It can read every part. Whether it can answer depends on what it keeps between parts. A question that joins parts sets a floor on what each part's handler must pass on, however well that handler understands its part.

## The example

Fix a list of 100 claims, numbered 1 to 100 and agreed in advance. Two documents in different languages each state some subset of them, any subset. The question is: do the documents share a claim? Sharing means stating an equivalent claim, not a common topic or a common substring. These two sentences share a topic but not a claim:

- English: "The operator must approve every deletion."
- Polish: "Operator może zatwierdzić każde usunięcie." ("The operator may approve every deletion.")

With *musi* ("must") in place of *może*, they would state the same claim.

Each document goes to an independent mapper: a call or process that handles that document alone. The mapper may read its document in any order, and either document may be handled first. It then passes on a state of fixed width, `b` bits, and never reopens the document. The `b` bits include every side channel: output text, files written, file names, metadata and anything else a later step can see. A final step answers from the two states alone. It must be right for every possible pair of documents.

## Why 100 bits are needed even with perfect interpretation

Grant each mapper perfect interpretation: it knows exactly which claims its document states. Suppose `b` is less than 100. The first document can state any of 2^100 subsets, but its mapper has only 2^`b` states. So two different subsets, S and T, produce the same state. Some claim `i` is in one and not the other; say it is in S.

Now let the second document state only claim `i`. With S, the answer is yes; with T, it is no. The final step receives the same state from the first mapper in both cases and the same state from the second mapper, so it gives the same answer in both. One answer is wrong.

So each mapper needs at least 100 bits. Once meanings are identified, 100 bits suffice: each mapper emits a bitmap whose bit `k` is set when its document states claim `k`, and the final step checks whether the two bitmaps share a set bit. The mapper may discard wording, language and order. It may not discard whether any single claim is present.

Compare a question known in advance, such as "Do both documents state claim 17?" Each mapper then needs one bit. What a mapper may discard depends on the joint question, not on how well it understands its own part.

## What a designer can do instead

The bound limits the state crossing the cut, not reading in parts. Splitting the archive remains workable when the design does one of these:

- **Carry keys and join.** Widen the interface enough to pass claim IDs or the bitmap, and join them in the final step.
- **Retain and reopen.** Keep the sources addressable so the final step can reopen them once it knows what to compare.
- **Move the cut.** Compare both documents in one call when they fit together.
- **Narrow the question.** Name the particular claim before mapping, or accept a stated error rate.

Each option still pays for semantic comparison at the required accuracy. The bitmap assumed that every sentence had already been matched to a claim ID. If documents arrive with preassigned IDs, the join is cheap. If IDs must be assigned from prose in two languages, the assignment costs something, whether the mapper, a reopening step or a joint call does it. The example does not show that one placement can compute the answer and another cannot, or that an LLM call is the cheapest place for the comparison.

## Scope

- The bound is for exact answers on every input. This argument does not establish how much state is needed when errors are allowed.
- The agreed list of 100 claims is what makes a 100-bit bitmap possible. Without a shared list, the mappers need some other shared key.
- The argument concerns state that crosses a cut between documents. An agent that interleaves fragments of both documents has moved the cut, and this argument does not apply to it.

---

Relevant Notes:

- [Bounded-context orchestration model](../theory/bounded-context-orchestration-model.md) — see-also: the fuller account of how work is divided across bounded calls and retained in external state.
