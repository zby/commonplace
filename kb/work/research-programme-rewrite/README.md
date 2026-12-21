# Research programme rewrite

The [lead article](../../articles/what-should-one-generation-of-ai-agents-leave-for-the-next.md) now replaces both the earlier lead and the separate research-program note. The [plan](./plan.md) tracks remaining work on memory research, companion articles and navigation.

## What this workshop coordinates

The wording decision took one workshop. Applying it affects theory notes, articles, navigation and work already underway elsewhere. This workshop tracks which documents depend on each decision and what remains to be rewritten. Keep the checklist in the plan. Add drafts or comparisons here as individual rewrites need them.

| Related workshop | What the rewrite needs from it |
|---|---|
| Learning in localized forms, closed 18 December 2026 | The agreed scope is in the [declared frame](../../reference/commonplace-declared-frame.md#research-focus). Use that lasting reference when rewriting. [Decisions carried from it](./decisions-carried-from-the-focus-workshop.md) keeps what the library does not hold, including the operator's decision to decline the proposed experiment. |
| [Theory building and selection-based learning](../theory-building-and-selection-based-learning/README.md) | Its draft description was deleted on 18 December 2026; [the sections still needed](./material-from-the-draft-description.md) are here. The lead article now states the research program. |
| [Decomposition and search](../decomposition-and-search/README.md) | Draw on the comparison of costs when explaining how a learner might choose representations. The wider inquiry can continue independently. |

## From the research program to the companion articles

The [article](../../articles/what-should-one-generation-of-ai-agents-leave-for-the-next.md) separates progress at fixed weights from the value of the same record across upgrades. The [worked comparison](./brainstorming/memory-map.md) asks what an author should record to help a later editor. Next, check how the [companion articles](./plan.md#3-revise-the-articles) relate to the lead. The [open research questions](./brainstorming/README.md) can continue separately.

| File | Role |
|---|---|
| [Why the program needs memory research](./why-the-program-needs-memory-research.md) | What work a successor can avoid, and how to distinguish choosing a useful example from improving how agents handle later discoveries. |
| [Historical replay](./historical-replay/README.md) | Two fresh readers reconsidered the earlier drafts. Both questioned the second draft’s treatment of its source. Neither diagnosed competing responsibilities across the pair. The invitation supplied the decision to look again; see [why removing the operator can hide missed problems](../../theory/removing-the-operator-can-hide-missed-problems.md). |
| [Commission for the draft article](./commission-for-the-draft-article.md) | The handoff: what the draft must do, keep and exclude. Start here. |
| [Material for the draft article](./material-for-the-draft-article.md) | The proposals, a suggested outline, the opposing position, the evidence and a reading list |
| [Plan](./plan.md) | The five steps and their checklists |
| [Commission for the note on weight updates and cost](./commission-for-the-note-on-weight-updates-and-cost.md) | The handoff for the one new theory note the article needs |
| [Consumption paths and channels](./consumption-path-sweep.md) | Wording used in the cost note, the wider sweep and the remaining governance uses |
| [Keeping the article short](./keeping-the-article-short.md) | The operator's rule on length, how the lead article's sections map onto the new one, and which claims could become theory notes. For the revision. |
| [Consensus on the formation note](./consensus-on-the-formation-note/) and [on the three notes](./consensus-on-the-three-notes/) | Records of three review rounds with an Astra session, run through `scripts/coordinate.py`. The operator's rulings on the argument are quoted in the `fable-*.md` messages. |
| [Episode: automated revision vs. role-first interactive rewriting](./automated-vs-role-first-revision-episode.md) | Why `commonplace-revise --full` and local claim-question patches entrenched bloat on the two new notes (`8ad70cff8`), what the operator-led task-and-title rewrites (`bd4d51d99`..`994901716`) did differently, and two candidate method changes (`revise-an-article-or-note.md` and `kb/types/note.md` `## Scope`) to extract before closing. |
| [Consultation on the framing](./consultation-on-the-framing.md) | What two other models and a further comment said about an earlier framing |
| [Material from the draft description](./material-from-the-draft-description.md) | Two sections of a deleted draft that nothing else covers |
| [Decisions carried from the focus workshop](./decisions-carried-from-the-focus-workshop.md) | Operator's fixed points on form and inspection, and guidance on inspection words |

The [commission](./commission-for-the-draft-article.md) records the original choices. The operator approved the title, hypotheses and placement of the finished draft.

## When workshops can close

A related workshop can finish before the rewrites that use its results. Before it closes, replace links here and in the plan with lasting references where available. Carry forward any unresolved decision that still affects a rewrite, including who made the proposal and what would settle it.

Close this workshop when the articles and navigation agree on the scope, distinguish the proposed mechanisms from demonstrated results, and give readers a route to the memory research. Record any deferred work where it will be taken up. Then remove this directory and its active-list entry.
