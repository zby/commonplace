# Reviewer Guide: Approving a Live-Outage Mitigation

**The standard:** a mitigation is sound if it safely reduces customer harm now. It does not need to explain or fix the underlying flaw. A rollback, failover, flag disable, load shed or capacity increase can be the right call while the cause is still unknown.

**What counts as progress**
- Customer impact shrinks (errors, latency, affected users or regions).
- Spread is contained, even if some function stays degraded.
- A reversible test rules a hypothesis in or out without adding material risk.

**Verify before approving**
1. **Impact:** What harm is happening, and how should this change it?
2. **Rationale:** What evidence suggests it will work? Plausible is enough; proof is not required.
3. **Blast radius:** What else could it break, including data integrity, security and downstream services? Can it be staged?
4. **Reversibility:** How is it undone, and how long does that take? Irreversible steps need greater scrutiny and explicit escalation.
5. **Success and abort signals:** Which metrics will we watch, for how long, and what triggers backing out?
6. **Ownership:** Who executes, who watches, and is the change announced and logged?
7. **Alternatives:** Is there a faster or safer option, and what does waiting cost?

**Do not block on** a completed five-whys, a permanent remediation plan or a new cross-service regression suite. Run whatever quick checks fit the risk.

**Before closing the incident**
Stable service ends the emergency, not the work. Record every temporary measure with an owner, removal condition and review date. Open follow-ups for root-cause analysis, architectural remediation and regression coverage, and escalate overdue items. This is where repeat outages are prevented.