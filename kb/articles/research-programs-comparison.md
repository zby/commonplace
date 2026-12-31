---
type: articles/types/article.md
description: How the Mismanaged Geniuses Hypothesis, Exo, HyperAgents and Commonplace approach improving the way agents work.
byline: Commonplace research team
status: draft
source_notes:
  - kb/sources/the-mismanaged-geniuses-hypothesis-2042588627260018751.ingest.md
  - kb/sources/krentsel-exo-self-improving-systems-at-runtime.ingest.md
  - kb/sources/hyperagents.ingest.md
  - kb/articles/research-program.md
  - kb/theory/a-knowledge-base-can-organize-proposals-for-its-own-reorganization.md
---

# Research programs comparison

> **Draft for discussion.** Everything may change. We welcome [questions and criticism](https://github.com/zby/commonplace/discussions).

These four projects explore different aspects of how agents might improve their own work.

## How should agents divide up a task?

[The Mismanaged Geniuses Hypothesis](https://x.com/a1zhang/status/2042588627260018751) proposes [training models to choose how to break a task into parts](../sources/the-mismanaged-geniuses-hypothesis-2042588627260018751.ingest.md#quotes).

## Can agents adapt their tools while they work?

With [Exo](https://www.krentsel.com/assets/exo/krentsel-exo-preprint.pdf), an agent can [edit its tools and request that the changes take effect](../sources/krentsel-exo-self-improving-systems-at-runtime.ingest.md#quotes) before the task ends. It can even change how it proposes further revisions.

## Can agents improve the way they propose changes to themselves?

In [HyperAgents](https://arxiv.org/abs/2603.19461), agents can rewrite the procedure that generates those proposals. In the main experiments, [the rules for evaluating agents stayed fixed](../sources/hyperagents.ingest.md#quotes).

## Can agents decide what to investigate next?

At [Commonplace](./research-program.md), we ask whether agents using a fixed model could find new research problems by organizing and criticizing earlier findings. One place to look is in the assumptions behind their own tests.

For example, suppose a test checks whether an assistant sent a warning. Would [grouping past cases by when the warning arrived](../theory/a-knowledge-base-can-organize-proposals-for-its-own-reorganization.md) prompt an agent to ask *whether anyone could still act on it*?
