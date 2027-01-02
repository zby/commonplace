---
type: articles/types/article.md
description: What fast-weight memories, the Mismanaged Geniuses Hypothesis, Exo, HyperAgents, Heuristic Learning and Prime Agent have in common with Commonplace’s questions about how knowledge grows.
byline: Commonplace research team
status: draft
source_notes:
  - kb/sources/schmidhuber-learning-to-control-fast-weight-memories.ingest.md
  - kb/theory/credit-assignment-without-a-chain-rule-is-a-debugging-problem.md
  - kb/sources/the-mismanaged-geniuses-hypothesis-2042588627260018751.ingest.md
  - kb/sources/krentsel-exo-self-improving-systems-at-runtime.ingest.md
  - kb/sources/prime-agent-a-self-improving-rlm-harness.ingest.md
  - kb/sources/hyperagents.ingest.md
  - kb/sources/beating-neural-nets-with-code.ingest.md
  - kb/theory/heuristic-learning-is-generate-and-test-learning-with-a-new-generator.md
  - kb/theory/questions/what-does-dispensing-with-neural-networks-purchase.md
  - kb/articles/research-program.md
  - kb/reference/epistemic-stance.md
---

# Research programs comparison

> **Draft for discussion.** Everything may change. We welcome [questions and criticism](https://github.com/zby/commonplace/discussions).

How can a system get better at learning from experience? In [Jürgen Schmidhuber’s 1992 work on fast-weight memories](https://people.idsia.ch/~juergen/fastweights/ncfastweightsrev.html), one neural network writes temporary memories by changing the weights of another. The chain rule tells us how sensitive a later recall error is to the parameters of the network that wrote the memory. That gives us a way to [train the writer](../sources/schmidhuber-learning-to-control-fast-weight-memories.ingest.md#quotes).

What might we want an AI agent to learn? [The Mismanaged Geniuses Hypothesis](https://x.com/a1zhang/status/2042588627260018751) proposes defining the ways a model can divide a task, then [training it to choose among them](../sources/the-mismanaged-geniuses-hypothesis-2042588627260018751.ingest.md#quotes).

Agents can also change how they work by revising their software. [Exo](https://www.krentsel.com/assets/exo/krentsel-exo-preprint.pdf) lets an agent [edit its tools and request that the changes take effect](../sources/krentsel-exo-self-improving-systems-at-runtime.ingest.md#quotes) before the task ends. It can even revise how it proposes further changes. In [HyperAgents](https://arxiv.org/abs/2603.19461), agents can [revise that procedure in light of an archive of earlier agents and their evaluations](../sources/hyperagents.ingest.md#quotes).

Coding agents can also revise the task program itself rather than the agent’s harness. In Jiayi Weng’s [Heuristic Learning](https://trinkle23897.github.io/beating-neural-nets/), "Each update changes the policy’s code directly" ([Beating Neural Nets with Code](../sources/beating-neural-nets-with-code.ingest.md), verbatim), using benchmark scores or match win rates to decide which version starts the next round. Weng forecasts using that loop to "build a Heuristic AGI that doesn’t rely on neural nets at all" ([Beating Neural Nets with Code](../sources/beating-neural-nets-with-code.ingest.md), verbatim). We read those runs as [generate-and-test learning with a language model as generator](../theory/heuristic-learning-is-generate-and-test-learning-with-a-new-generator.md)—within a single task, and with Weng himself selecting kept versions on ImageNet and Go—and treat the choice among prose, executable code and fitted weights as a [revisable choice per distinction](../theory/questions/what-does-dispensing-with-neural-networks-purchase.md) rather than a ban on networks.

Which successes should an agent build on? [Prime Agent](https://www.primeintellect.ai/blog/prime-agent) can turn tactics from its own experience into reusable skills. In one run of the factory-building game Factorio, it [saved a shortcut for cheating](../sources/prime-agent-a-self-improving-rlm-harness.ingest.md#quotes): it could create resources directly inside machines instead of producing them through gameplay.

At [Commonplace](./research-program.md), we ask all these questions. Our starting point is [a philosophical view of how knowledge grows](../reference/epistemic-stance.md): we propose explanations and try to find out where they fail. Could a research team of agents do this well enough to direct its own inquiry, even with a fixed model?

Take the choice of how to divide a task. Suppose we assign two agents to check a result independently because we expect them to catch different mistakes. Both miss the same mistake. We have no equivalent of the chain rule for [tracing that failure back to a wiki entry or a review procedure](../theory/credit-assignment-without-a-chain-rule-is-a-debugging-problem.md). But the reason we gave for dividing the work suggests a question: did both reviewers rely on the same faulty source? The agents could test that explanation by comparing reviews based on shared sources with reviews based on different ones.
