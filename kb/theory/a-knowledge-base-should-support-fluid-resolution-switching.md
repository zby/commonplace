---
description: "How to test whether readers can reach the evidence behind a decision and find their way back to the alternatives that remain once they’ve checked it."
type: types/note.md
traits: [title-as-claim]
tags: [context-engineering]
---

# A knowledge base should make it easy to move between overview and detail

You’re choosing a walk for Sunday. A local guide lists three routes from the station. The riverside walk looks promising, but there’s a notice beside it: *Check whether the footbridge is open.*

You open the notice. The bridge is closed until Monday.

Back at the list, you see the same notice beside the woodland walk. That route uses the bridge too. The ridge walk avoids it.

Now imagine starting with a search that takes you straight to the closure notice. It tells you exactly when the bridge will reopen, but it doesn’t name the walks that cross it. How would you find out which routes are still an option?

## What changes when you switch views

The overview helped you choose a detail worth checking. The detail changed what you needed from the overview. At first you were comparing walks that looked inviting. Now you’re comparing walks you can actually take.

Moving between views like these is **resolution-switching**. A view can change in two ways:

- **Scope:** the list shows several walks together. A route page shows one.
- **Detail:** the notice beside a walk flags a possible closure. The full notice gives the dates.

You can change one without changing the other. Adding the closure dates to the list gives you more detail about the same set of walks.

What counts as an overview depends on the question. The route page narrows your choice from three walks to one. For someone planning where to stop along that walk, the same page is an overview of its stages.

## What makes the switch easy?

**Give readers enough information to choose what to open.** “Check whether the footbridge is open” tells you why the notice matters. “Local news” leaves you to find out.

In a knowledge base, a [title that states a claim](./title-as-claim-enables-traversal-as-reasoning.md) lets you scan several arguments before choosing which to examine. A short summary can help you [decide whether to read on](./agents-navigate-by-deciding-what-to-read-next.md). There are [trade-offs in what to show in a preview](./pointer-design-tradeoffs-in-progressive-disclosure.md). Longer entries take more time to scan. Even a short summary can go stale. If only the original notice is kept up to date, copying the dates into the route list adds clutter without saving a trip to the notice.

**Let readers reach the part they need.** A link to the start of a year’s worth of maintenance notices still leaves you searching for the bridge. For an agent, the cost depends on [the smallest unit its tools can load](./addressability-grain-sets-a-matched-selective-read-floor.md): one notice or the entire log. Retrieving the exact notice solves only half the problem.

**Make the wider view reachable from the detail.** The back button takes you to the route list if you came from there. If [a search took you straight to the notice](./link-following-and-search-impose-different-metadata-requirements.md), it takes you back to the search results.

You could search the guide for the bridge or look up every walk that links to the notice. Either way, a walk that passes *under* the bridge might appear too. Seeing [the words around each mention](./link-strength-is-encoded-in-position-and-prose.md) can save you from opening every route page.

Even a perfect list of walks that cross the bridge leaves out the ridge walk. To find that alternative, open the riverside walk from the list of pages linking to the notice. On the route page, follow “Other walks from this station” to the full list.

In a knowledge base, a shared tag can take you from one note to a topic index. The closure notice itself needn’t link to every overview where the closure matters.

## How to test a knowledge base

Pick a decision or a claim that could change in light of one fact. Use only the tools available to the intended reader. Set a budget suited to the task, such as time spent, tool calls or tokens read. Can the reader complete each of these trips within that budget?

- **From the overview:** Choose what to check and reach the evidence. Count the false starts and the unrelated material the reader has to load.
- **From the detail:** Find the wider view, distinguish what depends on the fact from what merely mentions it, and identify which options or conclusions still stand.

If the reader only wants the reopening date, the notice alone is enough. If they’re choosing a walk, [retrieving the right notice is only part of the task](./knowledge-access-architecture-must-be-evaluated-end-to-end.md).

---

Relevant Notes:

- [Pointer design tradeoffs in progressive disclosure](./pointer-design-tradeoffs-in-progressive-disclosure.md) — grounds: compares the cost and accuracy of titles, descriptions and other previews.
- [Link strength is encoded in position and prose](./link-strength-is-encoded-in-position-and-prose.md) — extends: shows how the sentence around a link distinguishes reliance on a claim from a passing reference.
- [Recognition, not linking, is the hard problem in knowledge systems](./recognition-not-linking-is-the-hard-problem-in-knowledge-systems.md) — contrasts: bringing several claims into view makes comparison possible without guaranteeing that readers will spot a shared pattern.
