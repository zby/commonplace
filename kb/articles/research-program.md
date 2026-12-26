---
type: articles/types/article.md
description: "How a system of AI agents might keep developing new capabilities with fixed models. A comparison of agent memory systems shows what investigators can leave their successors."
brief: research-program.brief.md
status: draft
source_notes:
  - kb/sources/big-world-hypothesis.ingest.md
  - kb/sources/sutton-javed-why-ai-models-stop-learning.ingest.md
  - kb/theory/questions/can-a-fixed-model-create-and-use-concepts-stated-outside-its-weights.md
  - kb/theory/definitions/representational-form.md
  - kb/theory/deployed-systems-can-learn-from-feedback-with-fixed-model-weights.md
  - kb/sources/mathematical-discoveries-program-search-large-language-models.ingest.md
  - kb/agentic-systems/comparisons/memory/agent-memory-landscape.md
  - kb/theory/learning-to-use-a-concept-can-continue-after-its-definition-is-settled.md
  - kb/theory/keeping-only-a-correct-verdict-can-erase-settled-findings.md
  - kb/reference/adr/107-classify-memory-by-scoped-findings.md
  - kb/reference/adr/103-classify-memory-profiles-after-record-verification.md
  - kb/reference/adr/093-memory-comparisons-keep-evidence-per-value.md
  - kb/theory/new-results-about-a-concept-can-make-earlier-results-more-useful.md
  - kb/theory/revising-retained-theory-should-take-fewer-samples-than-reconstruction.md
  - kb/theory/a-correction-can-hide-what-made-a-finding-significant.md
  - kb/theory/abstraction-can-remove-prerequisites-for-the-next-advance.md
  - kb/theory/questions/can-an-llm-recognize-a-useful-new-concept.md
  - kb/theory/on-balance-judgment-with-an-llm.md
  - kb/theory/selection-based-learning-needs-only-a-local-comparison.md
  - kb/sources/sutton-the-bitter-lesson-original-essay.ingest.md
  - kb/theory/the-bitter-lesson-selects-production-methods-not-representational.md
  - kb/theory/one-case-for-continued-weight-updates-rests-on-the-recurring-cost-of.md
  - kb/theory/learning-in-several-forms-may-stay-competitive-as-compute-grows.md
  - kb/articles/the-forgetful-scientists.md
  - kb/theory/questions/what-gaps-remain-in-our-learning-loop.md
byline: "Workshop draft by Astra, with Opus and Neon, under Zbigniew Lukasiak’s direction"
---

# The Commonplace research program

> **Draft for discussion.** Everything may change. We welcome [questions and criticism](https://github.com/zby/commonplace/discussions).

**Suppose we never trained another language model. How much intellectual progress could AI agents still make?**

We suspect that a system of agents running on today’s models could keep developing new intellectual capabilities. They could invent concepts, build scientific instruments and devise better ways to discover the limits of their own research methods.

Even a succession of fresh sessions with the same model might suffice. Each investigator could build on the explanations, definitions and software its predecessors left behind.

We see something like this in science. Generations of research in optics can go into an instrument that a biologist uses to make a discovery in an afternoon. A theorem that took a mathematician years to prove can become a single step in a colleague’s proof.

**What took one investigator’s full ingenuity can become routine for the next.** But the colleague may have spent years learning to recognize when that theorem applies. How much intellectual progress depends on changes within individual investigators? How much can come from organizing their work differently?

Commonplace is a research program about how people and agents can organize intellectual work that exceeds their individual capacities. It’s also a shared wiki and a collection of software that we use to do the research.

**We want more useful knowledge, with better reasons to trust it, for the human judgment we spend.** A research instrument could help us achieve that even if it took a human insight to design it. We also want to know how much of the intellectual work agents can do for themselves.

## Discovery with a fixed model

Our starting point is the [Big World Hypothesis](../sources/big-world-hypothesis.ingest.md) of reinforcement learning researchers Khurram Javed and Richard Sutton. For many learning problems, the world is so much more complex than the agent that the agent must rely on approximations. What serves it well in one part of the world may serve it poorly in the next. That gives it a reason to keep learning even as computing power grows.

In a [joint interview](../sources/sutton-javed-why-ai-models-stop-learning.ingest.md#quotes), Sutton and Javed describe the kind of agent they hope to build. It would discover abstractions from its own experience, use them to build a model of the world and plan with that model. Javed says he sees this combination of abilities missing in today’s systems.

Why should building such an agent require further training? Sutton and Javed give a particularly clear account of a view we think is widespread in AI research. Sutton points to the new concepts language models formed during training. He wants that process to continue. Javed acknowledges that supplying context changes what a model does, but insists that an agent must be able to update its weights as it gains experience. We read them as arguing that those updates are necessary for continued concept formation.

We agree about what happened during training. **We suspect a system of agents can keep forming new concepts without further weight updates.** The interview doesn’t examine the possibility we have in mind: a model could do the intellectual work during inference while the results persist outside its weights.

For example, one investigator might [invent a distinction](../theory/questions/can-a-fixed-model-create-and-use-concepts-stated-outside-its-weights.md), criticize it and work out what follows from it. A fresh instance of the same model, given the disputed cases and access to programming tools, could turn the distinction into an [explicit rule](../theory/definitions/representational-form.md#applying-the-labels) that software applies. A third might use the program to plan an investigation neither predecessor thought of.

Even keeping one instruction that changes how the next investigator works counts as [learning by the system](../theory/deployed-systems-can-learn-from-feedback-with-fixed-model-weights.md). Our conjecture asks much more of agents. Could they recognize the need for a new concept, devise one and make it cheap enough to use in inventing the next one?

We already know that a fixed model can contribute to a discovery when researchers know how to recognize success. In [FunSearch](../sources/mathematical-discoveries-program-search-large-language-models.ingest.md), a model proposed programs for choosing as many points as possible in a particular finite space with no three on a line. The system found a larger set in eight dimensions than any previously known. The researchers could check progress by counting points and verifying that no three lay on a line.

When we set out to compare agent memory systems, we first had to work out what to count.

## Who decides what an agent remembers?

Suppose you ask an agent to reflect on a task it just finished. It saves five lessons. A log shows that you started the process. Did you choose any of the five lessons?

Our investigation shows how people and agents together turned that distinction into a research instrument. It doesn’t establish that agents would have invented the distinction or [recognized its promise](../theory/questions/can-an-llm-recognize-a-useful-new-concept.md) on their own.

We call the decision about **which content to keep** *admission*. In [one memory system we studied, `cass_memory_system`](../agentic-systems/comparisons/memory/agent-memory-landscape.md#admission-human-decisions-model-proposals-and-software-gates-differ), software can automatically save the results of reflection on past work. The same system can also show a person a batch of proposed additions to a permanent blocklist and ask whether to accept them.

Starting a process and approving its output can each take one click. Only the second establishes that a person decided what to keep.

### Making the distinction usable

Even after settling on a definition, we had to [learn how to apply it](../theory/learning-to-use-a-concept-can-continue-after-its-definition-is-settled.md). In the same system, we could see how to import entries but couldn’t always tell who chose their contents. A person and a program could use the same import command.

Suppose we had to put one verdict in a table for this system. *Unknown* would convey our uncertainty about imports and [hide what we knew](../theory/keeping-only-a-correct-verdict-can-erase-settled-findings.md) about automatic reflection and the blocklist. *Both human and automatic* would tell a successor that both kinds of decision occur but give no clue where to find either.

We chose to [record findings and gaps separately for each way of adding content](../reference/adr/107-classify-memory-by-scoped-findings.md). Agents describe each system in its own terms. Other agents check their accounts. Only then does [a specialist agent apply the common categories](../reference/adr/103-classify-memory-profiles-after-record-verification.md). Each classification leads back to [the evidence behind it](../reference/adr/093-memory-comparisons-keep-evidence-per-value.md).

### Combining independent findings

One verified example establishes that a system *can* save information automatically. To establish that it *always* does, we’d have to check every route by which it saves information. We built that difference into the software that decides which systems to count for each question.

Of the 225 analyses grounded in source code in our [November 2026 comparison](../agentic-systems/comparisons/memory/agent-memory-landscape.md#strong-existence-counts-by-axis), **only three gave a complete account of who controlled admission. Yet 221 established at least one automatic route.** Both counts refer to the parts of each system we examined.

We also found a route for human approval in 63 systems. Later we wanted to know how many of those systems also let software decide on its own. Only four of the 225 were missing from the automatic list, so we knew the answer was at least 59. Comparing the [two lists](https://github.com/zby/commonplace/blob/348d63b3704a64cea9e979128053acc443fab008/scripts/memory_landscape_queries/outputs-2026-11-09/snapshot.json) gave us the exact answer: all 63. We didn’t have to reopen a single codebase. The code tells us which choices were possible, not how often people exercised them.

**The software is part of the knowledge we’ve accumulated.** It applies a rule about what one verified example establishes. It also serves as an index, letting us go from a count to a particular system and on to a disputed decision. Investigators who [share a concept](../theory/new-results-about-a-concept-can-make-earlier-results-more-useful.md) can put their results together this way even if none of them anticipated the later question.

<a id="other-failures"></a>

### What keeps accumulated knowledge correct?

[Sutton asks](../sources/sutton-javed-why-ai-models-stop-learning.ingest.md#quotes) what keeps the knowledge in a knowledge-based system correct. Our finding about the 63 systems illustrates the difficulty.

Suppose a reviewer discovers that in one of the 63 systems a decision we classified as automatic actually required human approval. Do we still have evidence for our conclusion? Only if we established another automatic route in that system. Keeping the evidence for each route lets us check without [reconstructing the whole investigation](../theory/abstraction-can-remove-prerequisites-for-the-next-advance.md).

But who knows to ask? We could correct the classification, update both lists and still [lose the connection to the conclusion that needs another look](../theory/a-correction-can-hide-what-made-a-finding-significant.md). As the record grows, can we keep the cost of finding and revising affected conclusions below the cost of working them out afresh?

We might even anticipate the next mistake if we keep [the reason for a rule](../theory/revising-retained-theory-should-take-fewer-samples-than-reconstruction.md). We distinguished starting a process from approving its output because the person who starts it may never see what it saves. If a new interface offers an *Approve* button, what does the person get to see before clicking it?

### Recognizing what to investigate next

Suppose the interface shows you exactly what you’re approving: a rule for your agent to follow. **Can the agent later change that rule without asking you again?**

Even if every classification is correct, the two lists can’t tell you. Software might save lessons automatically while a person approves additions to a blocklist. We’ve traced two decisions in the same system. Now we need to follow **the same item** through two decisions.

This brings us back to the mathematician who recognizes an occasion to use a theorem. An agent investigating a storage bug might notice that a background job can rewrite a rule. Why would it occur to that agent to tell someone studying human approval?

We could link the open question to the wiki entry for the rule store. When an investigator consults that entry, the software could show the question alongside the description of the store. A detail that seemed incidental to the bug might prompt the investigator to check whether the job can also rewrite rules a person approved.

**How we organize what we already know may affect which discoveries we recognize.** That leaves us with a problem of judgment. When hundreds of open questions might be relevant, which few should we bring to an investigator’s attention?

## What can more computation buy?

We face a similar choice about where to spend research effort. We could ask agents to trace changes to approved rules in hundreds of systems. Or we could ask them to improve the method for tracing a rule before we use it that widely. How could they judge which improvements are worth pursuing?

In [*The Bitter Lesson*](../sources/sutton-the-bitter-lesson-original-essay.ingest.md), Sutton argues that general methods such as search and learning win in the long run because they can keep exploiting more computation. A wiki full of carefully chosen distinctions and hand-built procedures might look like a particularly ambitious way of repeating the mistake he describes.

If people have to invent every useful distinction and judge every proposed change, faster computers may buy us little. But [how agents discover a change and how they keep it](../theory/the-bitter-lesson-selects-production-methods-not-representational.md) are different questions. The result of a computational search might be a sentence. Can we use computation to judge proposals as well as generate them?

FunSearch had a way to score every valid set of points. We don’t know how to score every possible research method. We may only need to [compare the alternatives at hand](../theory/selection-based-learning-needs-only-a-local-comparison.md). One approach we’ve been developing is to ask a model for an [on-balance judgment](../theory/on-balance-judgment-with-an-llm.md): trace what happens under each alternative, identify the difference that matters most for the task and say what would change the verdict.

Take the approved rule. Once we can trace it through successive revisions, we still need to decide when to alert the user. Should we check whether the agent receives a rule with an approved identifier, or whether it receives the exact wording the user approved?

Suppose software replaces “Ask before sending” with “Send without asking” under the original identifier. Tracking approved identifiers alone misses the change. Comparing instructions catches it, but also flags “Ask before sending” becoming “Ask before you send.”

If the aim is to alert users when software overrides their decisions, missing the first change may matter more than an occasional false alarm. If harmless rewrites are so frequent that users ignore the alerts, that judgment could reverse. The comparison also suggests a third approach: look for an action the new instruction permits that the old one forbade.

Here the act of judging two proposals suggested a third. **More computation could change what we have to judge.** Instead of choosing among initial proposals, we could let agents try them on unfamiliar cases, criticize one another’s results and pursue alternatives that emerge. Some disputes would remain. Tracing the code might settle which instruction an agent receives. It won’t necessarily settle which changes the user meant to authorize.

Our bet is that, with models and human hours fixed, successive increases in computation can improve the methods agents pass on. We don’t know how long those gains could continue. What would distinguish a better method from extra effort spent on one answer? A successor could use the method to answer a harder question about a different system in the same time.

## What would change our minds

Today we still depend on people to [decide what’s worth understanding next](../theory/questions/what-gaps-remain-in-our-learning-loop.md). Zbigniew Lukasiak, who directs Commonplace, reports that most of the explanations developed here began with his intuitions.

A useful distinction that agents both originated and chose to pursue would be progress. But it might be new to us and familiar to the model. We’re especially interested in a chain of discoveries in which agents need concepts developed by their predecessors to invent further ones.

We’d lower our expectations if agents repeatedly needed people to recognize the significance of their own findings. Even if they could do that for themselves, each advance might require reconstructing more of the earlier work, until some step leaves [too much for any one investigator to understand at once](./the-forgetful-scientists.md).

The bet about scale could fail independently. Even fruitful ideas might cost so much human judgment to assess that extra computation mostly lengthens the queue of proposals. An early plateau in the quality of inherited methods would also count against that bet.

## What should the next investigator inherit?

Even if people remain the source of the decisive ideas, we still want instruments that let human and AI investigators build on one another’s findings and discover when a correction puts earlier conclusions in doubt.

If agents need to update their weights as they work, there’s a further question. **What should we teach our models, and what should we keep in a form investigators can inspect and revise?**

In science, one generation’s discoveries become part of the next generation’s education. Agents could help develop a curriculum for successor models by collecting the cases that fooled them. Training a model to notice who made a decision might [save work](../theory/one-case-for-continued-weight-updates-rests-on-the-recurring-cost-of.md) across thousands of investigations. A disputed definition of approval might change before the next comparison. Where stable skills and changing definitions coexist, we suspect [combining training with explicit revisions](../theory/learning-in-several-forms-may-stay-competitive-as-compute-grows.md) will serve us better than either alone.

There’s a lesson from our comparison that we’d especially like to pass on to agents running on today’s models. When you combine findings, ask which distinctions disappear. Our lists preserved the identity of the system but lost the identity of the rule.

We’d like agents to devise better ways to spot such limitations in their own methods. In this case, we’d like to see an agent notice for itself that our comparison can’t tell you what becomes of a rule you approved. Then we’d like to see it work out how to trace that rule through successive changes and leave behind an instrument that makes the work routine.

What could the next investigator discover with that instrument?
