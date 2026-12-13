# A reusable handoff can reveal what no single answer does

Suppose a critic should know which of two tied texts won but not which of three texts is already in the library (the *incumbent*). Could we save a trip back to the coordinator by giving the critic a way to resolve *any* two-way tie on the numbered texts?

Use the [Commonplace revision tournament's priority order](../../../../instructions/cp-skill-revise-autoreason/SKILL.md#2h-aggregate-with-borda-count): incumbent beats synthesis beats revision. The coordinator knows which text has which role. The proposed critic is hypothetical. The actual tournament closes its judges before the coordinator breaks ties.

A rule that works for any pair lets the critic compare texts 1 and 2, then compare the winner with 3. The text that wins the second comparison is the incumbent. The rule need not mention a single role. Even if the critic is asked to use it only once, the ability to answer the questions that *didn't* arise is enough. An isolated coordinator can instead release only the result of the actual tie.

## When is one result safe?

Take a weaker requirement than [limiting the critic's best guess to one chance in two](what-a-blind-second-review-costs.md). Just keep at least two positions possible for the incumbent. Fix the role mapping before the scores arrive. Any pair can tie under every allowed mapping. In every case the critic sees the tied pair and its winner, with no other clues to the mapping. A three-way tie is excluded: its winner is always the incumbent.

The tournament's [balanced label order](../../../../instructions/cp-skill-revise-autoreason/SKILL.md#2f-build-blind-judge-packets) suggests a tempting design. Choose a starting row privately at random and rotate through the three rows:

| Text 1 | Text 2 | Text 3 | Who wins a tie of 1 and 2? |
|---|---|---|---|
| Incumbent | Revision | Synthesis | 1 |
| Synthesis | Incumbent | Revision | 2 |
| Revision | Synthesis | Incumbent | 2 |

Every role occupies every position once. Yet if 1 beats 2, the critic knows the first row was used.

**All six orders must remain possible.** First, every position must be possible for the incumbent. If not, let the other two positions tie. The incumbent must be among them and must win. Now consider any ordered pair, say 1 beating 2. That result can arise with 1 as incumbent. To keep another incumbent possible, 3 must be the incumbent, 1 the synthesis and 2 the revision. Each of the six ordered pairs forces a different such row. Conversely, with all six possible, the winner of any pair tie can be either the incumbent or the synthesis, leaving the incumbent outside the pair in the latter case.

Position balance can be kept: privately choose one of the six orders with equal probability, then use its three rotations for three readers who each see only their own row's numbered texts. This solves only the stated problem. With six equally likely mappings for a given tied pair, the winner is still the incumbent two times in three. And if the critic is called only when the incumbent loses, the call identifies it as the text outside the tie however the labels were chosen.
