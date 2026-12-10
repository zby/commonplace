---
gate_id: sentence/local-redundancy
name: Local redundancy and filler
description: 'A sentence, clause, or parenthetical adds no new information: throat-clearing truisms, defensive parentheticals, intra-paragraph restatements, duplicated caveats, or vague trailing filler.'
type: types/review-gate.md
lens: sentence
watches: [body]
staleness: changed
depth: 5
reading-scope: linked-files
---

## Failure mode

A sentence, clause or parenthetical can be deleted without losing any claim, condition or distinction. Either the note already says it elsewhere, or it says nothing specific to the note. These units are short and locally true, so gates that judge whole sections or paragraphs pass them.

## Test

Read the note sentence by sentence. Within each sentence, check every parenthetical and every aside set off by a semicolon, dash or trailing comma. For each unit, ask what the reader would no longer know if it were deleted. If the answer is nothing, the unit is an instance.

A unit is an instance when it does one of these:

1. **States a general truth the note does not use.** The sentence would be equally true in a note on another subject, and no later sentence depends on it. This includes a lead-in that only announces that something matters before the sentence that makes the point.
2. **Denies what is already excluded.** A contrast, exclusion or negative aside rules out a reading that the positive wording beside it, or another passage of the note, already rules out.
3. **Restates its own paragraph.** A sentence, usually the last, repeats a claim the same paragraph already made and adds no consequence, condition or decision rule.
4. **Repeats a caveat that has its own place.** An inline qualifier or disclaimer repeats a limitation that the note states in its own bullet, paragraph or section. The instance is the inline repetition, not the place that owns the caveat.
5. **Adds a qualifier that constrains nothing.** A trailing phrase gestures at frequency, experience, practice or background knowledge, and names no condition that a reader could check or act on.

Find the passage that makes a unit redundant before reporting patterns 2 to 4. If you cannot point to it, the unit is not an instance.

Not an instance:

- Text inside a verbatim quotation from a source.
- A qualifier that narrows the claim it is attached to, so that the claim would be false or broader without it.
- A contrast or negative clause that blocks a misreading which no other passage blocks.
- A sentence that introduces a list or table.
- A whole paragraph that opens or closes a section by repeating the neighbouring section. `prose/redundant-restatement` owns those.

WARN when the note has at least one instance. Report every instance, each with its exact quote, the pattern, the passage that makes it redundant where there is one, and whether to delete it or fold it into a named sentence. PASS when the note has none.
