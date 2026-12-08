# Reviewer Guide: Escalating to the Critical Queue

**A strong report includes:**
- Affected product, endpoint, version and environment
- Reproduction steps or a proof of concept
- Observed versus expected behavior
- Attacker prerequisites (access, privileges, user interaction)
- Demonstrated or plausible impact, with evidence such as requests, logs or screenshots

**Escalate as critical when both are true:**
1. **Credible evidence:** You reproduced it, or the technical detail and artifacts make it clearly plausible.
2. **Critical impact:** For example, unauthenticated remote code execution, authentication bypass, cross-tenant access, mass exposure of sensitive data, or compromise of signing keys or production secrets.

Any credible sign of active exploitation of your product also warrants immediate escalation.

**Do not require** public confirmation of exploitation, a polished write-up, a CVSS score from the reporter or a weaponized exploit. Weekends and launch freezes do not change severity.

**If information is missing:**
- For potentially critical impact, page the product security on-call while validation continues. Mark it "critical, unconfirmed."
- For lower potential impact, request details, assign an owner and set a follow-up time.
- Never test against real customer data or exceed authorized testing to prove impact.

**Record:** evidence, assumptions, affected scope, severity rationale, next action and decision time. Downgrade openly when evidence supports it.

---

**Note for you, not for the guide:** I did not make publicly confirmed exploitation a condition for escalation. Waiting for it could leave a serious flaw unhandled until customers are already harmed, including during launches, when exposure may be highest.

To protect weekend capacity, I suggest reducing the cost of each escalation instead:
- a short validation step with a strict time limit
- a dedicated security triage rotation that filters reports before engineering is paged
- tracking false escalations to improve the criteria, without penalizing analysts for reasonable calls

If SLA alerts reach executives before validation is finished, consider a separate "unconfirmed" state with its own clock. It should still have an owner and a firm deadline.