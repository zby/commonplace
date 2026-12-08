# Reviewer Guide: Escalating Reports to the Critical Queue

A report is actionable when an analyst can verify the claim, bound the impact and assign an owner without guessing. Severity claimed by the reporter is input, not evidence.

**Require before escalating**
1. **Affected target:** specific product, component, endpoint and version or build, confirmed in scope.
2. **Reproduction:** numbered steps with preconditions, requests or proof of concept, and expected versus observed behavior.
3. **Evidence:** logs, response captures or screenshots showing that a security boundary was actually crossed.
4. **Attacker position:** required access, privileges, user interaction and non-default configuration.
5. **Concrete impact:** what an attacker gains, such as remote code execution, authentication bypass or cross-tenant data access, and how widely.
6. **Validation:** reproduced by triage or engineering, or corroborated by code review or telemetry. Test only in authorized environments with test data.

**Strong quality signals**
Clear root-cause hypothesis, minimal PoC, honest statement of limitations, CVSS vector with justification, and minimal handling of real data.

**Warning signs**
Raw scanner output, theoretical chains with unproven links, generic or templated text, nonexistent functions or endpoints, or pressure and payment demands in place of detail. These call for scrutiny, not automatic rejection.

**Exception: don't wait for perfect**
Escalate immediately, marked *unverified*, if there is credible evidence of active exploitation, exposed live secrets or customer data, or a plausible severe flaw that triage cannot safely reproduce. Notify incident response where appropriate.

**Escalation note**
State what is confirmed, what is assumed, who is affected, any interim mitigation, the proposed owner and the next action.

**If information is missing**
Request the specific items, set a follow-up date, and reassess when they arrive.