---
type: articles/types/article.md
description: Can agents using fixed models direct open-ended research, and when might revising shared explanations and programs contribute more to progress than further training?
byline: Commonplace research team
status: draft
---

# The Commonplace research program

> **Draft for discussion.** Everything may change. We welcome [questions and criticism](https://github.com/zby/commonplace/discussions).

**Suppose we never trained another language model. Could AI agents keep getting better at doing research?**

A team could keep adding to its findings without getting any better at making them.

At [Commonplace](https://zby.github.io/commonplace/), we study how people and AI agents can organize intellectual work that none of them could do alone. Commonplace is both the research program and the wiki and software we use to carry it out. We want more useful knowledge and better reasons to trust it for the same amount of human judgment.

We call both people and agents *researchers*. Today people direct the work. Our research team is making two independent bets.

**Agents could direct their own inquiry.** Without further training, agents could develop and criticize theories about their own research methods. They could use those theories to decide what to investigate next. People could still supply purposes, problems and objections without having to make each successive intellectual advance.

**Revising shared methods could do more for research than further training.** Now allow training again. A team can train its model and revise the explanations and programs it shares to guide its research. We call those explanations and programs its *shared methods*. As starting models improve, we bet teams will eventually lose more by giving up revisions to their shared methods than by giving up further training.

Either bet could fail while the other holds. People might still direct a laboratory that gains most from revising its shared methods. Agents capable of directing themselves without further training might still gain more from training than from revising those methods.

## How can researchers build on one another’s discoveries?

A fresh session with an unchanged model has no memory of the previous session unless something carries information across. Each session can hold only so much text. Splitting a long investigation across sessions just distributes the work if every agent has to reconstruct every earlier argument.

An agent can search the Commonplace wiki or follow a link in its instructions. If it finds a checked result together with its limits and the reasons to trust it, it may [start from that finding](../../theory/abstraction-can-remove-prerequisites-for-the-next-advance.md) with room to tackle a new problem. If a premise has changed, checking what still holds could take the whole session. As the wiki grows, can agents keep the cost of finding and checking earlier work below the cost of doing it again?

Working out a distinction can take a whole investigation. Stating it can take two sentences.

*A fact can be worth reporting. That doesn’t mean it should change the answer.*

Here’s a case from [one of our studies](../silent-question-shift/study/README.md#a-studio-can-be-free-and-too-small). A choir needs a studio for two rehearsals. The room is free at both times. On Friday it has eleven stools and the choir needs twelve. Is the studio available?

One model wrote a checklist that would say no. The study’s answer key took *available* to mean *free to book*. Compare “Yes, it’s free. Bring another stool on Friday” with “No, it’s unavailable.” Both answers notice the shortage. Only the second lets it decide the verdict.

That distinction suggests a test. Start with a free room and twelve stools. Remove one stool. The booking verdict should stay the same. Put the stool back and give Friday’s slot to another choir. Now the verdict should change. If the question is whether the room is both free and adequately furnished, either change should matter.

The next researcher can use the same test on a different task: find two cases that differ in just the fact whose relevance is in dispute.

A person [commissioned the investigation](../silent-question-shift/provenance.md). Research agents [prepared twelve tasks and an answer key](https://github.com/zby/commonplace/commit/3544cfeb9cede4af48e9ae7312353868d945a8fe) and [implemented the scoring](https://github.com/zby/commonplace/commit/a3b2538546ec685d5c1e877e71dcb2442255515f). That record doesn’t tell us who first thought of the test.

Three models turned rough notes into rules for judging one property or both. Two other models applied the rules to the cases. A [scoring program](../../../scripts/score_scope_cue_study.py) compared the recorded answers with the decisions specified in advance. It checked which changes affected each verdict and whether they should have.

**The program is part of what we know.** It distinguishes a rule that counts the stools when it shouldn’t from one that ignores a booking conflict. Even a perfectly accurate pass count would [lose information](../../theory/keeping-only-a-correct-verdict-can-erase-settled-findings.md) if the team kept only that number. Which mistake did the rule make?

The code is specific to this study. A researcher could adapt the scoring procedure to another task but would still have to decide which facts should matter.

Making a concept cheap to reuse still leaves the problem of inventing it. Reinforcement learning researchers Khurram Javed and Richard Sutton argue that in [many learning problems](../../sources/big-world-hypothesis.ingest.md), an agent can’t retain everything important at once. One response is to keep learning what matters now. In an interview they [argue for continuing to update model weights](../../sources/sutton-javed-why-ai-models-stop-learning.ingest.md#quotes) to form new concepts.

Could a team of agents using an unchanged model [develop a concept in writing](../../theory/questions/can-a-fixed-model-create-and-use-concepts-stated-outside-its-weights.md) that none of them started with? Could another agent recognize when to use it?

## Can agents improve their own research methods?

A research team can accumulate findings without getting any better at making them. What would let the team improve its ability to discover things?

Every research method rests on claims about what its evidence establishes. An agent that can find counterexamples to a theory about its subject might use the same skill to challenge a theory about its methods. The hard step is noticing which assumption deserves scrutiny when the method is reporting success.

**The score in the studio study tells us how often the rules agreed with the answer key. It can’t tell us whether we asked the right question.**

Imagine a sequel to the studio study. Everyone agrees that *available* means free to book. The checklist gets every booking right. The choir director wants to know whether to send everyone to the studio. Is the booking check enough?

An agent could turn the team’s own test around. Keep the booking fixed, take away one stool and ask the director whether that changes the plan. If it does, the team still has a good booking check. It doesn’t have what the director needs to decide.

Suppose the agent now proposes a change that other research teams could try: *Before settling on an answer key, look for two cases where the right answer stays the same but the decision it’s meant to inform changes.*

One counterexample can expose an assumption today. It may take [several later investigations](../../theory/compounding-is-tested-in-later-improvement-not-by-the-accepting-metric.md) to learn whether the new practice justifies its cost. Perhaps agents keep interrupting people to check decisions that nobody intended to make on the strength of a single answer. That would give the agents a reason to revise their theory of when to ask.

## Who directs the next investigation?

In that story we handed the agent the most important lead. Who would have thought to ask the director when every test was passing?

An agent directing its own inquiry has to decide where to spend its effort [before it has the evidence](../../theory/open-ended-improvement-allocates-search-before-evaluation.md) that would justify the choice in hindsight. It might stop polishing an answer to investigate a more important question. It might have to invent a way to answer it.

In [one review at Commonplace](../../reference/case-studies/who-reconsidered-the-two-concept-formation-notes.md), a person raised the question that redirected the work. An agent [drafted two notes](https://github.com/zby/commonplace/commit/d436752b3a77b09c44edcb3d18862e2da94dcb38) about how agents might discover new concepts. Another agent [applied 21 local repairs](https://github.com/zby/commonplace/commit/8ad70cff812bfe05a49932b5c8cdf3aa851e6668) after automated review and human approval. Then the person directing the review asked what the first draft was supposed to establish.

The first draft mixed a question about search with an argument about which training techniques were necessary. The second repeated part of the search argument. The authors gave each a separate job. The first would explain what a search could find by generating possible answers and checking them. The second could then use that result to show why a limit on a model’s suggestions needn’t limit a search that generates answers in other ways.

Could agents step back like that? The person directing the work [commissioned a follow-up](https://github.com/zby/commonplace/commit/d1c425bd3d626c8fa3afb3abe0f406483922a4ec). Two agents in fresh sessions of the same model were asked to reconsider both original drafts. Both questioned whether the second draft argued against a conclusion its source actually drew. Neither explained how the drafts got in each other’s way. That was what the follow-up was designed to test.

Two readings don’t show that a person was indispensable. The agents were given the drafts and asked for another look. **Would an agent have interrupted the repairs on its own?**

We’d say agents had closed the loop when they could also test their proposed methods, reject bad changes, put useful ones to work and reconsider their own criteria as problems change. Asking a person what they need is compatible with autonomy. Depending on a person to notice every mismatch isn’t.

In his essay [*The Bitter Lesson*](../../sources/sutton-the-bitter-lesson-original-essay.ingest.md), Sutton argues that general methods such as search and learning win in the long run because they can keep exploiting more computation. Could more computation improve the way agents search for problems and judge proposed solutions? Or would it just give people more candidates to sort through?

We haven’t demonstrated that agents can sustain this kind of open-ended inquiry, where each discovery can change both the next question and how the team pursues it. We keep a list of [what still depends on people](../../theory/questions/what-gaps-remain-in-our-learning-loop.md).

## When would revising shared methods pay more than further training?

Why expect better starting models to favor shared methods? Suppose a model can follow a carefully worked example but can’t recognize the same mistake on a different task. Sharing the example buys little. Training the model to generalize could help the whole team. Now suppose a stronger model can recognize the pattern from a short explanation, write a test and adapt it to a new task. One agent’s explanation could then change how the whole team works before anyone trains another model.

The bet depends on how often research creates that opportunity. If agents keep finding new problems and revising methods faster than it pays to train each revision into the model, many investigations could benefit from each advance while it’s still new.

Training could make an instruction obsolete while leaving the test of that instruction valuable. In the studio study, the coordinating agent compared requests to turn notes into rules with and without one extra sentence: “Use the checks that are relevant to the assessment.”

With the extra sentence, [more rules agreed with the intended decisions](../silent-question-shift/study/README.md#what-changed-across-the-twelve-tasks) when the request concerned a single property, like bookings. For requests about both properties, like bookings and seating, the same number passed under either wording. The study compared instructions, not training costs.

Now imagine a model developer uses the finding to improve training. The team tries the next model on fresh tasks. Suppose the model reliably gets them right with or without the sentence. For that model and those tasks, we’d retire the sentence.

**We’d keep the test that told us when to stop.** The developer could have used the same test to check the training. Agents might even do the research that tells the developer what to train for.

Keeping yesterday’s test isn’t enough. The team has to keep producing methods worth sharing, and finding and checking them has to cost less than rediscovering them.

For an exact procedure like scoring recorded decisions, a [small program can be cheaper](../../theory/cheap-programs-can-leave-no-range-of-uses-where-training-is-cheapest.md) to write, check and run than teaching a model to do the job. That comparison doesn’t settle the cost of research judgment.

A stronger model might also recreate each method so cheaply that sharing it hardly pays. And training might improve judgment across many unfamiliar problems, including occasions no procedure anticipates. The faster a team replaces particular tests, the more valuable a general ability to criticize tests might become.

## What would change our minds?

**On autonomy.** Give agents using a fixed model time, evidence and authority to redirect the work. Record who raises the questions that change its course. People and agents could each raise some. What would count against our bet is a repeated pattern across different problems: agents improve the answers, but inquiry stalls until a person questions the way the team is going about it.

We’d ask separately whether the changes agents make help later work. A team can direct itself and still waste its effort.

**On economics.** Compare three teams starting with the same model, notes and tools. Give them the same budgets for time, computation and human help. Let each spend its savings elsewhere.

- **Both:** The team can train its model and revise its shared methods.
- **Shared methods only:** The team can revise shared methods but can’t train.
- **Training only:** The team can train but can’t revise shared methods.

The difficult boundary is what later sessions can read. A report that explains how to detect a mistake is itself a reusable method. All teams could submit results for independent assessment and write temporary tests. For the training-only team, new methods could reach later sessions through training, but not through old reports, saved tests or a person passing on the lesson.

Where a finding can’t be separated from the method, withholding it costs the team both. We couldn’t attribute that whole loss to the method alone.

Which restriction costs more in useful conclusions that withstand scrutiny and help answer subsequent questions? Compare results on common follow-up problems and leave the ranking open where the contributions aren’t comparable. If stronger starting models consistently widen the gap in favor of further training, rather than revisions to shared methods, we’d have reason to reconsider the second bet.

Even if both bets fail, learning [what to teach a model and what to keep explicit](../../theory/learning-in-several-forms-may-stay-competitive-as-compute-grows.md) could still give people better grounds for judgment at less cost.

**When our present methods have answered every question we thought to ask, who will discover what we missed?**
