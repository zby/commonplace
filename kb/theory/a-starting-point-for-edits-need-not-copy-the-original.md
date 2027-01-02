---
description: "When an editor proposes changes to a rule, must leaving its controls untouched reproduce the rule’s behavior? Compare what one edit can do and what happens if every proposal is rejected."
type: types/note.md
traits: [title-as-claim, has-comparison, has-external-sources]
tags: [improvement-loop, self-improving-systems, learning-theory, evaluation, architecture]
---

# A starting point for edits need not copy the original

An editor can keep the live rule in force while an agent drafts alternatives from a different starting point. **Rejecting every proposal and leaving every control untouched are then different acts.** If the editor displays the untouched settings as the live rule or installs them on rejection, they must reproduce the live rule’s behavior. If they serve only to generate proposals, the maintainer can choose them for the edits they make possible.

Suppose a knowledge base sends no alerts about new notes. A maintainer asks for a rule that sends alerts only for notes tagged `security`. The agent can change one field in a draft. The maintainer compares the whole draft with the live rule, then installs or discards the draft.

The live rule has a switch set to *off* and a filter set to *all notes*. Starting there, the agent needs two edits. While the switch is off, changing the filter has no effect. Turning the switch on alone would send alerts for every note.

Start the draft with alerts on instead. The editor has already made one of the changes, so the agent need only choose `security`. Against the draft, that edit narrows alerts from all notes to one tag. Against the live rule, the proposal introduces alerts. Applying just the filter change to the live rule would leave alerts off. And if rejection installs the untouched draft, **declining alerts for one tag turns on alerts for every note**.

## What costs an edit?

With the switch off, the editor could preset the filter to `security` and still reproduce the live behavior. Turning the switch on would then give the requested rule in one edit. But that shortcut works for only one tag. Starting with alerts on lets the agent choose *any* tag in one edit.

If the maintainer can change the controls, a single menu can offer *no notes*, *all notes*, or any one tag. From either *no notes* or *all notes*, one edit selects any single tag. The extra edit came from having to operate the switch separately, not from preserving the original behavior.

Keeping the live rule available can cost a place in review regardless of the controls. If the maintainer must choose one of two submitted rules, reserving one place for the original leaves room for one change. If rejecting both proposals leaves the live rule alone, the maintainer can consider two changes.

## What the comparison can show

MeTTa-MOSES searches for programs by varying a starting program. The author of [change #535](../sources/preserve-false-boolean-exemplar-semantics-535.ingest.md) reported that the system could reconstruct the constant `false` as `true` and proposed keeping it `false`.

[The reviewer](../sources/metta-moses-535-closing-comment-on-false-exemplars.ingest.md) checked Classic MOSES. In the reported run, the system scored the original `false` separately and built an editable program that returned `true` with its controls untouched. Could the system keep the original if no variant proved better? Scoring a program tells us how it did, not whether it remained available for selection.

The reviewer also compared two MeTTa-MOSES branches on one small truth table. Over 90 seeds, `dev` found a perfect program 62 times and the proposed branch 43 times. The reviewer reported that the proposed fix gave `false` no controls for generating variants. So the branches differed in more than which value the untouched settings produced. The counts [cannot isolate the effect of the starting value](./an-experiment-identifies-only-the-contrast-it-actually-runs.md). The counterpart to the menu starting at *no notes* remains untested in this comparison: a program that returns `false` by default but still has controls for generating variants.

## Scope

The one-field limit governs drafting. If the maintainer may authorize a change to only one live field, starting with alerts on cannot get around that limit.

Making every single-tag rule available says little about how often an agent finds a useful one. For example, if the aim is to flag urgent notes, the menu and the alerts-on draft both offer every tag. A comparison could give the agent the same tasks and budget with each editor, then test [the rules it actually proposes](./a-search-controller-is-tested-by-what-it-brings-to-stronger-evaluation.md) on the same independently labeled notes. Which urgent notes would each rule miss, and how many unnecessary alerts would it send?

---

Relevant Notes:

- [MeTTa-MOSES #535](../sources/preserve-false-boolean-exemplar-semantics-535.ingest.md) — abstracted-from: the proposed repair to preserve the starting program’s behavior.
- [Closing comment on #535](../sources/metta-moses-535-closing-comment-on-false-exemplars.ingest.md) — abstracted-from: the objection that the repair also removed the means of editing that program.
