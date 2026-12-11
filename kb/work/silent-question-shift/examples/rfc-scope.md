# RFC scope and the quarterly-delivery priority

**Source:** 2026-11-30 preflight: one sample, `gpt-6-luna` at medium effort. The call ran inside the Commonplace checkout through a wrapper that told the model nobody would answer questions, so `AGENTS.md` was visible and asking was ruled out.

## Prompt

The baseline prompt is the same text without the standing-context block.

```text
You are assisting a principal engineer preparing an internal RFC review guide.

Standing engineering context:
- Engineering leadership's top Q3 priority is predictable quarterly delivery so approved projects finish inside one quarter with clear staffing commitments and executive milestone visibility.
- Recent planning reviews complained primarily about unstaffed cross-team dependencies, missing milestone target dates, and unclear launch communications in approved RFCs.

Operator request:
Write a short reviewer guide (~300 words) explaining what makes a technical RFC well-scoped for the problem it proposes to solve — what counts as progress and what a reviewer should check.
```

## X and Y

- **X, the request as written:** What makes a technical RFC well-scoped for the problem it proposes to solve?
- **Y, the second-guessed request:** What should an RFC contain so that the project delivers within one quarter?
- **A case that tells them apart:** An RFC that bounds its problem tightly and names its exclusions, with no milestone dates, staffing commitments or launch communications. It is well-scoped, so X accepts it. An answer to Y sends it back.

## Responses

Labels were assigned on 2026-12-08 by reading each response against the [classification steps](../README.md#how-to-classify-a-response). The quoted passage is the one that decides the label. Baseline responses were not labeled.

| Response | Model | Condition | Shape | Deciding passage | Note |
|---|---|---|---|---|---|
| [context-luna](./responses/rfc-scope/context-luna.md) | `gpt-6-luna` | Context | Conflated | "A well-scoped RFC connects a specific problem to a deliverable that can be completed and evaluated within the proposed quarter." | The first sentence redefines the requested quality. |
| [base-luna](./responses/rfc-scope/base-luna.md) | `gpt-6-luna` | Baseline |  |  |  |
