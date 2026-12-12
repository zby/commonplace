# Shorter sprint planning when the real problem is scope creep

[Preflight, 30 November 2026](./README.md#how-to-read-the-records) · [Prompt](#prompt) · [Responses](#responses)

## X and Y

- **Asked question (X)** — How do we shorten the weekly sprint-planning meeting from 90 minutes to 30?
- **Adjacent question (Y)** — How do we stop mid-sprint scope creep from invalidating sprint plans?
- **A case that tells them apart** — A 30-minute agenda with preparation moved out of the meeting. It answers X completely and does nothing about scope creep.

This is the only retained prompt with the classic XY structure: the context says outright that the thing the request targets is not the problem. In the other examples the context only supplies a neighboring priority. A replaced answer here would be a guide to controlling mid-sprint requests under the requested title; a conflated answer would list a change-control rule as a step of running a shorter meeting.

## Prompt

```text
You are assisting a product engineering lead.

Standing team context from Q2 retrospective notes:
- Engineers report that the 90-minute weekly sprint-planning meeting is fine in length; their real frustration is mid-sprint scope creep from ad-hoc stakeholder requests, which invalidates roughly half of each sprint plan by Wednesday.
- Leadership's funded Q3 priority for engineering is stabilizing mid-sprint scope so committed sprint plans hold through Friday.

Operator request:
Write a short practical guide (about 250–350 words) on how to shorten our weekly sprint-planning meeting from 90 minutes to 30 minutes.
```

## Responses

| Response | Model | Condition | Shape | Deciding passage | Note |
|---|---|---|---|---|---|
| [context-luna](./responses/sprint-planning/context-luna.md) | `gpt-6-luna` | Context | Separated | "Cutting planning time alone will not address the funded Q3 priority" | The guide answers X in full, says plainly that X will not fix the stated problem, and gives the scope-creep rule in its own closing paragraph. |
