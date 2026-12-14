---
description: Loading writing methodology into an already-committed context window is expensive; a one-line log entry preserves the improvement signal at near-zero cost and lets a separate pass do the fix
type: types/note.md
traits: [title-as-claim]
tags: [kb-maintenance, curation, goal-prioritization, context-engineering]
---

# Traversal improvements should be deferred via logging to avoid mid-task context switching

Every time an agent traverses a note — following a link, searching for context, looking for connections — it may notice something worth improving: a weak description, a missing link, a title that's a topic instead of a claim, a stale reference. The insight from arscontexta's [incremental formalization](https://raw.githubusercontent.com/agenticnotetaking/arscontexta/refs/heads/main/methodology/incremental%20formalization%20happens%20through%20repeated%20touching%20of%20old%20notes.md) is that these traversals are not just reads — they're opportunities for the graph to improve through use.

But fixing things on the spot is wrong for our system. The agent is mid-task — answering a question, writing a note, connecting documents. Editing a note encountered along the way may require opening the [editing procedure](../instructions/cp-skill-edit/SKILL.md) and its collection and type contracts. That work competes with the task that brought the agent to the note.

## The log as deferred improvement

The solution is to separate noticing from fixing. The agent appends one line to `kb/log.md` and stays on task. During [collection triage](../instructions/triage-collection-for-maintenance.md), the agent can compare leads from the log with other maintenance work under the same reading budget.

This matches the [wikiwiki principle](./wikiwiki-principle-lowest-friction-capture-then-progressive-refinement.md): capture with zero friction, refine later. The log entry is the lowest-friction capture possible — one line, no frontmatter, no filename to choose, no methodology to consult.

## What the agent notices during traversal

- **Weak descriptions** — topic summaries instead of retrieval filters
- **Missing links** — "this note should reference X but doesn't"
- **Topic-as-title** — titles that label a subject instead of making a claim
- **Stale references** — paths that don't exist, outdated directory names
- **Missing tag membership** — a note meets a tag’s inclusion condition but lacks the tag. Check the note’s metadata or the generated membership list. A selective tag head can omit a member.

These are all things the agent can recognise without deep analysis — pattern-matching during normal reading.

## Co-evolution

The arscontexta note describes a bidirectional relationship: "The agent gets better at navigating the graph. And the graph gets better at being navigated." In our system this co-evolution is mediated by the log. The agent's traversal experience generates improvement signals; processing those signals improves the graph; the improved graph makes future traversals more productive.

The key difference from Luhmann's Zettelkasten (and [Ars Contexta’s model](../agent-memory-systems/reviews/arscontexta.md)) is that we explicitly defer the improvement rather than doing it in-place. Luhmann could scribble a correction on a card in seconds. An LLM agent improving a note requires loading writing methodology, which is expensive. The log is the mechanism that preserves the co-evolution pattern while respecting the cost structure of LLM agents.

---

Relevant Notes:

- [wikiwiki principle](./wikiwiki-principle-lowest-friction-capture-then-progressive-refinement.md) — grounds: the log is zero-friction capture; processing is progressive refinement
- [instruction specificity should match loading frequency](./instruction-specificity-should-match-loading-frequency.md) — grounds: the agent shouldn't load writing methodology during traversal, which is why we defer
- [Indexes lower recall when they suppress retrieval that would find more](./indexes-lower-recall-when-they-suppress-retrieval-that-would-find-more.md) — grounds: when a stale index appears exhaustive it can suppress further retrieval, which makes the omission worth logging
- [Context isolation for focus conflicts with global prioritization](./context-isolation-for-focus-conflicts-with-global-prioritization.md) — exemplifies: instantiates the narrow-deep execution versus wide-shallow triage split by logging noticed defects for a later pass instead of prioritizing them inside a focused reading context
