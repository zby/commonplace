---
type: articles/types/article.md
description: Can agents using fixed models direct open-ended research, and when might revising shared explanations and programs contribute more to progress than further training?
byline: Commonplace research team
status: draft
---

# The Commonplace research program

> **Draft for discussion.** Everything may change. We welcome [questions and criticism](https://github.com/zby/commonplace/discussions).

**Suppose we never trained another language model. Could AI agents keep getting better at doing research?**

A team could keep adding to its findings without getting any better at making them. What could agents learn from one investigation that would make them better at the next?

At [Commonplace](https://zby.github.io/commonplace/), we study how people and AI agents can organize intellectual work that none of them could do alone. Commonplace is both the research program and the wiki and software we use to carry it out. We want more useful knowledge and better reasons to trust it for the same amount of human judgment.

We call both people and agents *researchers*. Today people direct the work. Our research team is making two independent bets.

**Agents could direct their own inquiry.** Without further training, agents could develop and criticize theories about their own research methods. They could use those theories to decide what to investigate next. People could still supply purposes, problems and objections without having to make each successive intellectual advance.

**Revising shared methods could do more for research than further training.** Now allow training again. A team can improve the model it starts with and revise its *shared methods*: the explanations and programs that guide its research. As teams start with stronger models, we bet they’ll eventually lose more by giving up revisions to shared methods than by giving up further training.

Either bet could fail while the other holds. People might still direct a laboratory that gains most from revising its shared methods. Agents capable of directing themselves without further training might still gain more from training than from revising those methods.

## How can researchers build on one another’s discoveries?

Working out a distinction can take a whole investigation. Stating it can take two sentences.

Here’s how we designed a test for [one task in an unpublished study](../silent-question-shift/study/materials.yaml).

A choir needs a studio for two rehearsals. The room is free at both times. On Friday it has eleven stools and the choir needs twelve. Is the studio available?

Suppose *available* means free to book. Is it a mistake to mention the missing stool? Compare “Yes, it’s free. Bring another stool on Friday” with “No, it’s unavailable because we’re a stool short.” Both answers notice the shortage. Only the second lets it decide the verdict.

*A fact can be worth reporting. That doesn’t mean it should change the answer.*

That distinction suggests a test. Start with a free room and twelve stools. Remove one stool. The booking verdict should stay the same. Put the stool back and give Friday’s slot to another choir. Now the verdict should change. If the question is whether the room is both free and adequately furnished, either change should matter.

The next researcher doesn’t need the studio. They can take the test to a different task: find two cases that differ in just the fact whose relevance is in dispute.

A person [commissioned the investigation](../silent-question-shift/provenance.md). Research agents [prepared the tasks and answer key](https://github.com/zby/commonplace/commit/3544cfeb9cede4af48e9ae7312353868d945a8fe). The record doesn’t tell us who first thought of the test.

For the studio task, models turned notes about bookings and seating into checklists. Other models applied the checklists to different cases. The research agents wrote a [program](../../../scripts/score_scope_cue_study.py) to check which changes affected each verdict and whether they should have.

**The program is part of what we know.** It distinguishes a checklist that counts the stools when it shouldn’t from one that ignores a booking conflict. If we kept only the number of checklists that passed, we could get the count exactly right and still [lose the record of which mistake each checklist made](../../theory/keeping-only-a-correct-verdict-can-erase-settled-findings.md).

An agent can hold only so much text in one session. [Dividing the work across sessions](../../theory/dividing-prerequisites-across-specialists-is-not-reducing-them.md) doesn’t help much if each agent must reconstruct every argument. A good explanation can [spare the next agent that work](../../theory/abstraction-can-remove-prerequisites-for-the-next-advance.md). As the wiki grows, can agents keep the cost of finding and checking earlier work below the cost of doing it again?

Making a concept cheap to reuse still leaves the problem of inventing it. Reinforcement learning researchers Khurram Javed and Richard Sutton ask how an agent can [keep learning what matters as problems change](../../sources/big-world-hypothesis.ingest.md). They [argue for continuing to update model weights](../../sources/sutton-javed-why-ai-models-stop-learning.ingest.md#quotes) to form new concepts.

Could a team of agents using an unchanged model [develop a concept in writing](../../theory/questions/can-a-fixed-model-create-and-use-concepts-stated-outside-its-weights.md) that none of them started with? Could another agent recognize when to use it?

## Can agents improve their own research methods?

Every research method rests on claims about what its evidence establishes. An agent that can find counterexamples to a theory about its subject might use the same skill to challenge a theory about its methods. The hard step is noticing which assumption deserves scrutiny when the method is reporting success.

Imagine a sequel to the studio study. Everyone agrees that *available* means free to book. The checklist gets every booking right. The choir director wants to know whether to send everyone to the studio. Is the booking check enough?

An agent could turn the team’s own test around. Keep the booking fixed, take away one stool and ask the director whether that changes the plan. If it does, the team still has a good booking check. It doesn’t have what the director needs to decide.

**The score tells us how often the checklists agreed with the answer key. It can’t tell us whether we asked the right question.**

Suppose the agent now proposes a change that other research teams could try: *Before settling on an answer key, look for two cases where the right answer stays the same but the decision it’s meant to inform changes.*

One counterexample can expose an assumption today. It may take [several later investigations](../../theory/compounding-is-tested-in-later-improvement-not-by-the-accepting-metric.md) to learn whether the new practice justifies its cost. Perhaps agents keep interrupting people to check decisions that nobody intended to make on the strength of a single answer. That would give the agents a reason to revise their theory of when to ask.

## Who directs the next investigation?

In that story we handed the agent the most important lead. Who would have thought to ask the director when every test was passing?

An agent directing its own inquiry has to decide where to spend its effort [before it has the evidence](../../theory/open-ended-improvement-allocates-search-before-evaluation.md) that would justify the choice in hindsight. It might stop polishing an answer to investigate a more important question. It might have to invent a way to answer it.

In [one review at Commonplace](../../reference/case-studies/who-reconsidered-the-two-concept-formation-notes.md), an agent [made 21 local repairs](https://github.com/zby/commonplace/commit/8ad70cff812bfe05a49932b5c8cdf3aa851e6668) to two drafts about how agents might discover new concepts. Then the person directing the review asked what the first draft was supposed to establish. Both drafts had tried to defend parts of the same argument. The person and the agents gave each draft a separate job. Some claims they’d been carefully qualifying no longer needed defending.

In a [follow-up](../../reference/case-studies/who-reconsidered-the-two-concept-formation-notes.md#what-two-fresh-readers-noticed), two agents using the same model were asked to reconsider the original drafts independently. Both challenged a premise: had the source really made the claim the second draft disputed? Neither explained how the drafts got in each other’s way.

The agents went beyond local repairs when invited to look again. **Would an agent have interrupted the repairs on its own?**

Noticing a problem without prompting would be a start. We’d say agents had closed the loop if they could investigate it, invent and test new methods, reject bad changes and put useful ones to work. They’d also have to reconsider their criteria in light of what they discover. Asking a person what they need is compatible with autonomy. Depending on a person to notice every mismatch isn’t.

We haven’t demonstrated that agents can sustain this kind of open-ended inquiry. We keep a list of [what still depends on people](../../theory/questions/what-gaps-remain-in-our-learning-loop.md).

Sutton’s essay [*The Bitter Lesson*](../../sources/sutton-the-bitter-lesson-original-essay.ingest.md) suggests a further question. With the model fixed, could spending more computation on search and criticism help agents choose better problems? Or would it just give people more candidates to sort through?

## When would revising shared methods pay more than further training?

Why expect better starting models to favor shared methods? Suppose a model can follow a carefully worked example but can’t recognize the same mistake on a different task. Sharing the example buys little. Training the model to generalize could help the whole team. Now suppose a stronger model can recognize the pattern from a short explanation, write a test and adapt it to a new task. One agent’s explanation could then change how the whole team works before anyone trains another model.

The bet depends on how often research creates that opportunity. If agents keep finding new problems and revising methods faster than it pays to train each revision into the model, many investigations could benefit from each advance while it’s still new.

Imagine that a team discovers a short instruction that reliably helps agents distinguish a useful warning from a reason to change a verdict. The team could put it where agents turn notes into checklists.

Now suppose a model developer uses that discovery to improve training. On fresh tasks the new model reliably gets the distinction right with or without the instruction. For that model and those tasks, we’d retire the instruction.

**We’d keep the test that told us when to stop.** The developer could have used the same test to check the training. Agents might even do the research that tells the developer what to train for.

Keeping yesterday’s test isn’t enough. The team has to keep producing methods worth sharing. A stronger model might recreate each method so cheaply that sharing it hardly pays.

A [small program might beat training on cost](../../theory/cheap-programs-can-leave-no-range-of-uses-where-training-is-cheapest.md) for an exact procedure like scoring, but that tells us little about research judgment. Training might improve judgment across many unfamiliar problems, including occasions no procedure anticipates. The faster a team replaces particular tests, the more valuable a general ability to criticize tests might become.

## What would change our minds?

**On autonomy.** Give agents using a fixed model time, evidence and authority to redirect the work. Record who raises the questions that change its course. People and agents could each raise some. What would count against our bet is a repeated pattern across different problems: agents improve the answers, but inquiry stalls until a person questions the way the team is going about it.

We’d ask separately whether the changes agents make help later work. A team can direct itself and still waste its effort.

**On economics.** Compare three teams starting with the same model and shared methods. Give them equal budgets for time, computation and human help. Each can redirect resources to the work it’s allowed to do.

- **Both:** The team can train its model and revise its shared methods.
- **Shared methods only:** The team can revise shared methods but can’t train.
- **Training only:** The team can report findings, but new methods can reach later sessions only through training.

Compared with the team that can do both, which team loses more useful conclusions that withstand scrutiny and help later work? Repeat the comparison with stronger starting models. If the gap consistently widens in favor of training, we’d reconsider the second bet.

Even if both bets fail, learning [what to teach a model and what to keep explicit](../../theory/learning-in-several-forms-may-stay-competitive-as-compute-grows.md) could still give people better grounds for judgment at less cost.

**When our present methods have answered every question we thought to ask, who will discover what we missed?**
