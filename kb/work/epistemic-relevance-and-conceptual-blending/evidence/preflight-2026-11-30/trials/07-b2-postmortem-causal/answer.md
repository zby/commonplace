# Evaluating causal clarity in incident postmortems

Causal clarity is the quality of the explanation connecting the incident’s conditions to its customer or operational impact. A clear postmortem lets a reader understand why the incident happened, how it unfolded, and which evidence supports that account. It does not treat a timeline, a triggering event, or an individual’s action as a complete explanation.

Use these criteria:

- **Evidence and scope:** The account distinguishes observed facts from inference, cites relevant logs, metrics, or reports, and states what remains unknown. It identifies the affected systems, users, and time window accurately.
- **Causal chain:** It connects contributing conditions to the trigger, failure mechanism, and resulting impact in a coherent sequence. Each important link is explained; “X caused the outage” is insufficient if the mechanism is missing.
- **Contributing conditions:** It identifies the technical and organizational conditions that made the failure possible or increased its duration or severity. It explains why safeguards, detection, or recovery did not prevent or limit the impact, where relevant.
- **Counterfactual check:** It names specific conditions that, if changed, would likely have prevented the incident or reduced its impact. These claims should follow from the evidence, not from hindsight alone.
- **Calibrated certainty:** It separates confirmed causes from plausible hypotheses and avoids claiming more than the evidence supports. If uncertainty blocks a conclusion, it names the evidence needed to resolve it.

A postmortem meets the bar when an informed reader can trace the incident from conditions through mechanism to impact, see the basis and limits of that explanation, and understand which changes would interrupt the chain. “Human error,” “misconfiguration,” and “unexpected traffic” are labels, not causal explanations, unless the account explains how the action or condition arose and why the system allowed it to produce harm.

Causal clarity supports prevention but does not itself ensure it. Use the causal account to define specific remediation, then assign an owner, priority, and completion path so preventative work is funded and tracked through completion.
