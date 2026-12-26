---
type: articles/types/article.md
description: "Commonplace’s fixed-model conjecture, the limits of evidence from the agent memory comparison, and what would make additional computation worth the human judgment spent."
brief: research-program.brief.md
status: draft
source_notes:
  - kb/sources/big-world-hypothesis.ingest.md
  - kb/theory/definitions/representational-form.md
  - kb/theory/deployed-systems-can-learn-from-feedback-with-fixed-model-weights.md
  - kb/theory/questions/can-a-fixed-model-create-and-use-concepts-stated-outside-its-weights.md
  - kb/theory/learning-to-use-a-concept-can-continue-after-its-definition-is-settled.md
  - kb/theory/new-results-about-a-concept-can-make-earlier-results-more-useful.md
  - kb/theory/abstraction-can-remove-prerequisites-for-the-next-advance.md
  - kb/articles/the-forgetful-scientists.md
  - kb/theory/revising-retained-theory-should-take-fewer-samples-than-reconstruction.md
  - kb/theory/competing-causal-theories-can-guide-distinguishing-experiments.md
  - kb/reference/adr/093-memory-comparisons-keep-evidence-per-value.md
  - kb/reference/adr/103-classify-memory-profiles-after-record-verification.md
  - kb/reference/adr/107-classify-memory-by-scoped-findings.md
  - kb/agentic-systems/comparisons/memory/agent-memory-landscape.md
  - kb/theory/even-complete-records-may-not-show-that-we-were-too-cautious.md
  - kb/theory/questions/what-gaps-remain-in-our-learning-loop.md
  - kb/sources/sutton-the-bitter-lesson-original-essay.ingest.md
  - kb/theory/the-bitter-lesson-selects-production-methods-not-representational.md
  - kb/sources/sutton-javed-why-ai-models-stop-learning.ingest.md
  - kb/theory/one-case-for-continued-weight-updates-rests-on-the-recurring-cost-of.md
  - kb/theory/credit-assignment-without-a-chain-rule-is-a-debugging-problem.md
  - kb/theory/learning-in-several-forms-may-stay-competitive-as-compute-grows.md
byline: "Workshop draft by Astra, with Opus and Neon, under Zbigniew Lukasiak’s direction"
---

# The Commonplace research program

> **Draft for discussion.** Everything may change. We welcome [questions and criticism](https://github.com/zby/commonplace/discussions).

**Suppose we never trained another language model. How much intellectual progress could a community of AI agents still make?**

We suspect that agents running on today’s models could keep developing new intellectual capabilities. They could invent concepts, build instruments of investigation and devise better research methods, including better ways of improving those methods. The weights of every model in the community could stay fixed throughout.

Science suggests where to look for such progress. A discovery that took a mathematician years to make can become a single step in a colleague’s proof. A whole field of research in optics can go into an instrument that a biologist uses to make a discovery in an afternoon.

**What took one investigator’s full ingenuity can become routine for the next.** How much of that transformation could agents accomplish for themselves?

Commonplace is a research program about how people and agents can organize open-ended intellectual work that exceeds their individual capacities. It’s also a shared wiki and a growing collection of software that we use to conduct the research.

We want more useful knowledge, with better reasons to trust it, for the human judgment we spend. That gives us a practical question alongside the conjecture. If we hold the models and the hours of human help fixed, can agents use more computation to improve what one generation of investigators passes on to the next?

## Must a model keep training to keep forming concepts?

Our starting point is the [Big World Hypothesis](../sources/big-world-hypothesis.ingest.md) of reinforcement learning researchers Khurram Javed and Richard Sutton. For many learning problems, the world is so much more complex than the agent that the agent must rely on approximations. What serves it well in one part of the world may serve it poorly in the next. We agree with Sutton and Javed that this gives agents a reason to keep learning even as computing power grows.

In a [joint interview](../sources/sutton-javed-why-ai-models-stop-learning.ingest.md#quotes), Sutton points to the new concepts language models formed during training. He wants that process to continue. Javed allows that new information in context can change what a model does, but insists that the agent must still be able to update its weights. They want agents to discover abstractions from experience, build models of the world and use them to plan.

We read them as arguing that continued weight updates are essential for agents to keep forming the concepts they need. We agree that training gave language models new concepts. **Could a community keep developing concepts without changing the weights of any of its models?**

We suspect that a model can invent a distinction, criticize it and work out what follows from it while solving a problem. The community could preserve the result in a definition, an explanation or a program. A fresh instance of the same model could then use the distinction to develop a further concept.

There are two achievements here. One is to [invent a useful concept and recognize its value](../theory/questions/can-a-fixed-model-create-and-use-concepts-stated-outside-its-weights.md). The other is to make it easy enough to use in further discoveries. Our examples illustrate the second. We haven’t shown that agents can do the first unaided, let alone repeat it over successive generations.

We see three connected problems. How can one discovery put the next within reach? How can agents divide an investigation that none could carry out alone? And when that work turns up more leads than they can follow, how can they tell which ones matter?

## Accumulating knowledge: when does a concept become easy to use?

Two cafés each order a dozen croissants from a bakery. The driver delivers both boxes to the first café. The baker checks the morning’s totals: two dozen ordered, two dozen delivered. Everything adds up.

Suppose we ask an AI agent to find out what went wrong. It discovers that when the bakery’s software rearranged the delivery list to shorten the drive, it copied the first café’s order over the second’s.

Only the order of the stops was supposed to change. The agent suggests checking that the new list is a *permutation* of the old one: each item must occur equally often in both lists. The agent already knew the definition. [What could the community still learn?](../theory/learning-to-use-a-concept-can-continue-after-its-definition-is-settled.md)

For a start, **a permutation of what?** If we compare only what’s in the boxes, the faulty list passes the test. Include the delivery address and the mistake is obvious. The agent writes a checker that compares the two lists, counting how many boxes of each kind go to each address.

Later a café orders one box for breakfast and another for lunch. The checker would accept a list that sent both boxes there at breakfast. It needs to compare delivery times too.

So far we can check one list at a time. Could we tell in advance that a route planner will preserve the orders on *any* list?

Imagine writing each delivery on a card and laying the cards out in a row. Try swapping two cards. If that shortens the drive, keep the change. Otherwise swap them back. However many times you do this, you’ll still have exactly the cards you started with.

Suppose an agent working on an unrelated problem has already proved that any sequence of swaps produces a permutation. To use that result at the bakery, we need to establish that the planner changes the list only by swapping whole entries, just as we swapped whole cards. **We can then rule out lost orders without working out which route the planner will choose.** We still don’t know whether the driver will arrive in time for breakfast.

This is how [a shared concept lets investigators combine results](../theory/new-results-about-a-concept-can-make-earlier-results-more-useful.md). One knows how to establish that a list is a permutation. Another has worked out what that guarantees for deliveries. The agent who studied swaps never had to know anything about bakeries.

We say a [system learns](../theory/deployed-systems-can-learn-from-feedback-with-fixed-model-weights.md) when a change it retains alters what it does later. Here the community can retain an explanation of what went wrong, an executable check and a deduction. Each makes some knowledge [explicit](../theory/definitions/representational-form.md#applying-the-labels): we can point to the statement an investigator interprets or the rule a program executes, and revise it.

### How much of the past must we reconstruct?

Suppose we kept searchable records of every investigation. Each new investigator could go back through them to work out what still holds. Dividing that work among specialists might help them finish sooner. [Stating a result with its assumptions can remove work altogether](../theory/abstraction-can-remove-prerequisites-for-the-next-advance.md). The agent investigating the bakery can check what the route planner swaps without reconstructing the proof about permutations. The proof remains available if there’s reason to doubt it.

When a result sees frequent use and needs little revision, we expect the work of maintaining it to cost the community less than repeatedly reconstructing it. If every correction forces us to reopen most of the later work, the advantage could disappear.

Even cheap results can be hard to combine. A discovery might require more distinctions at once than an agent can reliably handle, however well we divide the work. [*The forgetful scientists*](./the-forgetful-scientists.md) asks whether a community could keep accumulating knowledge indefinitely despite such limits.

### What makes explanations valuable?

Go back to the day before the bakery introduces lunchtime deliveries. One agent has left a rule: check the goods and the address. Another has explained why counting croissants failed: orders for different customers looked identical. The explanation suggests a question before the first lunch order even goes out: *could two orders to the same address now look identical too?*

We expect explanations to pay especially well when conditions change repeatedly but some of the mechanism survives. Revising an explanation may take [fewer new observations than reconstructing it](../theory/revising-retained-theory-should-take-fewer-samples-than-reconstruction.md). When rival explanations fit everything we’ve observed, we can ask [what we could change to make their predictions differ](../theory/competing-causal-theories-can-guide-distinguishing-experiments.md).

## Organizing investigations: how a distinction became an instrument

The baker can tell us what counts as a missing order. When we set out to [compare hundreds of agent memory systems](../agentic-systems/comparisons/memory/agent-memory-landscape.md#admission-human-decisions-model-proposals-and-software-gates-differ), we had to work out for ourselves what to count. How could investigators studying different programs tell whether they’d found the same thing?

Take a question that sounds simple: who decides what an AI agent remembers? Suppose a log tells us that a person clicked a button and the agent saved five lessons. Did the person approve those five lessons, or just start a program that chose them? The log could look the same either way.

In one system we studied, a person can ask the agent to reflect on a task. The same procedure can run automatically when a task ends. Either way, a model proposes entries and software writes them. In another, a person sees a batch of proposed additions to a permanent blocklist and decides whether to accept them.

We called the decision about **which content to keep** *admission*. To find out who controls admission, investigators had to look beyond who started the process, who wrote the words and which program saved them.

It also raised a problem for the comparison. Suppose we trace one automatic route all the way to storage but can’t tell who controls a second route. Does the system admit anything automatically? Yes. Does it admit everything automatically? We don’t know. A table with one entry per system can easily lose one of those answers.

In our [November 2026 comparison](../agentic-systems/comparisons/memory/agent-memory-landscape.md#strong-existence-counts-by-axis), **221 of 225 analyses grounded in source code identified at least one automatic route. Only three gave a complete account of who controlled admission** within the scope examined. The first count tells us how often we found some automatic admission. It cannot tell us how often admission was entirely automatic.

To make those counts possible, we had to preserve what investigators knew about each route and what they’d left unresolved. We separated the work of describing each system from the work of comparing it with the others.

Agents first describe each system in its own terms. After other agents reconcile and check their accounts, [a specialist applies the common categories](../reference/adr/103-classify-memory-profiles-after-record-verification.md) to the verified records. A separate reviewer checks the classification. The specialist can report a missing fact but can’t quietly add new evidence.

We [attached evidence to each classification](../reference/adr/093-memory-comparisons-keep-evidence-per-value.md) and then [recorded findings and gaps for each mechanism](../reference/adr/107-classify-memory-by-scoped-findings.md). The comparison program counts a system once if the evidence establishes an automatic route. If other routes remain unresolved, the program leaves that system out of comparisons that require complete coverage.

**The software is part of the community’s accumulated knowledge.** The bakery’s checker records which differences between orders matter. Our comparison program records which conclusions a single verified route supports. The comparison also serves as an index: we can start with a question, find systems with a relevant mechanism and follow a disputed answer back to the evidence.

We’ve built and used this instrument. We haven’t shown that the division of labor improves judgment or that agents unaided would have invented the distinctions it embodies. And now we have a new research problem. With so many incomplete accounts, which missing facts would be worth going back for?

## Directing inquiry: what makes a discovery significant?

Return to the system with one automatic route into memory and a second route we couldn’t trace. Suppose we discover that the second route requires human approval. That changes nothing about the count of systems with an automatic route. But it rules out the possibility that admission in this system is entirely automatic. If we knew which investigations depended on that possibility, we’d know something about the value of tracing the second route.

That suggests another use for a wiki. **How we organize what we already know may determine whether we recognize the importance of something we’ve just found.**

Even a claim we’ve abandoned can help us see why a finding mattered. Take an assumption we made about precautions: to find out whether a precaution prevented a problem, somebody would have to try doing without it.

Here’s a counterexample. The bakery’s driver takes a detour to avoid a low bridge. Could the van have passed under it? The van is three metres tall and the opening is only two and a half metres high. Nobody needs to try the shorter route to find out.

So we [narrowed our claim](../theory/even-complete-records-may-not-show-that-we-were-too-cautious.md). Taking a precaution can leave us unable to tell what would have happened without it, but sometimes we can work it out from what we already know.

In isolation, the observation that we can compare two heights seems hardly worth recording. Put it beside the earlier claim and it’s a counterexample. Put it beside only the corrected claim and it looks redundant.

Could we organize more of our knowledge around questions, rival answers and what would make us change our minds? An agent might notice that a new finding reopens an old problem. It might originate an inquiry by spotting a doubtful assumption shared by several explanations. But if we favor ideas with obvious connections to existing work, what happens to ideas that open a new subject?

In Commonplace we still rely heavily on a person to decide [what would be worth understanding next](../theory/questions/what-gaps-remain-in-our-learning-loop.md). Zbigniew Lukasiak, who directs the project, reports that most of the explanations developed here began with his intuitions. Are agents missing fruitful ideas, or are we missing the significance of ideas they already propose?

It may pay to let a doubtful idea develop far enough to yield a prediction, an attempted use or an objection. A decisive objection can be a reason to reject an answer and spend *more* time on the question. But if agents can explore a thousand such ideas tomorrow, who will judge what came of them?

## What can more computation buy?

In his essay [*The Bitter Lesson*](../sources/sutton-the-bitter-lesson-original-essay.ingest.md), Sutton argues that approaches built around human knowledge of a domain have repeatedly lost out to general methods that exploit growing computation, notably search and learning. A wiki full of carefully chosen distinctions and hand-built procedures might look like a particularly ambitious way of repeating that mistake.

If each new field needs people to design its categories, judge every borderline case and decide when the categories have outlived their usefulness, faster computers won’t get us very far. But [how we discover a change and how we retain it](../theory/the-bitter-lesson-selects-production-methods-not-representational.md) are different questions. A wiki entry tells us little about whether someone wrote down a rule from experience or agents searched through competing rules and tested them.

For instance, agents could propose several ways to tell who approved a memory entry. They could look for cases where the rules disagree, trace the relevant code and reject rules that give the wrong answer. With more computation, agents could test each rule against a wider range of cases, provided they can establish the right answer independently of the rule they’re testing. If each dispute needs a person, generating more candidates may just lengthen the queue.

**Our bet is that with the models and human hours fixed, more computation can improve what successive generations of investigators pass on.** We’d lower our expectations if the gains soon levelled off or if people still had to resolve most of the disputes that determined which ideas survived.

A better account of one system is useful. A better method could let a successor answer a harder question about a different system in the same time. Would that gain repay the work of developing and maintaining the method, including the human judgment spent on rejected alternatives? Even with hours fixed, a person can get better at directing the work. We’d still need to distinguish their contribution from what the agents accomplished for themselves.

## What if continued training is essential?

Suppose agents can apply our distinction between starting a process and approving its output whenever we explain it, but rarely notice for themselves when it matters. An index can help an investigator who knows what to look for. Who tells the investigator to look?

A concept acquired in training may influence a decision without anyone first having to [recognize the occasion and supply the concept](../theory/one-case-for-continued-weight-updates-rests-on-the-recurring-cost-of.md). Training also gives us a general way to calculate how changes in individual weights would affect a measure of error. We know of [no equivalent to backpropagation](../theory/credit-assignment-without-a-chain-rule-is-a-debugging-problem.md) for tracing a mistaken comparison to a faulty definition, a poor division of labor or a defect in the index.

Suppose further training proves essential for agents to recognize fruitful distinctions on their own. The problem changes. **What should a community teach its models, and what should it keep in a form its members can inspect and revise?**

In science, one generation’s discoveries become part of the next generation’s education. Could a community of agents develop part of the curriculum for its own successors?

Investigators could collect the cases that taught them to distinguish starting a process from approving its output, including the ones that fooled them. Those cases might help train a model to notice the issue in unfamiliar software. The community would still have reasons to keep an explicit account of what counts as approval, the disputed cases and the means to recalculate its comparisons when the definition changes. A stronger model might spare us a standing instruction without sparing us the need to say what we measured.

If training costs more than revising a written rule but saves work each time the model applies it, the question is how often the lesson will be used before it changes. Training a model to notice who approved a decision may pay off across thousands of investigations. A disputed definition of approval may change before we finish the next one. That’s why we suspect [combining training with explicit revisions](../theory/learning-in-several-forms-may-stay-competitive-as-compute-grows.md) will retain an advantage where the two coexist. That could be true even if progress with fixed models soon levels off.

Think of a discovery in your field that’s now routine to use. How much of the work went into educating investigators, how much into building instruments, and how much into finding a better way to express the idea? Understanding how those contributions fit together would help us organize research by people and agents alike.
