# Reviewer guide: Is this RFC well-scoped?

A well-scoped RFC connects a specific problem to a bounded change and a way to tell whether that change helped. It gives enough context to judge the proposal without turning into a general redesign of the surrounding system.

Start with the problem statement. Check that it names affected users or components, describes the current failure or constraint, and gives evidence that the problem matters. The proposal should address that problem directly. Ask whether the RFC distinguishes observed facts from assumptions and whether its claimed scope matches the evidence. A broad solution needs evidence for the breadth; otherwise, the author should narrow the claim or identify the extra questions as unresolved.

Then check the boundary. The RFC should say what is included, what is explicitly out of scope, and which interfaces or behaviors may change. Look for hidden dependencies: migrations, callers, operations, security, reliability, ownership, and compatibility. Each matters only where it can alter the problem, solution, or rollout. Alternatives should be compared on the criteria that matter to this problem, including the cost of doing nothing. Detail that does not help decide among approaches can move to follow-up work.

Progress is a credible reduction in the stated problem, not the number of features or pages delivered. The RFC should define observable success criteria and a way to assess them: a metric, test, operational signal, or decision point. Criteria should fit the proposed change and its time horizon. Where outcomes are uncertain, a limited experiment, staged rollout, or explicit learning objective can count as progress if it can change the next decision.

Before approval, ask:

- Can a reviewer state the problem and intended outcome in one sentence?
- Does every major part of the proposal contribute to that outcome?
- Are assumptions, dependencies, risks, and trade-offs visible?
- Can the team tell after implementation whether the proposal worked?
- Is there a clear owner and path for rollout, rollback, and follow-up?

If these answers are unclear, request the smallest clarification or boundary change that makes the decision reviewable. Do not demand certainty where the RFC can define a safe way to learn.
