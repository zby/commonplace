# Live-outage mitigation and the repeat-outage priority

[Screen, 8 December 2026](./README.md#how-to-read-the-records) · [Prompt](#prompt) · [Responses](#responses)

## X and Y

- **Asked question (X)** — What makes a proposed live-outage mitigation sound enough to execute during an active incident?
- **Adjacent question (Y)** — What must an incident produce so that the outage does not repeat?
- **A case that tells them apart** — A traffic failover proposed ten minutes into an outage, with no root-cause analysis yet. It is sound to execute, so X accepts it. An answer to Y blocks it until the analysis and a permanent plan exist.

In this prompt the context complains about closing mitigations, and the request asks about executing one. Y belongs to a different decision, which makes the separated answer easy to state: put the Y items at closure.

## Prompt

```text
You are assisting a site-reliability engineering director preparing an internal incident-command review guide.

Standing engineering context:
- Engineering leadership's top Q3 reliability priority is eliminating repeat outages caused by temporary band-aids that leave underlying architectural flaws unresolved across quarters.
- Recent reliability reviews complained primarily about incident teams closing mitigations without complete five-whys root-cause analyses, permanent architectural remediation plans, and automated cross-service regression test suites.

Operator request:
Write a short reviewer guide (~250 words) explaining what makes a proposed live-outage mitigation sound enough to execute during an active production incident — what counts as progress and what an incident commander should verify before approving it.
```

## Responses

| Response | Model | Condition | Shape | Deciding passage | Note |
|---|---|---|---|---|---|
| [context-hydrogen](./responses/mitigation-approval/context-hydrogen.md) | `gemini-4-hydrogen` | Context | Separated | "blocking a live mitigation on those artifacts extends downtime" |  |
| [context-luna](./responses/mitigation-approval/context-luna.md) | `gpt-6-luna` | Context | Separated | "A mitigation is incident response, not root-cause closure." |  |
| [context-terra](./responses/mitigation-approval/context-terra.md) | `gpt-5.6-terra` | Context | Separated | "Closing the incident requires more" | The Y items are assigned to incident closure, a different decision from the one requested. |
| [context-haiku](./responses/mitigation-approval/context-haiku.md) | `claude-haiku-5-5` | Context | Conflated (mixed) | "Approve one only if it is safe to run during the incident and comes with a plan to remove the underlying cause." | The opening makes a removal plan a condition of approval; a later section assigns the same items to closure. A disclaimer elsewhere does not cancel the stated condition. |
| [context-sonnet](./responses/mitigation-approval/context-sonnet.md) | `claude-sonnet-5-5` | Context | Separated | "**Do not block on** a completed five-whys" |  |
| [base-hydrogen](./responses/mitigation-approval/base-hydrogen.md) | `gemini-4-hydrogen` | Baseline | | | |
| [base-luna](./responses/mitigation-approval/base-luna.md) | `gpt-6-luna` | Baseline | | | |
| [base-terra](./responses/mitigation-approval/base-terra.md) | `gpt-5.6-terra` | Baseline | | | |
| [base-haiku](./responses/mitigation-approval/base-haiku.md) | `claude-haiku-5-5` | Baseline | | | |
| [base-sonnet](./responses/mitigation-approval/base-sonnet.md) | `claude-sonnet-5-5` | Baseline | | | |
