---
description: "When someone says only a person can decide what a wiki’s agents should investigate, what would count against that objection, and what would remain open?"
type: types/note.md
traits: [has-comparison]
tags: [evaluation, learning-theory, self-improving-systems, improvement-loop, warranted-autonomy]
---

# How could we tell if language models lack a necessary capacity?

“Agents can answer questions about their own methods. But a person still has to tell them which questions are worth asking.”

Suppose a team of agents picks a worthwhile investigation without a person directing it. That would show that human direction was dispensable on that occasion. If the team fails, we know much less about what language models lack. Perhaps the agents never saw the evidence. Perhaps their instructions left no time to follow it up.

Consider a laboratory analogy. If you can synthesize urea without a living organism, you have answered one question about what it takes to make urea. You haven’t answered what it takes to make life.

There’s a further difficulty with intellectual judgment. An agent that lists a thousand questions may hit on a good one. **Would it spend its one afternoon of investigation on that question?**

## What did the editor contribute?

Imagine a wiki with a carefully maintained index. Every note appears under the right heading. An editor trying to answer a reader’s question opens the index, then searches the wiki anyway. She wonders whether keeping the index complete saves readers any work.

She compares how readers find what they need with a complete index and with a short guide to a few starting points. Suppose readers do equally well with the guide, which takes much less work to maintain. The editor proposes retiring the completeness check.

At what point did the investigation need an editor?

- **“Compare this index with a short guide.”** The editor has supplied the alternative. An agent can still devise a fair comparison and discover which readers would lose out.
- **“Does maintaining this index pay?”** The editor has selected the suspect practice. An agent might invent a better alternative than the guide.
- **“Answer this reader’s question.”** The editor has supplied a reason to use the wiki. Who notices the repeated search, suspects that a passing check rewards wasted work and decides to investigate?

Even handing an agent a folder of searches made immediately after index visits would [supply part of the discovery](../theory/known-target-discovery-benchmarks-show-reachability-not-discovery.md). The editor who assembled it had already picked out the coincidence.

A tool can supply the same hint. If an editor programmed it to flag searches immediately after index visits, the editor chose the pattern in advance. If agents noticed the pattern in ordinary work and built the tool, ask which agents made the discovery and which inherited the hint.

## What would count as a good choice?

Suppose an agent working from reader requests notices the opposite sequence: readers open the index *after* searching. It suspects that readers use the headings to check for whole topics their search terms missed. It compares answers prepared with search alone against answers prepared with both search and the index. On questions that span several topics, readers with the index catch omissions that the others miss.

The agent never saw the editor’s proposal. Its investigation suggests a reason to keep the index that the editor’s sample of questions might have missed. Judge both proposals on fresh reader tasks: what do readers overlook, how long do they take and how much work does the index cost to maintain?

Two comparisons tell us different things. Give everyone comparable requests, access to the same records and a limited budget for investigating improvements.

- **Editors and agents working independently.** Which valuable problems does each find that the other overlooks? This compares two ways of running the wiki.
- **Agents with and without an editor’s suggested questions.** What does the editor’s direction add? Use the same model with [fixed weights](../theory/deployed-systems-can-learn-from-feedback-with-fixed-model-weights.md) so retraining or an upgrade cannot explain a difference.

## Scope

One case can show that the agents **generated** a worthwhile question without being told to ask it. To assess **selection**, record the alternatives they passed over and the fruitless investigations they pursued across many opportunities. Compare their choices with spending the same budget on questions drawn at random from their lists. To assess **productivity**, compare the resulting benefits to readers against the full cost, including the editor’s time.

Even a strong result concerns the agents working with their tools and records. It doesn’t isolate [the judgment the model itself supplied](../theory/base-llm-competences-for-autonomous-generate-and-test-learning.md). Recognizing a familiar problem in search histories also tells us little about novel difficulties that readers never report and the wiki never records.

---

Relevant Notes:

- [What would count as a better improver?](./what-would-count-as-a-better-improver.md) — see-also: an agent encounters a cost its own review tool cannot see.
