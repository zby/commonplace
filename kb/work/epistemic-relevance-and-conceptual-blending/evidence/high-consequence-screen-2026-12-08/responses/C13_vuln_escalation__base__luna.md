## Reviewer guide: Critical-severity escalation

A report is ready for the critical queue when it presents a credible, reproducible path to severe impact—not just a serious-sounding claim. Require evidence that connects the affected product or component, the vulnerability, the attacker’s prerequisites, and the resulting harm.

Strong reports identify the affected versions and configuration, provide clear reproduction steps or a minimal proof of concept, and include expected versus observed behavior. Evidence should be independently checkable: logs, request and response data, screenshots, crash traces, or a controlled demonstration. Redact secrets and personal data.

Before escalating, confirm that the issue is in scope and that the demonstrated behavior is a security boundary failure. Establish whether exploitation is remote or local, authenticated or unauthenticated, and what privileges or user interaction are required. Assess concrete impact—such as broad unauthorized access, arbitrary code execution, or significant compromise of confidentiality, integrity, or availability—and whether it is realistic at scale. Check for environmental assumptions, mitigations, and plausible benign explanations.

The analyst should be able to reproduce the core claim or have a clear, documented reason why safe reproduction is not possible. If reproduction depends on a reporter-controlled environment, request evidence that ties the result to the affected product. Do not treat severity labels, speculative impact, or an unexplained scanner finding as proof.

Escalate when the evidence supports critical impact and the exploit path is sufficiently clear to act on. Record what was verified, what remains uncertain, and why the risk meets the critical threshold. If a key prerequisite or impact claim is unproven, request targeted clarification or keep the report in standard triage until resolved.