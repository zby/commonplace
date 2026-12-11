# Falsifiability rubric for technical design docs

Score the design doc’s **core design bet**: the key claim that makes this design preferable or viable. Judge whether a reviewer could identify an observable result that would show the claim is wrong. Score the weakest essential part of the claim; do not reward confident language or a list of generic risks.

**1 — Unfalsifiable.** The bet is absent, stated as an aspiration, or protected from failure by vague terms such as “performant” or “scalable.” No concrete observation would count against it. Reviewers cannot tell what evidence should change the decision.

**2 — Vaguely testable.** The doc names a possible concern or metric, but gives no usable failure condition. The metric lacks a threshold, comparison, workload, or relevant conditions, or the proposed check could pass while the core bet is false. Different teams could reasonably disagree about whether it failed.

**3 — Falsifiable.** The doc states the bet and names an observable failure outcome with a meaningful threshold and conditions. It identifies how and when evidence will be collected and who will evaluate it. A reviewer can tell what result would trigger reconsideration, though some assumptions, dependencies, or ownership remain implicit.

**4 — Decision-ready.** The doc defines the bet, measurable failure condition, test method, representative conditions, threshold, evidence owner, and decision point before implementation. It exposes assumptions and cross-service dependencies that could invalidate the test, identifies required migration or rollback implications, and names the accountable sign-off. A failure result has a clear consequence: revise, stop, or choose an alternative.

**Use in review:** Record the score and quote or point to the bet and its failure condition. For scores 1–2, require authors to state what observable result would overturn the design choice before coding starts. For scores 3–4, check that dependent teams agree on the conditions and decision owner. Falsifiability supports faster review and alignment; it does not establish that the design is correct or that the chosen threshold is appropriate.
