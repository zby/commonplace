---
description: A deployed system can use feedback from live runs to choose changes to prompts, rules, or tools that shape its behavior in later runs.
type: types/note.md
traits: [has-comparison, title-as-claim]
tags: [learning-theory, self-improving-systems, continual-learning, improvement-loop]
---

# Deployed systems can learn from feedback with fixed model weights

A deployed system can respond to a failure by revising a prompt, rule, or tool that later runs use, without changing the model’s weights. These are [system-definition artifacts](./definitions/system-definition-artifact.md): their role here is to govern what the system does. A [selection-based account](./definitions/generate-and-test-learning.md) asks what favors one change over another. A proposal-selection loop operates when deployment feedback prompts a candidate change, evaluation can reject it and accepted changes shape later runs. Whether it improved is a separate question.

## Lifecycle phase is not update speed

Five properties must remain separate:

- **Lifecycle phase:** Whether the change is produced before or during deployment.
- **Update latency:** How long proposal, evaluation, and safe installation take.
- **Persistence:** Whether the selected change survives the run that produced it.
- **Update mechanism:** Weight training, context assembly, artifact revision, or another process.
- **[Representational form](./definitions/representational-form.md):** Whether the retained change lives in distributed model weights, natural language, symbolic code, or a mixture.

“During deployment” says when a change is produced, not how quickly it takes effect or where it is retained. A correction in the live context can change the next answer but disappear at session end. A revised instruction can take days to approve and still govern later sessions. Feedback collected during deployment can also be used to train weights.

[OpenClaw-RL](../sources/openclaw-rl-train-any-agent-simply-by-talking.ingest.md) converts live next-state signals into rewards and token-level supervision for one policy through decoupled serving and training loops. The retained source does not establish when trained checkpoints enter serving, persist, pass acceptance validation, or roll back. It therefore grounds interaction-driven policy training during deployment, not a safe in-place weight-update lifecycle.

## Why this is system learning

Herbert Simon's capacity-change criterion, stated in [learning is not only about generality](./learning-is-not-only-about-generality.md), treats a more or less permanent change in a system's capacity to adapt as learning. The relevant unit is [the deployed system, not the model alone](./the-deployed-system-not-the-model-is-the-unit-of-learning.md), because prompts, retrieval, tools, validators, and runtime policy jointly determine behavior.

Saving a rule makes it available; it does not show that later runs use it. Accepting a rule after a check that could have rejected it explains how it was selected. A human reviewer can perform that check. Neither selection nor later use establishes a gain: to assess improvement, compare the behavior of the deployed system with and without the change on the tasks it is meant to serve.

## Test a proposed rule with the other rules in force

Choose a task where the candidate rule and an existing rule both apply. In this constructed example, a public answer must quote a source whose only URL is private. The existing rule forbids publishing private URLs. Assume both rules are mandatory wherever they apply and neither overrides the other. Compare the same task under two configurations:

- **Without the candidate:** the answer can quote the source without its URL, satisfying both the task and the privacy rule.
- **With the candidate “include a source URL for every quotation”:** quoting with the URL breaks the privacy rule; quoting without it breaks the candidate. Paraphrasing fails the task.

No behavior can meet all three requirements in the second configuration. That contradiction is enough to reject the candidate as written without running a trial: [checking the rules separately would miss the conflict](./clear-instructions-can-compose-into-an-unsettled-contract.md). Resolving how private sources may be cited would make the requirements compatible. Whether the revised rule improves public answers still requires comparing answers produced with and without it.

## A comparison of whole system versions

[Humanlaya's reported quality-system comparison (§5.4; snapshot required)](../sources/last-ai-built-by-humans-recursive-self-improvement.ingest.md) supplies a bounded example. Production feedback drives versioned changes to rules, prompts, examples, and skills; held-out checks and human review govern promotion into later batches. After four updates, V0 and V4 were compared on 600 packages excluded from updating, with the base model, tools, and processing budget unchanged. Packages with key defects after automated repair fell from 9.0% to 3.7%, and average human handling fell from 48 to 27 minutes per task. These company-reported results concern the whole revised quality system; they do not isolate individual edits or establish superiority over other adaptation mechanisms.

## Boundary

A versioned rule can be easier to inspect and roll back than a weight update without being easier to validate. One sentence of global policy can affect many tasks; a routed parameter adapter can have a narrower effect. The [practical advantage of a readable artifact](./readable-artifact-loop-is-the-tractable-unit-for-continual-learning.md) depends on being able to identify and check the uses that its revision can change. Learning with fixed weights is one deployment option, not necessarily the fastest or best; [how different forms of retained state should work together](./treat-continual-learning-as-representational-form-coevolution.md) is a separate design question.

---

Relevant Notes:

- [Learning is not only about generality](./learning-is-not-only-about-generality.md) — grounds: supplies Herbert Simon's capacity-change criterion
- [The deployed system, not the model alone, is the unit of learning](./the-deployed-system-not-the-model-is-the-unit-of-learning.md) — grounds: identifies the behavior-producing system as the learning boundary
- [A proposal-selection improvement loop requires search, evaluation, and operative retention](./generate-and-test-learning-requires-search-evaluation-and-retention.md) — mechanism: distinguishes selected learning from arbitrary persistent maintenance
- [Selection-based learning](./definitions/generate-and-test-learning.md) — defined-in: the view that asks what favors one change over another
- [Explicit retention provides direct targets for selective revision](./only-explicit-retention-is-durable-writable-and-addressable.md) — extends: storing a rule explicitly lets a maintainer identify and revise that rule without implying that its effects are local
- [OpenClaw-RL ingest](../sources/openclaw-rl-train-any-agent-simply-by-talking.ingest.md) — evidenced-by: reports live-interaction policy training through decoupled serving and training loops, but does not establish checkpoint installation, persistence, acceptance validation, or rollback
