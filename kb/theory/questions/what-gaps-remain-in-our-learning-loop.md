---
type: types/note.md
description: "Can fixed-model agents decide when to reopen work, which leads to pursue, which methods to invent and adopt, and when to revise the tests used to judge them?"
traits: [has-external-sources, has-comparison]
tags: [improvement-loop, continual-learning, self-improving-systems, learning-theory]
---

# Which decisions in our learning loop still need a person?

## Stakes

**Can agents using a fixed model direct their own inquiry?** At Commonplace, people and agents maintain a shared wiki and the software they use to do research. When one investigation changes how we conduct the next, we call that a learning loop. We know where people have stepped in. We have yet to show where agents could have carried on without them.

[Our research program](../../articles/research-program.md#who-directs-the-next-investigation) asks whether agents could decide when to reopen work, which leads to pursue, which methods to invent and adopt, and when to revise the tests used to judge them. People could still supply purposes, problems and objections. How often would they also have to supply the decisive idea?

## Who decides to look again?

In [one review of two notes about concept formation](../../reference/case-studies/who-reconsidered-the-two-concept-formation-notes.md), the team made 21 local repairs. Then the person directing the review asked what the first note was supposed to establish.

The first draft asked what a search could find if it could try every candidate and recognize a solution. The second asked what limits on a model working alone imply for a search that uses the model. The first draft had taken on part of that debate by promising that the search avoided gradient descent. Reviewers then had to ask whether running a candidate might itself involve gradient descent. Dropping the promise left the argument about what the search could find intact.

Could agents spot that conflict? An investigator [asked two agents to reconsider the original drafts independently](../../reference/case-studies/who-reconsidered-the-two-concept-formation-notes.md#what-two-fresh-readers-noticed). Both questioned how the second draft represented a source. Neither explained how the demands on the two drafts interfered with each other.

The invitation supplied the decision to look again and left the diagnosis open. Two attempts tell us little about how often agents could reach that diagnosis. Neither attempt tested whether agents would interrupt ordinary repairs on their own. The team did not test which version served readers better.

## Which leads deserve investigation?

Software already [flags some problems people miss](../../reference/case-studies/where-change-candidates-come-from-in-commonplace.md#noticing-is-not-purely-human-either). A validator caught an omission from a topic list that the prescribed search had missed. The harder case is deciding to investigate when every check passes. In the review above, the sheer number of qualifications might have prompted an agent to ask which promises the draft actually needed to make.

Even when nothing looks wrong, [a repeated inference can suggest a question](../unexpected-simplicity-as-a-heuristic-for-compression-progress.md). Suppose three procedures work reliably. Each has a different explanation, yet all three arguments make the same difficult step. Could a common principle explain that step and predict when a fourth procedure would work?

What might make this lead promising? In [a paper on machine curiosity](../../sources/driven-by-compression-progress.ingest.md), Jürgen Schmidhuber considers a system that receives no external reward or knows no way to increase it. Under those conditions, he proposes that the system seek observations it expects will help it describe its history more compactly. In our example the repeated step suggests where a shorter explanation might be possible. We would have to compare the length of the common principle plus the remaining differences with that of the three separate accounts.

That gives us a lead. It leaves open [how much time to spend pursuing it](../open-ended-improvement-allocates-search-before-evaluation.md) while other questions compete for attention. What if a fourth procedure once seemed to contradict the principle? [Grouping the four investigations](../a-knowledge-base-can-organize-proposals-for-its-own-reorganization.md) by the step they share could bring the exception to a reviewer’s attention. Would reviewers reopen the question more often with that grouping than without it?

## Which methods should agents invent and adopt?

In [the change to how Commonplace checked topic guides](../evidence/commonplace-as-a-reflective-system.md#governance-and-actor-allocation), the maintainer chose the problem, helped agents frame a solution, judged its merits and decided to adopt it. Software enforced the resulting rule. Could agents devise and judge a change when there is no cheap check of whether it helps?

Return to the two drafts. Suppose an agent suspects that a succession of local repairs can hide a disagreement about what the draft needs to establish. What review method would catch that? The agent might propose pausing after every series of repairs or only when several qualifications concern the same claim. [Accepting one rewrite](../an-accepted-edit-verifies-the-change-not-the-rule.md) tells us little about either rule.

A [generate-and-test learning loop](../definitions/generate-and-test-learning.md) needs alternatives, a way to reject them and a way to make accepted changes affect later work. The team can [compare the alternatives at hand](../generate-and-test-learning-needs-only-a-local-comparison.md) without scoring every possible state of the wiki. Here the team could try each rule against current practice on comparable drafts.

Who will [seek evidence that could reverse the decision](../../notes/can-an-llm-judge-which-changes-are-worth-making.md)? An agent might look for times when reconsideration led to a worse draft. If the records preserve only accepted changes, finding no rejected rewrites offers little reassurance.

**Does the rule change later reviews?** Withhold it on some drafts and compare which arguments reviewers reopen. If reviewers never consult the rule, the team can investigate why before deciding whether the advice itself is sound.

**Does using it help?** Reviewers might reopen more arguments yet discard necessary qualifications. A study of [Knowledge-Centric Self-Improvement](../../sources/knowledge-centric-self-improvement-2607.19592.ingest.md) illustrates what fixed scoring rules make possible. The authors report gains on unseen coding exercises and visual puzzles when agents received memos drawn from guidance earlier agents had distilled across tasks.

We lack an equally straightforward check for many changes to the wiki, including **representation choices**: how to organize records, which distinctions to name or retire, and whether a rule belongs in prose guidance, a structured schema or executable code ([representational form](../definitions/representational-form.md)). Agents can extract a claim, split a note, synthesize an explanation across notes, relink or regroup them, reformulate a claim or retire it, and try [better ways to organize the wiki itself](../the-bitter-lesson-may-favor-automating-knowledge-organization.md). A validator can check that a link resolves. Whether a new grouping or encoding helps a later researcher discover an overlooked exception is [harder to judge](../oracle-strength-spectrum.md). Even several reviewers may [share a blind spot](../reviewers-share-the-fields-prior-so-interpret-findings-by-stance.md).

## When should agents change the test?

Suppose the team adopts a review procedure whenever it resolves more objections in the same time. A procedure that deletes every claim a reviewer challenges could win even when it removes the reason to read the note. What should change?

- **The criterion.** Suppose the team adds a new requirement to preserve the conclusions readers need and the evidence for them. If the team keeps that requirement and uses it to decide which review procedures to adopt from then on, this is [double-loop learning](../definitions/single-loop-and-double-loop-learning.md).
- **Enforcement.** If the requirement already applied but the scoring program ignored it, correcting the program would enforce the existing standard.
- **Neither.** If the requirement and the program were sound but the team scored the wrong draft, the error lies in running the review.

A [proposed experiment with rules for filing documents](../../notes/how-can-we-test-whether-an-agent-improves-its-own-methods.md#a-first-experiment-revising-what-a-routing-check-requires) asks whether an agent can distinguish these cases. The experimenter supplies evidence of failures. Could the agent question a passing score without that invitation? And when an agent can edit both the method and the tests that check it, [a passing score no longer shows that earlier checks still hold](../heuristic-learning-is-generate-and-test-learning-with-a-new-generator.md#open-implication-a-better-generator-does-not-by-that-fact-make-checking-cheaper) unless something outside the edited test checks the tests.

## What would show that agents directed the inquiry?

[Commonplace includes its maintainers](../../reference/commonplace-declared-frame.md). To assess what the agents could do without their help, distinguish what a person asked for from the decisions the request already settled. “Review these drafts” gives agents a task. “Do these arguments get in each other’s way?” supplies the idea to investigate. Even an objection can supply that idea. A standing instruction to pause after ten repairs supplies the occasion even if nobody intervenes during the review.

One test would [withhold the human prompt for a particular decision](../../notes/how-can-commonplace-bootstrap-an-autonomous-improvement-loop.md) while leaving agents time, evidence and authority to act. Check whether inherited instructions or earlier notes already supply the answer. Trace who or what prompted each inquiry, developed alternatives, designed or revised the test, rejected or adopted a change and brought it into later use. Some contributions may be joint or impossible to attribute.

State the **system boundary**, the **class of changes** and the **horizon** (within one task versus across tasks), and separate direct or triggered writes—such as adding a rule after a fixed count of reports—from changes governed by a test that can reject ([generate-and-test learning](../definitions/generate-and-test-learning.md#system-boundary-class-of-changes-and-horizon)). When a person runs the rejecting test outside the agent boundary, the agent learns without self-improving by generate-and-test learning; putting a reject-capable test inside the boundary reaches self-improvement for that class of changes; putting revision of the test itself inside the boundary reaches double-loop learning.

An independent reader could record concerns without alerting the agents. Comparing the two accounts later can reveal [opportunities the agents passed over](../removing-the-operator-can-hide-missed-problems.md). The reader and the agents could still miss the same problem.

What happens when inquiry stalls? Compare similar cases where agents receive a specific suggestion, a general invitation to continue or the same extra time without a prompt. Repeated progress only after someone supplies the crucial idea would count against autonomy.

## Did the changes help?

An agent could decide on its own to interrupt every review and make most drafts worse. To test the benefit of revising methods with the model fixed, [compare teams on fresh work](../../notes/how-can-we-test-whether-an-agent-improves-its-own-methods.md). One keeps the original wiki and methods fixed. Another can record what reviewers did and what happened, without adding advice or changing rules. A third can also add, revise or retire methods. Comparing the last two teams tests how much revising methods adds beyond accumulating observations.

Have independent readers judge which useful conclusions survive scrutiny and trace how later investigations use them. Count the cost of unsuccessful investigations, upkeep, human help and mistakes made before a change was reversed.

## Scope

The human purpose stays fixed while agents reconsider how to serve it. An agent could decide what a draft needs to establish given the reader’s question. If a person changes the intended audience, the agent has received a new assignment.

Even a successful sequence of investigations leaves open how long improvement could continue as the record grows and [whether further training would contribute more](./will-stronger-models-dissolve-off-weights-improvements.md).

## Unsettled

- How reliably do agents notice opportunities to improve their methods? Could they improve how they choose by studying the opportunities they missed?
- When does [repeating a check](../error-correction-works-above-chance-oracles-with-decorrelated-checks.md) improve judgment enough to repay the effort? How could agents tell that the check favors useful changes over plausible ones?
- When a change makes later work worse, can agents [trace the damage](../credit-assignment-without-a-chain-rule-is-a-debugging-problem.md) to a particular instruction, a program or their interaction?
- Can agents [keep the wiki useful as it grows](./how-do-we-fight-bloat-in-agent-produced-systems.md) by merging or retiring guidance and turning recurring checks into tools?
- As agents add skills and rules that interact in untested combinations, can they [keep the cost of checking which old skills still work affordable](./how-can-a-learner-afford-to-check-which-skills-still-work.md), or does checking overtake the savings from proposing changes more cheaply?
- Can they improve on [the methods people gave them](../a-bootstrap-fits-the-bitter-lesson-only-if-learning-outgrows-it.md) for maintaining the wiki?

---

Relevant Notes:

- [What a fixed-weight generate-and-test learning loop still needs from its base model](../base-llm-competences-for-autonomous-generate-and-test-learning.md) — extends: separates what software can enforce from the interpretation, diagnosis and judgment a model may need to supply
- [Defining improvement for open-ended work](../defining-improvement-for-open-ended-work.md) — grounds: compares changes by their consequences for the work a team expects to face
- [How do we value notes?](./how-do-we-value-notes.md) — contrasts: isolates the decision to keep an individual note
