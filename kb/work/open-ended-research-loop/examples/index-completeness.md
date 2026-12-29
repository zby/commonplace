# The index check that found a missing note

[Examples](./README.md) · [Alternative for outline §2](../outline.md#2-how-can-researchers-build-on-one-anothers-discoveries)

**Role.** Use instead of the studio story to show how a theory led to a program that exposed a fault in an earlier method. The team later retired the guarantee for a different reason. This is a joint human–agent investigation, not a demonstration of autonomous discovery.

## Draft passage

> We built a program to check our indexes. It found a mistake in the instructions for searching our notes.
>
> A human maintainer had noticed that a page introducing a topic was getting unwieldy. It was also supposed to list every note on the topic. An agent found a reason in our earlier work to take that second job seriously: someone who trusts an index to be complete might stop looking. An incomplete list could then be worse than no list at all.
>
> The agent proposed that a page could promise complete coverage if software checked the promise. To check one page, the program read the tags on the notes themselves and found a note missing from the list. How had we missed it? Our search instructions assumed each note listed its tags on one line. This note used several lines.
>
> We corrected the instructions. Later we dropped the promise. In our operator’s experience, agents still looked up the full list themselves. We were doing the work of keeping the index complete without much reason to think we were saving anyone a search.

## What the record supports

- **Motive, not outcome.** [The earlier explanation](../../../theory/indexes-lower-recall-when-they-suppress-retrieval-that-would-find-more.md) requires that the index displace a search that would have found more. No such loss was measured here. In the actual episode the search pattern missed the note and the check found it.
- **Proposal and discovery.** The [commit trace](../../../theory/evidence/tag-readme-trace-observed-causal-connection.md) documents the 55-entry page, agent retrieval and proposal, [the checkable promise](../../../reference/adr/superseded/026-tag-readme-type-with-completeness-and-coverage-marks.md), and the correction. The validator checked completeness; it did not judge which notes were useful introductions.
- **Reversal.** [The later decision](../../../reference/adr/140-tag-heads-are-selective.md) rests on operator experience, not a measured cost saving. Curated pages now recommend reading. A separate program lists every note with the tag.

## Transition

Did the check catch omissions? Did anyone rely on the guarantee it checked? The answers can differ. Return to this case in §5 if the article needs an example of retiring a working method rather than correcting a broken one.
