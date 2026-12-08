# Analyst Reviewer Guide: Indicators of Active Account Takeover

**Purpose:** This guide helps analysts judge whether suspicious login and outbound-wire telemetry is strong evidence of an *active* account takeover (ATO), meaning an unauthorized party is currently controlling the account, not just that a login looked unusual.

**Strong technical signals**
- Login from an IP, ASN, or hosting/VPN/proxy provider never previously associated with the customer
- Impossible travel between consecutive sessions
- New or unrecognized device fingerprint, browser, or emulator/automation markers
- Repeated failed authentication followed by success, or MFA reset/enrollment changes shortly before a login
- Session anomalies: unusual user agent, headless-browser traits, or rapid navigation directly to payment or profile-change pages

**Strong behavioral signals**
- Atypical navigation: skipping balance or statement views and going straight to transfers or payee setup
- New payee added, then wire initiated within a short window
- Outbound wires to new beneficiaries, unusual amounts, or first-time destination countries
- Contact details (email, phone, address) changed right before a payment
- Activity outside the customer's historical time-of-day pattern

**What to verify before confirming takeover**
1. Compare the session's device, IP, and geolocation against the customer's 90-day baseline.
2. Confirm whether MFA or credential changes were made, and by which channel.
3. Contact the customer through a known, independently sourced number, not one changed recently.
4. Check whether the beneficiary account has other reported fraud or mule indicators.
5. Review linked accounts for the same device or payee.
6. Determine whether any wire has settled, and begin recall procedures if so.

**Caution:** No single signal is conclusive. Confirm takeover only when several independent indicators align and the customer does not recognize the activity.