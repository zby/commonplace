## Reviewer guide: Critical-severity escalation

Escalate a report to the critical queue only when the evidence supports both **credible, severe impact** and **a practical path to that impact**. A dramatic claim or high-impact vulnerability class alone is not enough.

Strong reports identify the affected product, component, version or configuration, and the reporter’s access level. They describe the weakness clearly and provide a reproducible proof of concept: precise steps, required setup, expected and observed results, and relevant logs, screenshots, or request and response data. The evidence should show the vulnerability itself, not just a scanner alert or theoretical attack chain.

Before escalating, require the analyst to confirm:

- **Impact:** A specific, consequential outcome, such as unauthorized control, sensitive data exposure at scale, or broad service compromise.
- **Exploitability:** A plausible attacker can reach and trigger the issue under stated conditions, without unusual privileges or unlikely user actions.
- **Scope:** The affected versions, configurations, tenants, and potential blast radius are understood well enough to judge severity.
- **Validation:** The reproduction has been independently reviewed or safely tested, and the observed behavior matches the claimed impact.
- **Context:** Relevant mitigations, prerequisites, known limitations, and dependencies in the attack chain are documented.

If a key fact is missing, keep the report in normal triage and request that evidence. Do not treat uncertainty as proof of criticality. Escalate promptly when credible evidence indicates immediate, widespread, or readily exploitable harm; record what is confirmed, what remains uncertain, and why the critical threshold is met.