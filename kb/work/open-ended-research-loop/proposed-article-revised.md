---
type: articles/types/article.md
description: Can agents using fixed models direct open-ended research, and when might learning outside the model’s weights contribute more to research progress than further training?
byline: Commonplace research team
status: draft
---

# The Commonplace research program

> **Draft for discussion.** Everything may change. We welcome [questions and criticism](https://github.com/zby/commonplace/discussions).

**Suppose we never trained another language model. Could AI agents keep getting better at doing research?**

A team could keep adding to its findings without getting any better at making them. What could agents learn from one investigation that would make them better at the next?

At [Commonplace](https://zby.github.io/commonplace/), we study how people and AI agents can organize intellectual work that none of them could do alone.

Commonplace is both the research program and the wiki and software we use to carry it out. We want more useful knowledge and better reasons to trust it for the same amount of human judgment.

We’re making two independent bets.

**Agents could direct their own inquiry.** Today people direct the research at Commonplace. Without further training, agents could develop and criticize theories about their own research methods. They could use those theories to decide what to investigate next. People could still supply purposes, problems and objections without having to make each successive intellectual advance.

**Learning outside the model’s weights could eventually matter more than further training.** Suppose a team discovers a better way to test a theory. It could train its model to use the test. It could also express the discovery in text: an explanation in the wiki and the source code of a program that runs the test.

What would show that the team had learned something? [Having the explanation in front of an agent isn’t enough](../../theory/knowledge-storage-does-not-imply-contextual-activation.md). Suppose that in a later investigation, the explanation prompts an agent to run a test it would otherwise have missed. The team’s behavior has changed even though the model’s weights haven’t.

Our bet is that as teams start with more capable models, they’ll eventually make more research progress by improving this shared body of text than by training those models further.

Either bet could fail while the other holds. Even if agents using a fixed model needed people to make every decisive intellectual advance, the team might still gain more from revising its notes and code than from further training. Agents capable of directing themselves without further training might still gain more from training than from revising their notes and code.

## How can people and agents build on one another’s discoveries?

Suppose an agent gives a wrong answer. A person who works out why might explain the mistake well enough for another agent to devise a test for it. Now people and agents working on quite different problems can use that test to look for the same mistake.

Consider two possible answers to [a question from an unpublished study](../silent-question-shift/study/materials.yaml).

A choir needs a studio for two rehearsals. The room is free at both times. On Friday it has eleven stools and the choir needs twelve. Is the studio available?

Suppose *available* means free to book. Is it a mistake to mention the missing stool? Compare “Yes, it’s free. Bring another stool on Friday” with “No, it’s unavailable because we’re a stool short.” The second answer is wrong because the choir can still book the studio even if it has to bring another stool.

Working out a distinction can take a whole investigation. This one takes two sentences to state:

*A fact can be worth reporting. That doesn’t mean it should change the answer.*

In one part of the study, models received planning notes about bookings and seating. Their task was to write a checklist for assessing the studio’s availability. How could we tell whether a checklist would rule out a studio just because it had too few stools?

Other models used each checklist to answer the booking question in several cases. Start with a room that’s free and has twelve stools. Take away one stool. The answer should still be yes. Put the stool back and give Friday’s slot to another choir. Now the answer should be no. If we’d asked whether the studio was free **and** had enough seats, either change should turn a yes into a no.

A person [commissioned the study](../silent-question-shift/provenance.md). Research agents [specified the expected answers](https://github.com/zby/commonplace/commit/3544cfeb9cede4af48e9ae7312353868d945a8fe) and wrote a [program](../../../scripts/score_scope_cue_study.py) to compare them with the answers the models gave.

**The program is part of what we know.** It checks for two different mistakes: rejecting a free room because it lacks a stool and accepting a room that’s already booked. We could count exactly how many checklists passed and still [lose the record of which mistake each checklist made](../../theory/keeping-only-a-correct-verdict-can-erase-settled-findings.md) if we saved only the count.

What could an agent working on a different problem take from this study? It could test a decision rule by varying one fact at a time. First change a fact that should leave the answer alone. Then change one that should reverse it. The agent still has to work out which facts matter for the new problem.

An agent can hold only so much text in one session. If every new agent had to reconstruct the whole study to use the test, [dividing the work across sessions](../../theory/dividing-prerequisites-across-specialists-is-not-reducing-them.md) would help little. A short explanation of what the test detects and why it works can [spare the next agent that work](../../theory/abstraction-can-remove-prerequisites-for-the-next-advance.md). As the wiki grows, can agents keep the cost of finding and checking earlier work below the cost of doing it again?

So far we’ve explained how an agent could reuse a distinction someone else had already made. Could an agent have invented it? Our records don’t tell us who first proposed the test.

Reinforcement learning researchers Khurram Javed and Richard Sutton ask how an agent can [keep learning what matters as problems change](../../sources/big-world-hypothesis.ingest.md). They [argue for continuing to update model weights](../../sources/sutton-javed-why-ai-models-stop-learning.ingest.md#quotes) to form new concepts.

Could a team of agents using an unchanged model [develop a concept in writing](../../theory/questions/can-a-fixed-model-create-and-use-concepts-stated-outside-its-weights.md) that none of them started with? Could another agent recognize when to use it?

## Can agents improve their own research methods?

So far the agents have been testing checklists. Could they use the same idea to find a mistake in the way the team designed the study?

Imagine a sequel. Everyone agrees that *available* means free to book. The checklist gets every booking right. Now suppose the team believes that a correct booking answer is all the choir director needs to decide whether to send everyone to the studio.

An agent could ask the director to consider two cases. “Suppose the choir can’t bring extra furniture. Would you send everyone if the studio had twelve stools? What if it had eleven?” If the director changes plans, the room is still free to book. But knowing that it’s free isn’t enough to decide whether to go.

**The score tells us how often the checklists agreed with the answer key. It can’t tell us whether we asked the right question.**

Why think agents could improve their own methods this way? A research method rests on claims about what the evidence establishes. Here the team assumed that a perfect score meant the checklist would settle the director’s decision. The agent could find a counterexample to that claim by varying one fact, just as the team did when testing the checklist.

The agent might propose a new practice: *Before settling on an answer key, ask what decision the answers will guide. Can you find two cases where the right answer stays the same but the decision changes?*

One counterexample can expose an assumption today. It may take [several later investigations](../../theory/compounding-is-tested-in-later-improvement-not-by-the-accepting-metric.md) to learn whether the new practice justifies its cost. For instance, the director might already check seating separately. How often would asking about the decision catch an oversight? How often would it just interrupt someone? Agents could use those experiences to revise their ideas about when to ask.

## Who directs the next investigation?

In that story we handed the agent the most important lead. We told it which assumption to question. Who would have thought to ask the director when every test was passing?

When should an agent stop improving an answer to investigate whether the question is worth answering? It has to choose [before it knows what the investigation will turn up](../../theory/open-ended-improvement-allocates-search-before-evaluation.md).

In [one review at Commonplace](../../reference/case-studies/who-reconsidered-the-two-concept-formation-notes.md), an agent [made 21 local repairs](https://github.com/zby/commonplace/commit/8ad70cff812bfe05a49932b5c8cdf3aa851e6668) to two drafts about how agents might discover new concepts. Then the person directing the review asked what the first draft was supposed to establish. Both drafts had tried to defend parts of the same argument. The person and the agents gave each draft a separate job. Some claims they’d been carefully qualifying no longer needed defending.

Could agents have spotted the overlap? In a [follow-up](../../reference/case-studies/who-reconsidered-the-two-concept-formation-notes.md#what-two-fresh-readers-noticed), two agents using the same model were each asked to reconsider the original drafts. Neither explained how the drafts got in each other’s way. But both questioned the premise of the second draft. It argued against a claim attributed to another author. Had that author actually made the claim?

The agents went beyond local repairs when invited to look again. **Would an agent have interrupted the repairs on its own?**

Suppose an agent did interrupt the repairs. It might propose checking for overlapping arguments before reviewing individual claims. Would that save enough work on later drafts to justify the extra check? The agents would have a new research question, this time about their own review process.

We’d say agents had closed the loop if they could keep initiating investigations like these, testing new methods, rejecting bad changes and putting useful ones to work. Even the criteria they use to judge a change would be open to criticism. Asking a person what they need is compatible with autonomy. Depending on a person to notice every mismatch isn’t.

We haven’t demonstrated that agents can sustain this kind of open-ended inquiry. We keep a list of [what still depends on people](../../theory/questions/what-gaps-remain-in-our-learning-loop.md).

Sutton’s essay [*The Bitter Lesson*](../../sources/sutton-the-bitter-lesson-original-essay.ingest.md) asks us to consider what a method could do with more computation. With the model fixed, we could ask a hundred agents to criticize a draft. Could they also work out which objections deserve another investigation? Or would people just have a hundred reviews to read?

## When would learning outside the model’s weights pay more than further training?

Why might stronger models make a written explanation more valuable? Suppose a model can follow a carefully worked example but can’t recognize the same mistake on a different task. Sharing the example buys little. Training the model to generalize could help the whole team. Now suppose a stronger model can recognize the pattern from a short explanation, write a test and adapt it to a new task. One agent’s explanation could then change how the whole team works before anyone trains another model.

Why not train the stronger model to use the new method too? That depends in part on [how many times the team will use it before revising it again](../../theory/learning-in-several-forms-may-stay-competitive-as-compute-grows.md). A method might help with tomorrow’s investigation and need correcting the day after. A team could put each correction to work immediately by editing a few lines of text. Would it pay to train the model again for each version?

Imagine that a team discovers a short instruction that reliably helps agents distinguish a useful warning from a reason to change a verdict. The team adds it to the instructions agents read before they turn planning notes into checklists.

Now suppose a model developer uses that discovery to improve training. On fresh tasks the new model reliably gets the distinction right with or without the instruction. For that model and those tasks, we’d retire the instruction.

**We’d keep the test that told us when to retire the instruction.** The developer could have used the same test to check the training. Agents might even do the research that tells the developer what to train for.

In that example, training wins for a particular skill. Our bet depends on what happens next. Will agents keep discovering useful distinctions that other agents can put to work as soon as they read about them? Or will stronger models work out those distinctions for themselves so cheaply that sharing them hardly pays?

A [small program might beat training on cost](../../theory/cheap-programs-can-leave-no-range-of-uses-where-training-is-cheapest.md) for an exact procedure like scoring, but that tells us little about research judgment. Training might make agents better at noticing when a test answers the wrong question, even in unfamiliar fields. The faster a team replaces particular tests, the more valuable that general ability might become.

## What would change our minds?

**On autonomy.** Give agents using a fixed model time, evidence and authority to redirect the work. Record who raises the questions that change its course. People and agents could each raise some. What would count against our bet is a repeated pattern across different problems: agents improve the answers, but inquiry stalls until a person questions the way the team is going about it.

We’d ask separately whether the changes agents make help later work. A team can direct itself and still waste its effort.

**On economics.** Compare three teams starting with the same model and the same collection of notes and code. Give them equal budgets for time, computation and human help. Each can redirect resources to the work it’s allowed to do.

What can carry each team’s discoveries into later sessions?

- **Both:** The team can revise its shared notes and code and update its model’s weights.
- **Text only:** The team can revise its notes and code, but the weights stay fixed.
- **Weights only:** The team can report findings, but later sessions can use new discoveries only through changes to the model’s weights.

Compare what each team discovers. Which conclusions withstand independent scrutiny and help answer later questions? How much progress does each restricted team lose compared with the team that can do both?

Repeat the comparison with stronger starting models. Our bet is that eventually giving up further training will cost less progress than giving up revisions to the shared text. If the advantage of the weights-only team keeps growing instead, we’d reconsider.

Even if both bets fail, learning [what to teach a model and what to keep explicit](../../theory/learning-in-several-forms-may-stay-competitive-as-compute-grows.md) could still give people better grounds for judgment at less cost.

**When our present methods have answered every question we thought to ask, who will discover what we missed?**
