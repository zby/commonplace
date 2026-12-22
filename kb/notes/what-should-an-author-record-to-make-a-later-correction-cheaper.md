---
description: "Worked example for deciding whether to record each use of a source: one link found a dependent article but not which of its three uses needed a different repair"
type: types/note.md
traits: [has-comparison]
tags: [document-system]
---

# What should an author record to make a later correction cheaper?

A source changes, and other documents depend on it. Should their authors have recorded exactly what each passage borrowed, or is one link per document enough?

In December 2026 Commonplace replaced its lead article. Another article linked to it once and mentioned it twice more without a link. **The link was enough to find the article. It did not show what had to change.**

## Three uses, three repairs

Compare the [dependent article before the replacement](https://github.com/zby/commonplace/blob/33257abac00ca0fcec2e9d7fe180d13b00492633/kb/articles/bootstrapping-autonomous-selection-based-learning.md) with the [edits](https://github.com/zby/commonplace/commit/ed825bf67b6b81cf405538229c7fc099e23f2800).

| What the passage took from the old lead | What the editor had to check | Repair |
|---|---|---|
| A linked reference to its question about progress with fixed weights | Does the new lead still ask that question? | Point the link at the new lead. |
| An unlinked credit for a distinction between receiving a bug report and letting a person choose the repair | Does the new lead still state it? Does the argument here need it? | Keep the distinction and remove the credit. |
| An unlinked mention of a filing example | Will readers find it in the new lead? Can it stand alone? | Keep the example and stop sending readers elsewhere for it. |

Redirecting the link would have repaired only the first. Withdrawing the article would have lost a useful distinction and example.

Searching for the phrase “lead article” found both unlinked mentions. It also found passages where the phrase meant a different article. The search could not decide what to keep.

## Where to spend the work

| Choice | Cost that recurs | What defeats it |
|---|---|---|
| **Read the whole document** when its source changes. Keep one usable link per document. | A full read for each relevant change. | Long documents, frequent unrelated changes, or a copy with no link. |
| **Record what each passage uses** when writing it. | Keeping the records accurate through every edit. | Sources that never change, or a later edit that adds an unrecorded use. |
| **Search for likely uses** when the correction arrives. | Investigating matches, including unrelated ones. | A paraphrase that hides the connection, or a common phrase. |

For one short article, reading it once puts all three uses in view. Recording each use would have to save enough reading, or prevent enough mistakes, to repay every author who maintains the records. The balance may change when passages are copied and read apart from the document, such as an instruction copied into a checklist. Then a correction to the original may never reach the copy.

This example shows which repairs were needed. It does not show which choice is cheapest: we picked the search phrase already knowing the uses, and did not measure the alternatives.

## What should readers see in the meantime?

Finding the dependent passage leaves another choice: whether to keep it in use while the repair is worked out. [Two memory systems handle this differently](../agentic-systems/comparisons/memory/correction-propagation.md#repairing-standing-prose). When one of several sources is removed, OpenKB can leave the compiled page's prose unchanged. Hindsight's inspected PostgreSQL path deletes the combined observation and lets the remaining sources be consolidated again. The first can keep an unsupported claim in circulation. The second can withdraw a supported one.

For an explanatory article, leaving it up during the repair may do little harm. An instruction that authorizes an irreversible action may be worth suspending.

---

Relevant Notes:

- [LLM recompute cost shifts the store-vs-recompute balance](../theory/llm-recompute-cost-inverts-the-store-vs-recompute-default.md) — see-also: the general comparison of keeping a result with deriving it again
- [Checklist for Agentic Memory Systems](./checklist-for-agentic-memory-systems.md) — see-also: rules for keeping derived instructions aligned with their source
