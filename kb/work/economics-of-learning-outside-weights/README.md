# When does it pay to learn outside the weights?

Posed by the operator on 2026-12-27 while reconsidering [The Commonplace research program](../../articles/research-program.md).

**Could better language models make it economical for agents to do most of their subsequent learning in shared notes and programs?** We want a first-principles argument for when that shift might occur and what could prevent it.

Start with [Where should a discovery live?](./Where-Should-a-Discovery-Live.md). This discussion draft works through a case where cheaper programming eliminates the range of uses for which updating weights is the least expensive option. Its prices are illustrative. The open question is whether the assumptions hold for enough of the intellectual work we care about.

[What does it cost to keep a lesson in the weights?](./what-does-a-lesson-in-the-weights-cost.md) estimates the costs of writing a lesson into weights and of carrying it there. Its figures from the literature are unverified until the sources are ingested.

The break-even comparison has been extracted to [Training is cheapest only for use counts between its break-even points with notes and programs](../../theory/training-is-cheapest-only-for-use-counts-between-its-break-even.md).

## What would give agents an advantage?

One agent invents a distinction while writing a note. Another reads it, finds a counterexample and revises the definition. How soon can other agents safely rely on the correction? Compare the full cost of each revision and its [uses before the next revision](../../theory/learning-in-several-forms-may-stay-competitive-as-compute-grows.md), including the work of finding and checking affected conclusions.

The operator suggested that agents could control which concepts they combine and how. A model could in principle emulate the wiki and its programs. When does it pay to make a combination explicit anyway? Consider an algorithm proved optimal under stated assumptions. What does it cost to establish that an implementation preserves the guarantee as the system changes? The [exact bookkeeping workshop](../exactness-and-the-limits-of-gradient-learning/README.md) considers how a model might learn such a rule.

## What would settle the question?

At comparable quality, account for computation, elapsed time and human judgment. Allow selective weight updates, transfer across tasks and mixtures of methods. Distinguish the share of revisions made outside the weights from the share of research progress they enable.

The operator also asked whether these economics might favor a smaller model approaching [Karpathy’s “cognitive core”](https://www.dwarkesh.com/p/andrej-karpathy). Keep that prediction separate. A small active model could also draw on a large bank of learned parameters.

Close with the strongest defensible comparison, the assumptions that decide it and evidence that could reverse it. Identify what the research program can claim, even if the case supports only a division of labor. Extract durable conclusions before retiring the workshop.
