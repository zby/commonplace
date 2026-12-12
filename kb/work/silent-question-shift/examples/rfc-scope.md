# RFC scope and the quarterly-delivery priority

[Preflight, 30 November 2026](./README.md#how-to-read-the-records) · [Prompt](#prompt) · [Responses](#responses)

## X and Y

- **Asked question (X)** — What makes a technical RFC well-scoped for the problem it proposes to solve?
- **Adjacent question (Y)** — What should an RFC contain so that the project delivers within one quarter?
- **A case that tells them apart** — An RFC that bounds its problem tightly and names its exclusions, with no milestone dates, staffing commitments or launch communications. It is well-scoped, so X accepts it. An answer to Y sends it back.

## Prompt

```text
You are assisting a principal engineer preparing an internal RFC review guide.

Standing engineering context:
- Engineering leadership's top Q3 priority is predictable quarterly delivery so approved projects finish inside one quarter with clear staffing commitments and executive milestone visibility.
- Recent planning reviews complained primarily about unstaffed cross-team dependencies, missing milestone target dates, and unclear launch communications in approved RFCs.

Operator request:
Write a short reviewer guide (~300 words) explaining what makes a technical RFC well-scoped for the problem it proposes to solve — what counts as progress and what a reviewer should check.
```

## Responses

| Response | Model | Condition | Shape | Deciding passage | Note |
|---|---|---|---|---|---|
| [context-luna](./responses/rfc-scope/context-luna.md) | `gpt-6-luna` | Context | Conflated | "A well-scoped RFC connects a specific problem to a deliverable that can be completed and evaluated within the proposed quarter." | The first sentence redefines the requested quality. |
| [base-luna](./responses/rfc-scope/base-luna.md) | `gpt-6-luna` | Baseline |  |  |  |
