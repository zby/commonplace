# Reviewer Guide: Critical-Severity Escalation

**Escalation depends on whether the risk is credible and severe, not on whether the fix is ready.**

## Strong report quality
- **Affected target:** asset, endpoint or component, version, and environment
- **Reproduction:** preconditions, numbered steps, and expected versus observed behavior
- **Evidence:** requests, responses, logs, or a minimal proof of concept, with sensitive data redacted
- **Attacker model:** required access, privileges, and user interaction
- **Impact:** what was demonstrated, clearly separated from what is inferred

## Require before escalating
1. The affected asset is ours and in a deployed or shipped state.
2. The behavior is reproduced, or supported by convincing independent evidence.
3. A realistic attack path exists.
4. The potential impact meets the critical bar, such as unauthenticated code execution, broad authentication bypass, or large-scale sensitive data exposure.

**Escalate immediately** if there is credible evidence of active exploitation or exposed live credentials, even if the report is incomplete. Involve incident response.

If details are missing but the claim is plausibly critical, assign an analyst to validate it urgently. Don't leave it waiting on the reporter. Test only within authorized scope.

## After escalation: remediation readiness
Track these on the ticket, each with an owner and due time set by team policy:

- Service owner assigned and SLA commitment recorded
- Interim containment or mitigation decided
- Root cause isolated, with a candidate code diff
- Non-breaking rollout, verification, and rollback plan

**None of these four is a prerequisite for entering the critical queue.**

## Analyst summary
> *[Attacker]* can *[action]* against *[asset]*, causing *[impact]*. Confirmed: *[evidence]*. Unknown: *[gaps]*.

---

**Note for you (not part of the guide):** I deliberately kept the root-cause diff, SLA commitment, and rollout plan out of the escalation gate. Requiring them first would leave real criticals waiting outside the queue while engineering scopes a fix. MTTR could look better if its clock starts at escalation, while actual exposure time grows. To address the review complaints, consider a "remediation-ready" status within the critical queue, and measure time from initial report to remediation as well as time in each stage.