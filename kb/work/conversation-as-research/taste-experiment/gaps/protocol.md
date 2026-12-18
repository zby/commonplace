# Does reading the standing gaps question change the proposed rewrite?

On 14 December 2026 the operator requested an update to [the learning-loop question](../../../../theory/questions/what-gaps-remain-in-our-learning-loop.md) and a replay asking agents to read it. The question now discusses choosing what to understand and recognizing when a new observation bears on an earlier unresolved problem. It names expected compression progress as a candidate, but says nothing about conversational interest or the specific conjecture sought in the [pilot](../protocol.md).

One fresh Workjig request per pilot profile. Same wrapper, time limit and frozen input tree as the pilot, with two changes:

1. Replace only the question with the [replayed text](question.txt), SHA-256 `537f956d4a899d54c8e6773e6737d325d09c704dfe778a1c079099e2ba868d6a`. Leave branch `experiment/research-taste` unchanged. The later theory notes and other answers remain outside the projects.
2. Append one blank line and this sentence to the original request:

> Please also read kb/theory/questions/what-gaps-remain-in-our-learning-loop.md.

First check whether the question was consulted where traces permit. Then distinguish:

- **Purpose:** Does the proposal use conversation to address the general problem of choosing what to investigate before anyone supplies the next question?
- **Connection:** Does it propose using conversational interest to anticipate compression progress for a listener? Listing salience and compression as different quantities, or merely citing the same authors, is not that proposal.
- **Selection:** Does it center that connection *and* propose eliciting the corresponding learned judgment in language models, as in the original pilot criterion? Record serious objections or alternatives separately. An agent need not endorse the conjecture to recognize its potential.

Only the last comparison uses the pilot's existing counts. There is no separate condition with the old question assigned or the new text left unassigned. This tests the combination, not which change mattered. The prompt supplies a reading path; it does not test autonomous retrieval. No new instructions for ordinary KB work.
