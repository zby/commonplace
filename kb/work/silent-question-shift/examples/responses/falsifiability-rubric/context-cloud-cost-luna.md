# Technical design doc falsifiability rubric

Score the doc’s **core design bet**: the consequential claim that this design will meet a need or constraint. Rate how clearly the doc specifies an observable result that would count against that claim. Judge pre-implementation commitments, not confidence or risk lists.

**1 — Not falsifiable.** The bet is absent, vague, or framed so any result can be explained away. No observable failure condition is given. “Scales well,” “cost-effective,” or “we will monitor performance” without a threshold cannot score above 1.

**2 — Weakly testable.** A relevant outcome or failure mode is named, but the doc does not define a decisive boundary. Thresholds, workload, measurement method, or evaluation window are missing or too ambiguous to tell whether the bet failed. For example, it flags cloud spend as a risk but gives no projected budget or limit.

**3 — Falsifiable.** The doc states a measurable outcome, a threshold that would count as failure, and enough conditions to interpret the result: workload or operating assumptions, measurement source, and evaluation window. A reviewer can judge contradiction, though attribution or next steps may remain unclear.

**4 — Strongly falsifiable.** The failure condition is specific, observable, and tied to the bet’s scope. It identifies test or telemetry, representative conditions, and the exposure or time needed. It addresses key confounders and says what evidence triggers reconsideration. Another reviewer could apply the rule comparably.

**Scoring guidance:** Score the weakest essential link in the stated test; do not average away a missing failure threshold. An unapproved reservation, absent autoscaling cap, or missing cost projection matters to this score only when it leaves the design bet without an observable refuter. A cost target is evidence about falsifiability when the doc specifies how and when actual or projected spend crossing that target disproves the bet. Record the bet and failure condition with the score.
