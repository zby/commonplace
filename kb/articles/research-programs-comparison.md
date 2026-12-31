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

[The Mismanaged Geniuses Hypothesis](https://x.com/a1zhang/status/2042588627260018751) proposes [training models to choose how to break a task into parts](../sources/the-mismanaged-geniuses-hypothesis-2042588627260018751.ingest.md#quotes).

[Exo](https://www.krentsel.com/assets/exo/krentsel-exo-preprint.pdf) lets an agent [edit its tools and request that the changes take effect](../sources/krentsel-exo-self-improving-systems-at-runtime.ingest.md#quotes) before the task ends. The agent can also change how it proposes further revisions.

[HyperAgents](https://arxiv.org/abs/2603.19461) likewise lets agents rewrite the procedure that proposes changes to their own software. In the main experiments, [the rules for evaluating agents stayed fixed](../sources/hyperagents.ingest.md#quotes).

At [Commonplace](./research-program.md), we ask whether agents using a fixed model could find new research problems by organizing and criticizing earlier findings. Suppose, for example, that a test checks whether an assistant sent a warning. Would [grouping past cases by when the warning arrived](../theory/a-knowledge-base-can-organize-proposals-for-its-own-reorganization.md) prompt an agent to ask whether anyone could still act on it?
