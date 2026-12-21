---
description: Definition - behavioral authority records who consumes a retained artifact, through which channel, and with what force
type: types/definition.md
tags: [learning-theory, artifact-analysis]
---

# Behavioral authority

Behavioral authority records how a [retained artifact](./retained-artifact.md) becomes behavior-shaping: the consumer, the channel, and the force. The same stored object can have different authority in different consumption paths, so authority belongs to the use of an [operative part](./operative-part.md), not to bytes alone.

## Scope

The **consumer** may be a model, router, retriever, runtime, validator, reviewer, maintainer, assembler, or learning loop.

The **channel** may be retrieval, prompt assembly, execution, configuration, validation, routing, ranking, review, or training.

The **force** may be advice, instruction, enforcement, selection or ranking influence, audit trigger, or learning input. Audit records do not have force by themselves; they matter when a consumer acts on them.

Use **consumption path** for the route by which an operative part reaches and acts on a consumer, whether in one step or several. A behavioral authority record describes one step, where one consumer's output can enter the next step's channel. Its **channel** names how that consumer receives or applies the part. For example, a retriever selects a note and a prompt assembler includes it in a model’s input. The model still receives the note through prompt assembly if the assembler always includes it and skips retrieval.

Use the term behavioral authority to make the older knowledge/system-definition distinction precise. A [knowledge artifact](./knowledge-artifact.md) is consumed as evidence, reference, context, explanation, or advice. A [system-definition artifact](./system-definition-artifact.md) is consumed with instruction, enforcement, routing, validation, configuration, evaluation, or learning force. These categories group uses of an artifact. A record gives the specific consumer, channel and force.

Changes to the source of a derived artifact can leave stale guidance in use. Its [lineage](./lineage.md) records what to invalidate or regenerate, and its authority determines how consequential a stale result may be.

## Exclusions

Declared intent is not enough. An advisory note may acquire high effective authority if it is always included in a late prompt position; a formal policy may have no effective authority if no component loads it. Placement within a channel is part of effective authority — the late-prompt example turns on position, not on the channel's kind.

## Misuse Cases

- Calling the whole consumption path a “delivery channel” or “delivery path”. Naming only the model’s channel can hide the earlier step that selects what the model sees.

- Saying a memory "is active" without naming whether it advises a model, enters an instruction channel, enforces validation, influences ranking, or feeds training.
- Treating a Markdown file as low-authority because it is natural-language, even when the harness loads it as standing instruction.

---

Relevant Notes:

- [a consumption channel delivers force without the history that earned it](../a-consumption-channel-delivers-force-without-the-history-that.md) — extends: explains how a channel can confer force without checking authorization for that use
- [consumer, channel and force can stay fixed while the governed use changes](../evidence/consumer-channel-and-force-can-stay-fixed-while-the-governed-use.md) — evidenced-by: examines scoped gates and validators whose governed use varies while consumer, channel, and force stay fixed
