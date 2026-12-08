# Reviewer Guide: Evidence of Active Account Takeover

**Strong evidence** is a linked chain: unauthorised access, then account changes, then money movement. Independent signals that corroborate each other outweigh any single anomaly.

**Technical signals**
- Unrecognised device or browser, especially with a new authentication enrolment
- Impossible travel, or anonymising or hosting-provider IPs
- Credential stuffing, password reset, or repeated MFA prompts before success
- Recent SIM swap, number port or call forwarding
- Session token reused from a different device or network, or signs of remote-access tooling

**Behavioural signals**
- Contact details, alerts or authentication changed shortly before a wire
- New beneficiary followed quickly by a large or urgent transfer
- Limit increases, balance consolidation or probing small payments
- Navigation, typing, timing or amounts that depart from the client's baseline

**Weigh carefully**
Travel, a VPN or a new phone can explain one anomaly. They do not explain away a connected sequence. Wealth tier or travel history is not proof of legitimacy, and a successful one-time passcode is not either.

**Verify**
1. Build a timeline linking login, changes and wire by session, device and IP.
2. Contact the client using details on file *before* the suspicious changes, never those supplied in the session or an inbound request.
3. Ask whether they performed each action, including whether anyone coached them or had remote access.
4. Check travel and device history against independent records.
5. Check beneficiaries against known fraud and mule intelligence.

**Classify**
- **Confirmed:** client denial or equally decisive evidence of unauthorised control, with account activity consistent with it.
- **Strongly suspected:** corroborated chain, client unreachable. Escalate and apply protective holds per policy without waiting for certainty.
- **Authorised but possibly scammed:** route to scam handling.

Record evidence for and against.