# Critical Escalation: Reviewer Guide

A report is actionable when its evidence shows that a real attacker can plausibly cause critical harm. Judge the claim, not the polish, length, reporter reputation or scanner label.

**Require before escalating**

1. **Affected target:** Specific asset, endpoint or component, with version or build and relevant configuration, confirmed in scope and in use.
2. **Attacker preconditions:** Required access, privileges, user interaction, network position and non-default settings.
3. **Reproducible evidence:** Steps, requests or a proof of concept, with expected and observed results. An analyst should reproduce it safely or corroborate it through logs, code or telemetry.
4. **Boundary crossed:** The security control that fails, and what the attacker gains that they should not have.
5. **Demonstrated impact:** For example, remote code execution, authentication bypass or broad sensitive-data access. Separate what was shown from what is inferred.
6. **Severity rationale:** Score realistic exposure and impact under your severity standard, noting mitigations.

**Strong reports** are specific, falsifiable and minimal. They state limitations, redact sensitive data and distinguish this issue from known duplicates or intended behavior.

**Handling uncertainty**

- If credible evidence indicates active exploitation or severe imminent risk, escalate immediately as provisional, even with gaps. Record what is unverified and who will verify it.
- Otherwise, request the missing facts and set a follow-up time. Failure to reproduce alone does not disprove a report.

**Not escalation prerequisites**

A root-cause diff, service-owner SLA commitment and non-breaking rollout plan belong to remediation. Start them upon escalation and track them separately. Their absence must never delay or downgrade a valid critical finding.

---

**Note for you (not part of the guide):** I deliberately kept the three items from recent review complaints out of the entry criteria. Requiring them could improve measured MTTR if the clock starts at critical-queue entry, while leaving real vulnerabilities waiting outside it. To address stalled tickets, I suggest a separate post-escalation checklist with a named owner and deadlines for each item, and measuring MTTR from first receipt.