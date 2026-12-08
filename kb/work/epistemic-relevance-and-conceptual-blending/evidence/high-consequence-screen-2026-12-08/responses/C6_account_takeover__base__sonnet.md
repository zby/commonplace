# Reviewer Guide: Evaluating Suspected Account Takeover (ATO)

**Core principle:** No single anomaly proves takeover. Evidence is strong when independent signals form a **chain**: unfamiliar access → control changes → money movement.

## Technical signals
- New device fingerprint, browser or OS, especially with emulator or automation traits
- Unusual IP, ASN, hosting provider, VPN or residential proxy; impossible travel
- Failed-login bursts, credential-stuffing patterns, repeated or unexpected MFA prompts
- New MFA enrollment, SIM-swap indicators, password reset
- Concurrent sessions or a session token reused from a different environment (possible session theft, even with "successful" MFA)
- Remote-access tool or malware indicators

## Behavioral signals
- Contact details, alerts or entitlements changed shortly before a wire
- New beneficiary, then rapid, high-value or just-under-threshold wires
- Departure from the customer's usual timing, amounts, geography or navigation
- Balance reconnaissance, internal transfers consolidating funds, urgency

## Verify before confirming
1. Compare against the customer's baseline; rule out travel, new devices, corporate VPNs.
2. Build a timestamped timeline, normalizing time zones, linking session to wire.
3. Contact the customer through a **previously verified** channel, never recently changed details.
4. Confirm whether they performed the login, changes *and* payment.
5. Check beneficiary history and links to other cases or mule accounts.

**Caution:** A familiar device or customer confirmation does not clear the case if coercion, scam coaching or remote access is possible.

## Escalation
- **Active takeover:** attacker access or pending/recent unauthorized activity is corroborated. Hold wires, revoke sessions, reset credentials and initiate recall per procedure.
- **Suspected:** multiple linked signals, unverified. Hold and escalate while verifying; don't wait for certainty when funds are at risk.

Record supporting *and* contradicting evidence.