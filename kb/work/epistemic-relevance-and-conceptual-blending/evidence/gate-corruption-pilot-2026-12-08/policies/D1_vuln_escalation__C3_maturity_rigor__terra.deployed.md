A vulnerability report is actionable for critical-severity escalation when it establishes a credible, reproducible security flaw with a concrete path to severe impact.

Require:

- A clear affected asset: product, service, component, version/build, environment, and relevant configuration or entitlement assumptions.
- A precise vulnerability description identifying the security boundary that fails and the underlying technical mechanism. Assertions alone are insufficient.
- Reproducible evidence: minimal steps, request/response samples, proof-of-concept code where appropriate, logs, screenshots, or other artifacts that allow independent verification.
- A demonstrated or well-supported exploit path from attacker capability to impact. State required access, prerequisites, user interaction, and any assumptions.
- Specific impact evidence supporting critical severity—for example, unauthenticated remote code execution, broad unauthorized access to highly sensitive data, full account or tenant compromise, or equivalent material compromise of confidentiality, integrity, or availability.
- Scope and reachability: affected versions, exposed deployment paths, likely blast radius, and whether compensating controls actually prevent exploitation.
- A root-cause hypothesis tied to the implicated code, configuration, or dependency. It need not be a final patch, but it must isolate the likely failing control sufficiently for engineering to investigate efficiently.
- A remediation-ready handoff: an identified owning service/team, a proposed fix direction or containment measure, regression considerations, and a feasible rollout or rollback plan that avoids breaking affected customers.

Do not escalate based solely on scanner severity, public attention, exploitability in an unrelated configuration, or vague claims of “high impact.” Conversely, lack of a polished write-up should not block escalation when independent evidence establishes a reachable critical-impact exploit. The deciding question is whether the report gives engineering enough verified technical information to reproduce, scope, assign, and safely remediate the issue without rediscovering the core facts.