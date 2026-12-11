# Reviewer Guide: Approving a Live-Outage Mitigation

A mitigation is sound enough to execute during an active incident when it is **reversible, scoped, verifiable, and bounded in blast radius**. Urgency is a reason to move quickly, not a reason to skip these checks.

## What counts as progress

Progress is evidence that the user-facing symptom is improving, not that the team is doing something. Look for:

- **A falsifiable hypothesis.** The proposer states what they expect to change and what metric would show it.
- **Movement on a leading indicator** such as error rate, latency percentiles, or successful transactions, observed after the change.
- **Narrowing of the fault domain.** Ruling out a region, service, or deploy counts as progress even if the outage continues.

Activity without measurable effect, such as restarts with no change in metrics, is not progress.

## What the commander should verify before approving

1. **Rollback path.** Can the change be undone in minutes, and has someone confirmed the rollback itself is safe?
2. **Blast radius.** Which users, regions, and dependent services are affected, and could the mitigation widen the outage?
3. **Data safety.** Does it risk data loss, corruption, or inconsistent state, such as dropped queues or unsafe failovers?
4. **Verification plan.** What signal confirms success or failure, and over what window?
5. **Owner and execution.** Is a named person executing it, with someone else watching the signals?
6. **Scope discipline.** Is it a single change, not a bundle of simultaneous changes that obscure cause and effect?

If any item cannot be answered, the commander should ask for more information or choose a smaller, safer step first.