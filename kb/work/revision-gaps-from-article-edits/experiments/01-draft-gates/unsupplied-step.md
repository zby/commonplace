---
gate_id: prose/unsupplied-step
name: Unsupplied step
description: "A conclusion follows only if the reader supplies a step, a referent or a contrast that the text leaves unstated."
type: types/review-gate.md
lens: prose
watches: [body]
staleness: changed
reading-scope: linked-files
depth: 3
---

## Failure mode

The text moves from one statement to the next and the second does not
follow from the first as written. The author knows the connecting step, so
the gap is invisible to the author. The reader the artifact addresses must
reconstruct it: an intermediate inference, which of two earlier things a
phrase refers to, what a claim is being contrasted with, or how one claim
bears on another claim made elsewhere in the text.

## Test

Read the body once, in order, as the reader the artifact addresses, using
only what the text has said so far and what that reader can be assumed to
know. At each "so", "therefore", "this means", "that is why", each
conclusion that closes a paragraph, and each place where two of the
artifact's main claims are set side by side, ask:

1. **Does it follow from what is on the page?** State the step a reader must
   add. If you cannot state it in one sentence from the text, report that.
2. **Which one?** When a phrase points back ("the first bet", "this
   failure", "the wiki", "they"), can the reader pick out one referent
   without rereading?
3. **Against what?** When a claim denies or limits something, has the text
   said what position it answers?
4. **How do the claims relate?** When the artifact makes several main
   claims, does it say whether they depend on, support or are independent
   of each other?

Do not report a step that the addressed reader would supply without
noticing. Do not report an ambiguity of wording that one rereading resolves
(`sentence/parsing-ambiguity`), a term that is never defined
(`accessibility/undefined-terms`), or a claim that lacks evidence: this gate
is about steps between statements, not about support for them.

Report **WARN** for each distinct instance. Quote the two statements, state
the missing step in one sentence, and mark whether the step can be written
from the text ("derivable") or needs the author ("author must decide").

Report **PASS** if a reader can follow each inference from the page.

## Example (fail)

"The archive receives more photographs each year than its staff can
caption. So it must publish its cataloguing rules."

WARN: the reader must supply that volunteers could caption the photographs,
and that volunteers can only follow rules they can read. Derivable only in
part; author must decide.

## Example (pass)

"The archive receives more photographs each year than its staff can
caption. Volunteers could caption them, but only by rules they can read.
So the archive must publish its cataloguing rules."
