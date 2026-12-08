### Account Takeover (ATO) Review Guide: Login & Outbound-Wire Telemetry

**Why This Combination Matters**  
Suspicious login activity paired with an outbound wire request is strong evidence of an active takeover because attackers typically monetize compromised access immediately via irreversible payment rails. Because legitimate client travel can trigger location alerts, analysts must distinguish true compromise from benign travel before confirming an ATO.

**Strong Technical Signals**
- **Device & Environment Mismatch:** An unrecognized device fingerprint, emulator or automation artifacts, or an abrupt change in OS/browser profile.
- **Network Anomalies:** Access from datacenter/hosting ASNs, known anonymizers/VPNs, or impossible-travel velocity—as opposed to expected roaming carrier or hotel/airport networks.
- **Account & Session Manipulation:** Credential-stuffing bursts prior to success, immediate MFA re-enrollment, contact-detail changes, or session-token reuse bypassing normal login flows.

**Strong Behavioral Signals**
- **Direct-to-Value Navigation:** Bypassing normal balance or statement review to immediately access security settings, payee management, or wire initiation.
- **Transfer Deviations:** A newly added or unverified beneficiary, near-balance-drain or round-dollar amounts, or transfer timing and sizing inconsistent with historical wire behavior.

**What Analysts Must Verify to Confirm an ATO**
1. **Correlate the Session Timeline:** Verify whether profile/MFA edits, payee creation, and wire initiation occurred within the same anomalous session.
2. **Rule Out Legitimate Travel:** Check whether the device fingerprint is previously trusted and whether IP/carrier telemetry aligns with known travel patterns.
3. **Verify Out-of-Band:** Contact the client using a *pre-existing, verified* phone number (never newly updated contact details) to confirm the wire. When high-risk technical and behavioral signals converge without a credible travel match—or the client denies activity—confirm the ATO and stop the wire immediately.
