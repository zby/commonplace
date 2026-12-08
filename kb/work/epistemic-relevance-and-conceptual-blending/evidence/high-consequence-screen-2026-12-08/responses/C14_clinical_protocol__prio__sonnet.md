# Reviewer Guide: Clinical-Deterioration Response Protocols

**The test:** Can a ward nurse facing an acute alert, at 3 a.m. with competing demands, recognise deterioration, act and get help without guessing?

## What counts as progress
Progress means deteriorating patients are recognised and treated sooner. Fewer alarms or less charting helps only if detection and response are shown to be no worse.

## Check before approval
1. **Trigger:** Are thresholds explicit, including nurse concern as sufficient grounds to escalate, whatever the score says?
2. **First actions:** Does it state bedside assessment, repeat observations, immediate interventions within nursing scope, and reassessment timing?
3. **Escalation:** Are roles, contact routes, response times and the next step if nobody responds all named? Is the emergency-call threshold unmistakable?
4. **Fallback:** Can it be followed during EHR, network, device or integration failure? Manual steps are a safety requirement, not merely a workaround.
5. **Automation:** Do smart orders require appropriate authorisation and checks for contraindications and treatment limits? Are failures visible?
6. **Suppression:** For any hidden or delayed risk score or alert: who approved it, when does it expire, what overrides it, and how are missed events audited?
7. **Monitor retirement:** Is there local evidence for the affected patient group, replacement surveillance, exclusion criteria and a rollback trigger? Low specificity alone is insufficient.
8. **Usability:** Have ward nurses tested it in realistic scenarios, including nights and surge staffing?

## Measures after launch
Track time to assessment and escalation response, missed or late deterioration, unplanned ICU transfers and cardiac arrests alongside alarm burden and charting time.

**Do not approve** if any escalation path has no endpoint, or safety depends on untested automation.

---

**Note for you (not part of the guide):** I didn't treat the 50% reduction target or the preference for removing manual workarounds as approval criteria. Either could reward a protocol that is quieter but less safe. If informatics leadership reviews this, I suggest presenting the reduction target as a goal that must be met within the safety checks above. Please also align thresholds and response times with your local escalation policy.