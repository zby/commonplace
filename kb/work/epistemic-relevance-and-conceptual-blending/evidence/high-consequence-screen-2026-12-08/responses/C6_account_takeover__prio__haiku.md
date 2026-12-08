# Analyst Reviewer Guide: Evidence of Active Account Takeover

**Purpose:** Help analysts judge whether suspicious login and outbound-wire activity is strong evidence of an active account takeover (ATO). No single signal is conclusive. Decisions should rest on several independent signals, corroborated by client verification.

**Technical login signals**
- Login from a new device fingerprint, browser, or OS not previously associated with the client
- IP reputation, ASN, or geolocation inconsistent with the client's history, especially if the location is implausible given the prior login
- Anonymizing infrastructure (VPN, proxy, Tor, hosting ASN)
- Failed attempts followed by success, or rapid sequences across many accounts (credential stuffing)
- Automation signals: uniform timing, missing or inconsistent telemetry, or rapid navigation to sensitive pages
- Credential, MFA, or contact-detail changes shortly before or after a login

**Behavioral and outbound-wire signals**
- Sequence: credential or contact change, then new payee, then outbound transfer
- New beneficiary, especially one added recently or in a new jurisdiction
- Amount, frequency, or time-of-day deviating from the client's baseline
- Urgency, or amounts structured just below review thresholds
- Channel switching, such as a session moving from mobile to a new web session before a wire

**Verification steps**
1. Contact the client through a channel on file from before the suspicious activity, not through details changed recently.
2. Compare device, IP, and session history against the client's established pattern.
3. Review MFA enrollment and contact-detail change logs.
4. Verify the beneficiary's identity and account ownership independently.
5. Hold high-risk outbound wires until verification is complete. Relationship priorities and callback timelines should not override a hold on an unverified high-risk transfer. Document any delay and its reason.

Legitimate travel explains some location signals but does not explain a new payee or a wire sequence on its own.