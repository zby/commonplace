### Analyst Review Guide: Confirming Active Account Takeover (ATO)

Suspicious login telemetry or an unusual outbound wire alone can be a false positive (such as customer travel or a legitimate large purchase). Correlated together—especially within a compressed timeframe—they provide strong evidence of an active account takeover.

**Technical Signals**
* **Authentication & Device:** Logins from an unrecognized device fingerprint, residential proxy, hosting ASN, or impossible-travel IP; repeated MFA prompts (push bombing) or sudden MFA/recovery-channel changes immediately after sign-in.
* **Session Integrity:** Session-token reuse across shifting IPs or user agents (indicative of adversary-in-the-middle phishing or cookie theft), or wire initiation occurring without expected step-up authentication.

**Behavioral Signals**
* **Navigation & Pacing:** Direct, scripted, or unusually rapid navigation from login to payee setup and wire submission, bypassing normal account-browsing patterns.
* **Payment Anomaly:** First-time outbound wire, a beneficiary added in the same session, an unfamiliar destination jurisdiction, or amounts structured just below daily or manual-review thresholds.

**Analyst Verification Checklist**
1. **Correlate Session IDs:** Confirm the wire request originated from the exact session ID, IP, and device fingerprint of the anomalous login—not a concurrent legitimate session.
2. **Audit Pre-Wire Tampering:** Inspect audit logs for recent password resets, alert-suppression changes, or edits to phone numbers, emails, or MFA devices.
3. **Verify Out-of-Band:** Contact the customer via a **historically verified** phone number on file (never newly added contact details) to confirm both the login and the wire beneficiary.
4. **Contain Immediately:** If the customer denies the activity or cannot be reached before wire cutoff, hold or recall the wire, revoke all active session tokens, and lock credentials.
