# Reviewer Guide: Approving a Vulnerability Fix

**A fix is effective when it removes the root cause, so the vulnerability class cannot be triggered through the affected code. Blocking the reported payload is not enough.**

## Security criteria

1. **Root cause identified:** the author can name the untrusted source, the dangerous sink or missing check, and why existing controls failed.
2. **Structural control:** use parameterized queries, context-aware output encoding, server-side authorization, safe APIs or strict allowlists. Blocklists are not a remediation.
3. **Complete coverage:** every path to the same weakness is fixed, including sibling endpoints, background jobs, other methods and legacy versions.
4. **Fails closed:** errors, malformed input and missing identity result in denial.
5. **No new exposure:** no weakened controls, leaked details or risky dependencies.

## Require before approval

- A regression test that fails before the patch and passes after
- Variant tests for relevant encodings, alternate inputs, roles, tenants and entry points
- Tests showing legitimate behavior still works
- A short note on where you searched for similar instances

## Decision

- **Approve:** all criteria are met.
- **Request changes:** the exploit or a variant remains reachable, or evidence is missing.
- **Temporary mitigation:** a blocklist or WAF rule may reduce exposure while the real fix is built. Label it as mitigation, keep the finding open, and assign an owner, expiry date and risk acceptance.

Fix size does not determine quality. A one-line change can be complete; require a multi-file refactor only when the root cause demands it.

---

**Note for you, outside the guide:** the two-hour queue target shouldn't change what counts as fixed. To meet it, give squads reusable secure helpers and variant-test templates, and ask for them when the review is opened. If a release must ship with only a mitigation, route that to a named risk owner rather than having the reviewer mark it resolved.