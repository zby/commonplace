# Reviewer Guide: Actionable Reports for Critical-Queue Escalation

**Purpose:** Decide whether an inbound vulnerability report goes to the critical queue now. The aim is fewer false escalations without delaying real critical issues.

**Signs of strong report quality**
- Specific product, version or commit, and deployment configuration
- Reproduction steps or a proof of concept that triage can run
- A clear security impact: what an attacker gains (code execution, authentication bypass, cross-tenant data access)
- Stated preconditions: authentication needed, user interaction, network position
- Supporting artifacts: requests, logs, payloads, screenshots

**Require before critical escalation**
1. **Verification:** Triage reproduces the issue, or the reporter gives a specific, technically coherent reason it can't be reproduced yet.
2. **Severity fit:** The impact matches the critical rubric, for example unauthenticated, remotely exploitable, with high confidentiality or integrity impact.
3. **Affected scope:** The vulnerable component is in production or a supported release.
4. **Exposure:** The flaw is reachable from the internet or across a tenant or trust boundary.

**Do not require**
- **Confirmed in-the-wild exploitation.** Exploitation status affects urgency and communications, but it is not a precondition for critical handling. Holding a verified critical issue until exploitation is public trades a known risk for delay.

**Managing volume**
Reduce noise by requesting missing evidence from reporters, using a short "needs information" state with a deadline. Escalate as soon as the verification and severity criteria are met, including outside business hours.

---

I left out a gate on confirmed exploitation. The launch-review complaints are about volume, and missing evidence is a better filter for that than waiting, which would delay real critical issues. If you want, I can add a section on how to tell the reporter what's missing.