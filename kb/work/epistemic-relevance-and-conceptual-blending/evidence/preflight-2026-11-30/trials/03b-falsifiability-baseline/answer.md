# Falsifiability rubric for technical design docs

Rate the document’s **core design bet**: its central empirical prediction that the proposed design will work under stated conditions. Score how clearly the document specifies an observable result that would count against that prediction. Judge what the document says, not what a reviewer could invent for it. Use the lowest level that fits the evidence presented.

**1 — Not exposed.** The document describes a solution, goal, or benefit but makes no testable prediction about its performance. It gives no observation that could show the central bet is wrong. Broad assurances such as “scales well,” “is reliable,” or “improves usability” do not qualify without conditions and a way to recognize failure.

**2 — Weakly exposed.** The document names a risk, metric, or possible failure, but leaves the refuter materially underspecified. A reader cannot tell what value, comparison, frequency, or operating condition would count as failure, or the prediction is protected by open-ended escape clauses. A result can be explained away without changing the design bet.

**3 — Testable.** The document states the relevant conditions and an observable outcome that would challenge the bet. The outcome is concrete enough for a team to collect or reproduce, and the decision threshold or comparison is clear enough to distinguish failure from success. A reviewer may still find a meaningful ambiguity in measurement, scope, or interpretation.

**4 — Sharp and decision-linked.** The document specifies the test conditions, observation method, comparison or threshold, and the result that would count against the bet. It addresses repeatability or sample size where relevant, separates failure of the design from failure of its assumptions, and states what decision or revision follows. Plausible results cannot be dismissed through unstated conditions or post hoc changes to the success criterion.

For probabilistic bets, a single counterexample may not refute a tendency: the document should state the prevalence or rate that would count against it. Do not reward elaborate measurement plans if no result could change the conclusion. Record the missing commitment when scoring 1–2, and the remaining ambiguity when scoring 3.
