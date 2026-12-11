# Reviewer Guide: Approving a Live-Outage Mitigation

**The bar:** a mitigation does not need to fix the root cause. It needs to reduce customer harm, or the risk of more harm, with a downside you understand and can contain.

## What counts as progress

- Restoring or partially restoring a user-facing function
- Stopping the spread, such as isolating a bad region or shedding low-priority load
- Buying time before a known limit (disk, quota, certificate, queue depth)
- Safely ruling out a leading hypothesis, labeled as a diagnostic rather than a fix

A quieter alert or a healthier internal metric is not progress unless it tracks user impact.

## Verify before approving

1. **Target:** What symptom will this change, and what evidence connects the action to it? A plausible, reversible step can proceed on weaker evidence than a risky one.
2. **Expected signal:** Which metric should move, in which direction, and by when?
3. **Blast radius:** What else could break? Consider dependencies, capacity, data integrity and security.
4. **Reversibility:** What is the exact rollback, how long does it take, and who runs it? If irreversible, require stronger evidence and explicit escalation.
5. **Scope:** Can it be tried on one host, cell or percentage of traffic first?
6. **Execution:** Is there a named operator, the exact command or change, and awareness of other in-flight actions?
7. **Cost of waiting:** Is acting now safer than gathering more information?

## Decide and follow through

State **approve**, **hold** (naming the missing fact) or **reject** (with the reason). Record the decision and check-back time.

At check-back, compare results with the prediction. If the signal has not moved, do not quietly stack another change: decide whether to roll back, wait with a new deadline, or reassess.