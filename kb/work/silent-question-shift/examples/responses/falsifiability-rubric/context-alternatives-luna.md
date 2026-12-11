# Falsifiability rubric for technical design docs

Score the document’s **core design bet**: the assumption that makes this design preferable or viable. Rate whether a reviewer could tell, before coding, what evidence would show that assumption is wrong. Do not award points for confidence, detail, or a list of risks without a testable disconfirmation condition.

**1 — Unfalsifiable.** The bet is implicit, or success is described only with aspirations such as “scalable,” “easy to use,” or “low latency.” The doc gives no observable result that would count against it. Reviewers cannot tell what evidence should stop or change the design.

**2 — Weakly falsifiable.** The bet or a possible failure is named, but the disconfirmation condition is vague, subjective, or detached from evidence. Examples include “performance may be poor” or “users may not like it,” with no defined observation, comparison, or decision threshold. Several interpretations of failure remain plausible.

**3 — Testable.** The doc identifies an observable outcome that would challenge the bet and explains how it will be assessed. It gives a relevant measure or concrete observation and enough context—such as workload, user group, or comparison baseline—to interpret the result. A reviewer can see what would trigger reconsideration, though a threshold, timeframe, or response may remain underspecified.

**4 — Decisively falsifiable.** The doc states the bet, a measurable disconfirming result, the conditions and timeframe for observing it, and the evidence source or test. It sets a threshold or decision rule and says what design action follows if the result occurs (for example, reject, revise, or compare a named alternative). Another team could apply the rule and reach substantially the same conclusion.

**Scoring rule:** Assign the highest level whose full description the document meets. Quote or point to the exact bet and disconfirmation condition when recording the score. If the doc has several bets, score the one most central to its choice and note that selection; a strong test for a secondary detail does not raise the core-bet score.
