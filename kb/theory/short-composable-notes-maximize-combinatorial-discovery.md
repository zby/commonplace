---
description: "Why independently usable notes allow more combinations even when the same number of observations fit in context, and when to keep an argument together."
type: types/note.md
traits: [title-as-claim]
tags: [learning-theory, discovery, context-engineering, document-system]
---

# Short, self-contained notes let readers choose what to compare

Suppose you find two entries in your gardening notebook:

- *In July, the patch of ground behind the shed gets morning sun and shade from noon onwards.*
- *Last summer the lettuce did best where it got morning sun and afternoon shade.*

Where would you try planting lettuce this July?

You might have recorded the shed’s shadow while looking for a sunny spot for tomatoes. If you’d filed it under *Why my tomatoes did poorly*, would you have thought to look there when planting lettuce?

## Which combinations fit?

Suppose an agent is helping you plan the garden. The layout, planting calendar and list of crops already take up most of [the context it can use at once](./context-efficiency-is-the-central-design-concern-in-agent-systems.md). There’s room left for last year’s tomato diary or the lettuce diary, but not both.

If the agent can only load whole diaries, it can see how the tomatoes fared in the shed’s shadow. But it can’t keep the plan, the shade observation and the lettuce results in view together.

Now let the agent [scan the entries and load them separately](./a-knowledge-base-should-support-fluid-resolution-switching.md). It can put the shade observation beside the lettuce results without bringing along a season’s worth of pruning and pest control.

That’s the **combinatorial advantage**. Even if the same number of observations fit at once, the reader can try more combinations. Each observation from the tomato diary can now be paired with any observation from the lettuce diary that fits beside it. The reader still has to [recognize which pairing matters](./recognition-not-linking-is-the-hard-problem-in-knowledge-systems.md).

If the whole notebook fits alongside the plan, splitting it adds no possible pairs. You might still want just those two entries in front of you to focus on where to plant the lettuce.

## Where to split

Start with **one claim, one note**. The test is whether a reader can take the claim elsewhere and still use it correctly. “It’s shady behind the shed” is shorter, but a gardener planning for spring needs to know that you checked in July.

You could leave the diaries intact and pull out the two entries as needed. A section of a longer document already functions as a note if readers can find it, load it separately and understand it on its own. Separate files won’t help much if the entry about shade is still indexed only under tomatoes.

Keeping ideas together has a benefit too. It shows readers a connection you’ve already made. If splitting an argument would leave readers unable to reconstruct it, keep [the reasoning together](./evolving-understanding-needs-holistic-rewrite-not-composition.md).

This year’s planting plan can show why you chose the spot behind the shed. The two observations can outlast [the plan they helped you make](./a-functioning-kb-needs-a-workshop-layer-not-just-a-library.md). Next year you might want to know where to put a garden bench.

---

Relevant Notes:

- [Agent memory needs discoverable, loadable, composable, trusted knowledge under bounded context](./agent-memory-needs-discoverable-composable-trusted-knowledge-under.md) — extends: distinguishes combining claims from finding them, fitting them into context and judging whether to trust them.
- [A note is an atomic step relative to the check that reads it](./a-note-is-an-atomic-step-relative-to-the-check-that-reads-it.md) — contrasts: a claim short enough to read alongside others may still require more evidence than a reviewer can check in one pass.
