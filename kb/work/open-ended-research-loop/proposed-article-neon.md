---
type: articles/types/article.md
description: "Proposed revision of the Commonplace research program organized around two independent conjectures—autonomous open-ended inquiry with fixed weights and the economics of explicit methods versus further training—with four removable example passages."
status: draft
source_notes:
  - kb/sources/big-world-hypothesis.ingest.md
  - kb/sources/sutton-javed-why-ai-models-stop-learning.ingest.md
  - kb/sources/sutton-the-bitter-lesson-original-essay.ingest.md
  - kb/theory/abstraction-can-remove-prerequisites-for-the-next-advance.md
  - kb/theory/dividing-prerequisites-across-specialists-is-not-reducing-them.md
  - kb/theory/keeping-only-a-correct-verdict-can-erase-settled-findings.md
  - kb/theory/questions/can-a-fixed-model-create-and-use-concepts-stated-outside-its-weights.md
  - kb/theory/questions/can-an-llm-recognize-a-useful-new-concept.md
  - kb/theory/compounding-is-tested-in-later-improvement-not-by-the-accepting-metric.md
  - kb/theory/reflective-method-revision-does-not-compound-by-construction.md
  - kb/theory/a-proposal-selection-loop-requires-search-evaluation-and-retention.md
  - kb/theory/learning-inside-a-fixed-decomposition-inherits-its-mistakes.md
  - kb/theory/open-ended-improvement-allocates-search-before-evaluation.md
  - kb/theory/methodological-and-computational-closure-track-different-changes.md
  - kb/theory/questions/what-gaps-remain-in-our-learning-loop.md
  - kb/theory/the-bitter-lesson-selects-production-methods-not-representational.md
  - kb/theory/a-bootstrap-fits-the-bitter-lesson-only-if-learning-outgrows-it.md
  - kb/theory/one-case-for-continued-weight-updates-rests-on-the-recurring-cost-of.md
  - kb/theory/cheap-programs-can-leave-no-range-of-uses-where-training-is-cheapest.md
  - kb/theory/learning-in-several-forms-may-stay-competitive-as-compute-grows.md
  - kb/reference/case-studies/who-reconsidered-the-two-concept-formation-notes.md
byline: "Workshop proposal by Neon, under Zbigniew Lukasiak’s direction"
---

# The Commonplace research program

> **Draft for discussion.** Everything may change. We welcome [questions and criticism](https://github.com/zby/commonplace/discussions).

Suppose we never trained another language model. Could AI agents keep getting better at doing research?

[Commonplace](https://zby.github.io/commonplace/) is a research program on how people and AI agents can organize intellectual work that exceeds their individual capacities, and the wiki and software we use to conduct it. Our practical aim does not depend on any single theoretical bet: we want more useful knowledge, with better reasons to trust it, for the human judgment we spend.

People and AI agents both work as researchers here. The program tests two independent conjectures:

- **Autonomous inquiry.** Agents using a fixed language model could develop and criticize theories about their own research methods, and use those theories to direct further investigations. People could still supply purposes, problems and objections without having to design each new investigation when earlier methods fall short.
- **Economics.** As starting models improve, revising shared explanations and programs may contribute more to research progress than further model training, even when both routes are available.

These bets answer different questions. The first asks who can direct inquiry. The second asks where it pays to retain what was discovered. People could still direct a laboratory that gains most of its progress from shared notes and programs. Conversely, an autonomous team of agents might gain more from updating its weights.

## How can researchers build on one another’s discoveries?

To see how research could continue without weight updates, look at what one investigation can pass to the next. Working out a sharp distinction or verifying a result can consume an entire session. If a successor inherits the distinction, a checked finding and the conditions under which it holds, it can use that result as a premise without repeating the original search ([removing prerequisites through abstraction](../../theory/abstraction-can-remove-prerequisites-for-the-next-advance.md)). If each successor must reconstruct every earlier argument from scratch, splitting work across sessions only distributes the same effort instead of reducing it ([dividing work across specialists](../../theory/dividing-prerequisites-across-specialists-is-not-reducing-them.md)).

Research software carries part of that accumulated knowledge. Once a theory identifies an exact consequence to check, a program can apply that consequence to new evidence without redoing the reasoning each time. Yet keeping only a final verdict or summary count can [erase which assumptions mattered](../../theory/keeping-only-a-correct-verdict-can-erase-settled-findings.md), making the result harder to audit or overturn later. Whether a successor can extend a result depends on what survives alongside the answer.

Passing a compact summary between fresh sessions explains how an investigation can continue beyond a single context window. It does not explain whether fixed-model agents can [originate useful concepts](../../theory/questions/can-a-fixed-model-create-and-use-concepts-stated-outside-its-weights.md) and [recognize when a stored distinction matters next](../../theory/questions/can-an-llm-recognize-a-useful-new-concept.md). Khurram Javed and Richard Sutton argue that in a world far more complex than any agent, an agent must [keep adapting](../../sources/big-world-hypothesis.ingest.md) rather than rely on one permanent approximation. In their discussion of concept formation, we read them as arguing further that continuing to form new concepts and abstractions requires [updating the model’s weights](../../sources/sutton-javed-why-ai-models-stop-learning.ingest.md#quotes), even though context can change the model’s state. Commonplace tests how far explicit distinctions, checked findings and programs can carry inquiry while the weights stay fixed.

Consider a concrete case from a recent study. A choir needs a studio for two rehearsals. The room is free at both times, but on Friday it has eleven stools and the choir needs twelve. Asked whether the studio is available, one agent wrote a checklist that answered no. Suppose we meant free to book. Compare two responses: “Yes, it’s free. Bring another stool on Friday” and “No, it’s unavailable.” Both notice the missing stool. Only the second lets the shortage change the requested verdict.

That distinction turns directly into a test. Start with a free room and twelve stools, then change one fact at a time. Remove one stool: the booking verdict should stay the same. Put it back and give Friday’s slot to another choir: now the verdict should change. If we instead ask about both bookings and seating, either change should move the answer. In our study of tasks built this way, we specified the intended decisions in advance, had models apply generated checklists to the varied cases, and used a [scoring program](../../../scripts/score_scope_cue_study.py) to check which single-fact changes affected the recorded answers and whether they should have. A successor can run that software on new rules without rebuilding the test cases. Saving only a single pass count would hide whether a failing rule counted an irrelevant shortage or ignored a real booking conflict.

## Can agents improve their own research methods?

Accumulating findings about a subject is different from improving the capacity to make findings. Every research method rests on claims about what its evidence establishes and which differences matter. When researchers explain why a method worked or failed, that explanation can itself be criticized. If the criticism changes which evidence a later team gathers, how it tests a claim or when it abandons a procedure, the team has changed how it investigates.

Why think fixed-model agents could do both jobs? Because criticizing a subject claim and criticizing a method draw on related abilities. Agents that can construct counterexamples to a claim about their subject can also look for counterexamples to the methodological claims embedded in their procedures. The hard step is not checking a suspect assumption once someone names it. It is noticing which assumption deserves scrutiny when the current method reports success. A checklist, benchmark or search can answer the assigned question accurately while leaving the motivating problem unresolved.

The analogy between testing a claim and revising a method has a limit. One counterexample can expose a faulty assumption today. Whether the replacement method helps later teams reach better answers at an acceptable cost can become clear only in subsequent work. Passing the check that prompted a revision is weak evidence about [whether the change pays off next time](../../theory/compounding-is-tested-in-later-improvement-not-by-the-accepting-metric.md), because [method revisions do not compound automatically](../../theory/reflective-method-revision-does-not-compound-by-construction.md).

Return to the studio for a hypothetical illustration. Grant that everyone agrees *available* means free to book and that the booking checklist passes every test case. Now imagine the choir director is deciding whether to send the choir to the studio on Friday. An agent can turn the team’s single-fact test around: keep the booking fixed, remove one stool and ask whether that changes the director’s decision. If it does, the booking check is still accurate—and still insufficient for the decision it was built to support. That turn is imagined here rather than observed in our study; the test score measured agreement with our booking key and could not tell the team whether it had asked the right question.

## Who directs the next investigation?

Commonplace currently combines human direction with agent work. Agents can propose candidate rules, evaluate them against a fixed test and keep the winners ([search, evaluation and retention](../../theory/a-proposal-selection-loop-requires-search-evaluation-and-retention.md)). Automating that bounded loop still leaves the decisive choices with its designers ([limits of a fixed decomposition](../../theory/learning-inside-a-fixed-decomposition-inherits-its-mistakes.md)): recognizing when a line of work has missed the point, deciding that a mismatch warrants a new investigation, and choosing which change to put into practice.

Commonplace’s own revision history illustrates the gap between invited criticism and self-directed redirection. In one [recorded episode](../../reference/case-studies/who-reconsidered-the-two-concept-formation-notes.md), model reviewers helped us make 21 local repairs across two drafts about concept formation—tightening promises and qualifying edge cases—before the human operator stepped back to ask what the first draft needed to establish. Separating three tangled questions changed which claims we had to defend at all. The human operator commissioned a pilot. Two agents in fresh sessions of the same model were asked to reconsider both original drafts. Both questioned whether the second draft argued against a conclusion its source actually drew; neither identified the conflict between the two drafts specified in the pilot’s scoring criteria. Two readings establish neither a failure rate nor human indispensability. The agents didn’t select the pair or initiate the review. The record does not show an agent interrupting local repairs on its own.

Closing the learning loop is defined by which decisions transfer from people to computation ([computational closure](../../theory/methodological-and-computational-closure-track-different-changes.md); [remaining gaps in our loop](../../theory/questions/what-gaps-remain-in-our-learning-loop.md)). People can keep supplying purposes, problems and objections; asking a person what decision they need to make is compatible with autonomy. Depending on a person to notice every mismatch is not. Autonomous inquiry would require agents to [allocate search before decisive evidence exists](../../theory/open-ended-improvement-allocates-search-before-evaluation.md), originate worthwhile questions, invent and test alternative methods, reject bad changes, retain useful ones and reconsider their own criteria as problems change.

That requirement connects directly to Richard Sutton’s [*The Bitter Lesson*](../../sources/sutton-the-bitter-lesson-original-essay.ingest.md), which argues that general methods—search and learning—outlast hand-built domain knowledge because they keep exploiting additional computation ([a lesson about production methods](../../theory/the-bitter-lesson-selects-production-methods-not-representational.md)). The question here is whether more computation can help agents search for flawed assumptions and judge proposed method changes on their own ([outgrowing a hand-crafted bootstrap](../../theory/a-bootstrap-fits-the-bitter-lesson-only-if-learning-outgrows-it.md)), or whether it merely produces a longer list of candidates for people to sort through. We have not yet demonstrated autonomous open-ended inquiry.

## Where would further learning pay?

Even if fixed-model agents can sustain inquiry, a separate question arises whenever model training is also available: where does it pay to retain what a team discovers?

Start by giving training a genuine success. Suppose a research team uncovers a recurring failure mode and writes explicit guidance to guard against it. Later, a model developer uses those findings to improve training so the next model handles the problem unaided. Once fresh tests confirm the advice no longer helps, the team should retire the instruction—yet keep the test that established when it stopped helping. Both routes can contribute to a single improvement.

The economic case for investigating explicit methods is timing and localization. When a consequential research decision recurs at a recognizable step—such as turning notes into a checklist or deciding which cases to exclude—a team can place guidance at that step, test a revision immediately and revise it again as understanding changes, before retraining would repay its upfront cost. That advantage holds only if new problems keep arriving, the starting model is strong enough to apply written guidance reliably, and the recurring cost of finding, applying, checking and maintaining the explicit procedures stays below the benefit ([recurring cost of retained experience](../../theory/one-case-for-continued-weight-updates-rests-on-the-recurring-cost-of.md)).

Keep exact procedures separate from research judgment. For the part of a method that can be stated as an exact procedure—such as checking recorded judgments against a pre-specified key—a program may run more cheaply than a model once written and verified. As agents get cheaper and more reliable at writing and checking programs, [the range of uses where training is cheapest for that exact step can vanish](../../theory/cheap-programs-can-leave-no-range-of-uses-where-training-is-cheapest.md).

Research judgment is the stronger case for training. Updating weights could improve judgment across many unfamiliar problems, including catching a mistake before any recorded procedure runs—for example, when a team silently narrows a question before collecting evidence. Frequent turnover of specific tests can also increase the value of a general ability to criticize tests. Neither route’s dominance follows from the other’s possibility; explicit methods and training may remain [complementary as computation grows](../../theory/learning-in-several-forms-may-stay-competitive-as-compute-grows.md).

The studio study illustrates how both routes interact. At the recognizable step where a model turned task notes into a checklist, we could add one sentence instructing it to use only the checks relevant to the requested assessment and measure the effect with the same single-fact test, without waiting for a new model. Now suppose we publish the study and a model developer uses those contrasts to improve training. On fresh tasks—not just remembered studio scenarios—the next model handles both single-property and combined requests accurately with or without the extra sentence. We would drop the sentence and keep the test that told us when to retire it. Explicit investigation can precede and inform a training fix, though our study compared instructions rather than the costs of training and explicit upkeep.

## What would change our minds?

Both conjectures admit evidence that would count against them.

- **Autonomy.** Across changing investigations, do agents identify important limits in their own methods without being told where to look? If agents repeatedly improve within fixed bounds while people keep originating the decisive reframings, that counts against the autonomy bet. Separately, ask whether autonomous method changes improve later work; a team that redirects itself without human prompting can still waste effort.
- **Economics.** Start three teams from the same model, starting library and tools, all with scratch space and matched budgets of computation, time and human help. One can retain new methods in both model weights and shared notes or programs; one can revise shared methods while keeping the model fixed; the third can train its model while keeping its starting library and tools fixed. Let each team redeploy whatever resources it saves, and compare conclusions that withstand independent scrutiny and help further work—not the count of stored items. Our stronger prediction is that as starting models improve, losing the ability to revise shared notes and programs will hurt more than losing further weight training. If losing training hurts more as starting models improve, the economic prediction fails.

Whatever those comparisons decide, the practical objective remains: more useful knowledge, with better reasons to trust it, for the human judgment we spend. And the central question stays open: **When our present methods have answered every question we thought to ask, who will discover what we missed?**
