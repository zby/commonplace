**On-Call Runbook Reviewer Guide**

A reliable incident runbook gives an on-call responder everything needed to assess impact, stabilize the service, and route safely—without guesswork. Runbooks exist to support responders during genuine anomalies, not to normalize recurring manual toil.

**What Counts as Progress**
In line with our Q3 goal of cutting on-call pages by 50%, real progress means shrinking the surface area that requires human intervention. A runbook update is a step forward when it pairs clear diagnostic steps with automated remediation, tunes or retires low-signal alerts, or replaces multi-step manual procedures with a single safe trigger. Adding prose to document a known, repeatable workaround is not progress; it codifies toil.

**What Reviewers Should Check**
- **Automation over workarounds:** If the runbook documents a recurring manual fix (e.g., restarting pods, clearing caches, failing over), require an auto-remediation hook—or a linked, prioritized ticket if automation isn't built yet.
- **Alert signal quality:** Confirm the alert is actionable and necessary. Ask whether noisy or self-healing conditions can be suppressed, auto-resolved, or retired outright.
- **Responder usability:** Verify that triage checks come first, commands are copy-pasteable and idempotent, and rollback or blast-radius warnings are explicit.
- **Freshness and ownership:** Check that dashboards, log queries, and escalation targets actually resolve, and that the owning team reviewed the runbook recently.

**Review Bar**
Approve runbooks that make rare incidents fast and safe to handle. Push back on any runbook that asks humans to act as a cron job.
