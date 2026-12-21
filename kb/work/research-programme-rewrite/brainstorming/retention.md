# Can accumulated experience make judgment cheaper?

A parser can answer “Does this note carry the tag?” The [draft](../../../articles/what-should-one-generation-of-ai-agents-leave-for-the-next.md#1-retention-can-the-wiki-stay-useful-as-it-grows) now asks “Does this note deserve it?”

Imagine a topic on agent memory. A paper mentions a memory store but studies how agents choose tools. Another never uses the word *memory* but shows how a correction changes the next tool choice. What would a reviewer need to decide which belongs?

**Possibility to explore:** a short membership rule plus a few cases that expose its limits could replace a long list of precedents. A contrary possibility is that the rule just moves the work to adjudicating exceptions.

- What grows: stored examples, distinct judgments handled reliably, or the variety of new cases? The first can grow without either of the others.
- Compared with keeping the cases alone, what happens to work per decision at comparable quality? Count revising the rule and correcting misclassifications, not just reading it.
- Would a rule that saves model calls but demands more operator judgment support the conjecture?

A human-written rule could answer the cost question. Whether an agent can discover and maintain it belongs in [transfer](./transfer.md). Decide whether the article needs a scaling prediction or a more modest comparison of ways to retain experience.

See [the recurring cost argument](../../../theory/one-case-for-continued-weight-updates-rests-on-the-recurring-cost-of.md).
