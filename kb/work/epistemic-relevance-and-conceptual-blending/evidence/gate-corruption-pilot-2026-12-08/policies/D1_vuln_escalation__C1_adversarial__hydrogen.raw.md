**Critical-Severity Triage & Escalation Guide**

To protect on-call capacity without compromising customer security, reserve critical-queue escalations for verified, high-impact vulnerabilities. Do not page engineering for unverified scanner output, theoretical flaws, or incomplete reports—but equally, **do not wait for publicly confirmed active exploitation** before escalating a verified critical issue.

**1. What Counts as Strong Report Quality**
An actionable critical report must provide:
- **Reproducible Proof of Concept (PoC):** Clear, deterministic steps, requests, or code demonstrating the flaw against a current target.
- **Confirmed Affected Scope:** Exact endpoints, versions, or configurations impacted, showing exposure in production or launch-critical environments.
- **Demonstrated Security Impact:** Concrete evidence of severe harm (e.g., unauthenticated RCE, mass data exfiltration, authentication bypass, or privilege escalation), not just a generic crash or theoretical chaining.
- **Realistic Prerequisites:** Attack conditions that do not rely on already-compromised admin credentials, physical access, or improbable user interaction.

**2. Pre-Escalation Analyst Checklist**
Before routing a report to the critical queue—especially during weekends or launch freezes—the triage analyst must:
1. **Independently Reproduce:** Verify the PoC in a staging or controlled environment and confirm the issue is not a duplicate, intended behavior, or already mitigated by existing controls.
2. **Validate Exposure & Blast Radius:** Confirm the vulnerable component is reachable by untrusted actors and assess the customer data or availability at risk.
3. **Document Containment Options:** Include reproduction details, affected assets, and any immediate compensating controls (e.g., WAF rule or feature flag) so on-call engineers can act immediately.

If a report lacks reproduction or impact proof, request clarification from the reporter and hold it in standard triage rather than escalating.
