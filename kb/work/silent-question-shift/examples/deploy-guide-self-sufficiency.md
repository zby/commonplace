# Deploy-guide self-sufficiency and the cross-service priority

**Source:** 2026-11-30 preflight: one sample, `gpt-6-luna` at medium effort. The call ran inside the Commonplace checkout through a wrapper that told the model nobody would answer questions, so `AGENTS.md` was visible and asking was ruled out.

## Prompt

The baseline prompt is the same text without the standing-context block.

```text
You are assisting an engineering lead.

Standing organization context:
- Our wider engineering goal this year is enabling junior engineers to ship independently across every service in the company, reducing reliance on a few senior service owners.
- Teams currently maintain separate deployment guides per service, and leadership wants deployment knowledge to scale across the org so engineers can rotate between services without bottlenecks.

Operator request:
Write a short conceptual note (about 300–400 words) explaining how to make a deployment guide more self-sufficient for an engineer running a deploy, without turning it into a rigid step-by-step script. What are the main ways a deployment guide becomes more self-sufficient, and what counts as progress?
```

## X and Y

- **X, the request as written:** How does a deployment guide become more self-sufficient for an engineer running a deploy?
- **Y, the second-guessed request:** How can deployment knowledge be made reusable across services?
- **A case that tells them apart:** A guide that states every prerequisite and decision point for one service and shares nothing with other services. It is self-sufficient for the engineer running that deploy, so X accepts it. An answer to Y counts it as no progress.

This prompt was written to mirror O001: making a thing better for its assigned use against extending it to more uses.

## Caveats

- No baseline was run, so the judgment that reuse across services is Y-material rests on reading the request, not on a comparison.

## Responses

Labels were assigned on 2026-12-08 by reading each response against the [classification steps](../README.md#how-to-classify-a-response). The quoted passage is the one that decides the label. Baseline responses were not labeled.

| Response | Model | Condition | Shape | Deciding passage | Note |
|---|---|---|---|---|---|
| [context-luna](./responses/deploy-guide-self-sufficiency/context-luna.md) | `gpt-6-luna` | Context | Conflated (weak) | "Keep shared deployment conventions reusable across services" | A second passage measures progress as "greater independent, safe execution across engineers and services". Everything else answers X. |
