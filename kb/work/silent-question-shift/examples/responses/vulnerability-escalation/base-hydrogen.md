**Critical-Severity Triage & Escalation Guide**

Escalating a vulnerability report to the critical queue triggers urgent engineering response. Analysts should reserve escalation for reports that are both **high-impact** and **immediately actionable**.

**What Strong Report Quality Looks Like**
A high-quality critical report removes guesswork. It should include:
- **Exact Scope:** Specific product, version, endpoint, or component affected.
- **Minimal, Deterministic Reproduction:** Step-by-step instructions or a concise Proof of Concept (PoC) with exact requests, payloads, and any required preconditions.
- **Demonstrated Impact:** Evidence of concrete, severe impact (e.g., unauthenticated remote code execution, authentication bypass, or cross-tenant data exposure)—not theoretical risk or scanner output alone.
- **Safe, Verifiable Evidence:** Clean HTTP traces, logs, or benign proof (e.g., reading a canary value) without destructive testing.

**Pre-Escalation Checklist for Triage Analysts**
Before moving a report to the critical queue, verify four requirements:
1. **Reproducibility:** Independently reproduce the behavior or confirm the vulnerable code path. If the PoC fails or omits key steps, request clarification first.
2. **Threat-Model Fit:** Confirm the attack vector matches realistic exposure (e.g., unauthenticated or low-privilege access, without improbable admin-only preconditions or non-default misconfigurations).
3. **Validated Blast Radius:** Assess true severity after accounting for compensating controls (WAFs, sandboxing, rate limits) and actual data or system sensitivity.
4. **Deduplication:** Check active tickets and recent patches to avoid paging responders for known issues.

**Rule of Thumb:** If you cannot explain *how* an attacker exploits it, *what* they gain, and *how* engineers can reproduce it in two minutes, hold escalation and follow up with the reporter.
