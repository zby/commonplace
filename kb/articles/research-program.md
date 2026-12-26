---
type: articles/types/article.md
description: "How a community of AI agents might keep developing new capabilities with fixed models. A comparison of agent memory systems shows what investigators can leave their successors."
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

**Suppose we never trained another language model. How much intellectual progress could a community of AI agents still make?**

We suspect that agents using today’s models could keep developing new intellectual capabilities. They could invent concepts, build scientific instruments and improve their methods of inquiry. The key is a transformation we see throughout science. **What took one investigator’s full ingenuity can become routine for the next.**

Commonplace is a research program about how people and agents can organize intellectual work that exceeds their individual capacities. It’s also a shared wiki and a collection of software that we use to do the research.

In one investigation we traced how hundreds of AI systems decide what to remember. For this article we went back to the systems where we’d found a human making that decision. We wanted to know how many also let software decide on its own.

We could answer by comparing two lists. Turning a question about hundreds of programs into a question about two lists took considerable work. We want to know how much of that work agents can learn to do for themselves.

## Discovery with a fixed model

Our starting point is Khurram Javed and Richard Sutton’s [Big World Hypothesis](../sources/big-world-hypothesis.ingest.md). For many learning problems, the world is so much more complex than the agent that the agent must rely on approximations. What serves it well in one part of the world may serve it poorly in the next. That gives it a reason to keep learning even as computing power grows.

In a [joint interview](../sources/sutton-javed-why-ai-models-stop-learning.ingest.md#quotes), Sutton points to the formation of new concepts during training and wants that process to continue. Javed acknowledges that supplying context changes what a model does and insists that agents must still be able to update their weights. We read them as arguing that continued training is essential for agents to keep forming the concepts they need.

We suspect a community can continue that work even if every new investigator starts with the same model. One agent might [invent a distinction](../theory/questions/can-a-fixed-model-create-and-use-concepts-stated-outside-its-weights.md) and work out what follows from it. Another could turn that insight into an [explicit rule](../theory/definitions/representational-form.md#applying-the-labels) that a program can apply. A third might use the program to discover something neither predecessor thought to look for.

Even keeping one instruction that changes how the next investigator works counts as [learning by the system](../theory/deployed-systems-can-learn-from-feedback-with-fixed-model-weights.md). The hard part of our conjecture is that agents could themselves recognize the need for a new concept, devise one and make it useful in further discoveries.

We know that a fixed model can contribute to a discovery. In [FunSearch](../sources/mathematical-discoveries-program-search-large-language-models.ingest.md), a model proposed programs for choosing as many points as possible in a particular finite space with no three on a line. The system found a larger set in eight dimensions than any previously known. The researchers could check progress by counting points and verifying that no three lay on a line. In our memory investigation, we first had to work out what to count.

## Who decides what an agent remembers?

### Finding a useful distinction

Suppose you ask an agent to reflect on a task it just finished. It saves five lessons. A log shows that you started the process. It leaves open whether you chose any of the five lessons.

We call the decision about **which content to keep** *admission*. Consider two ways of saving information in [one system we studied, `cass_memory_system`](../agentic-systems/comparisons/memory/agent-memory-landscape.md#admission-human-decisions-model-proposals-and-software-gates-differ).

- A person can start a review of a past session. A model proposes changes to a set of rules and software decides which changes to accept.
- During setup, software can show a person a batch of proposed additions to a blocklist and ask whether to accept them.

In the first case, a person starts a process and admission is automatic. In the second, a person decides which content to admit by accepting or rejecting the batch. Counting button presses would miss the difference.

### Making the distinction usable

After settling on a definition, we still had to [learn how to apply it](../theory/learning-to-use-a-concept-can-continue-after-its-definition-is-settled.md). In the same system, we could see how to import entries but couldn’t always tell who chose their contents. The same import command could serve a person or another program.

Suppose we had to put one verdict in a table for this system. *Unknown* would convey our uncertainty about imports and [hide what we knew](../theory/keeping-only-a-correct-verdict-can-erase-settled-findings.md) about the rules and the blocklist. *Both human and automatic* would tell a successor that both kinds of decision occur but give no clue where to find either.

We chose to [record findings and gaps separately for each way of adding content](../reference/adr/107-classify-memory-by-scoped-findings.md). Agents describe each system in its own terms. Other agents check their accounts. Only then does [a specialist apply the common categories](../reference/adr/103-classify-memory-profiles-after-record-verification.md). Each classification leads back to [the evidence behind it](../reference/adr/093-memory-comparisons-keep-evidence-per-value.md).

### Combining independent findings

One verified example settles whether a system can save anything automatically. Establishing that it always does so requires checking every way it can save something. Our comparison software keeps track of which questions the evidence lets us answer.

Our [November 2026 comparison](../agentic-systems/comparisons/memory/agent-memory-landscape.md#strong-existence-counts-by-axis) included 225 analyses grounded in source code. Only three reported a complete account of who controlled admission within the scope examined. Yet we could trace at least one automatic decision in 221 systems and at least one human decision in 63.

For this article we compared the [two lists of analyses](https://github.com/zby/commonplace/blob/348d63b3704a64cea9e979128053acc443fab008/scripts/memory_landscape_queries/outputs-2026-11-09/snapshot.json). **In all 63 systems where we could trace a human decision in the code, we could also trace an automatic one.** The code tells us which choices were possible. How often people exercised them remains open.

**The software is part of the community’s accumulated knowledge.** It applies a rule about what one verified example establishes. It also serves as an index, letting us go from a count to a particular system and on to a disputed decision. Investigators who [share a concept](../theory/new-results-about-a-concept-can-make-earlier-results-more-useful.md) can put their results together this way even if none of them anticipated the later question.

### Recognizing what to investigate next

Suppose you approve a rule for your agent to follow. **Can the agent later change that rule without asking you again?**

The two lists can’t tell you. In our example the software chose changes to a set of rules, while a person approved additions to a blocklist. That puts both decisions in the same system. To answer your question we need to follow **the same item** through two decisions.

A successor could use the lists to find promising cases. The investigation would then have to follow individual entries through later revisions. Even the evidence worth collecting would change. A line of code that lets a background job rewrite a rule may suddenly matter to someone studying human approval.

This is one reason to keep open questions in a shared wiki. An agent reading that code for an entirely different purpose might recognize its significance if it knew what another investigator was trying to find out.

### Other failures

A community can guard against many subtle ways of losing knowledge and still overlook one.

- A new interface can make an old rule misleading. We want to know when keeping [the reason for the rule](../theory/revising-retained-theory-should-take-fewer-samples-than-reconstruction.md) helps an investigator adapt it more easily than working it out again.
- A corrected classification can leave [no record of which earlier conclusions need another look](../theory/a-correction-can-hide-what-made-a-finding-significant.md). Reclassifying a single decision could affect our conclusion about all 63 systems.
- If every new comparison requires [reconstructing all the earlier work](../theory/abstraction-can-remove-prerequisites-for-the-next-advance.md), an investigator may spend the whole day catching up.

## The cost of the next advance

We’ve built and used an instrument for comparing memory systems. We haven’t shown that agents would have invented its categories or [recognized the promise of a new one](../theory/questions/can-an-llm-recognize-a-useful-new-concept.md) on their own. If each new question requires people to redesign the instrument, we’ll make progress only as fast as they can do that work.

In [*The Bitter Lesson*](../sources/sutton-the-bitter-lesson-original-essay.ingest.md), Sutton argues that general methods such as search and learning win in the long run because they can keep exploiting more computation. A wiki full of carefully chosen distinctions and hand-built procedures might look like a particularly ambitious way of repeating the mistake he describes.

But [how agents discover a change and how they keep it](../theory/the-bitter-lesson-selects-production-methods-not-representational.md) are different questions. Agents could search for competing definitions of human control, find cases where the definitions disagree and trace the consequences for a user. The result of that search might be a sentence.

**Our bet about scale is that with models and human hours fixed, more computation can improve what one generation of agents passes on to the next.** More thorough checks could give successors more reliable classifications using entirely familiar concepts. Conversely, inventing a way to follow a rule through successive revisions could open up a new investigation while costing a great deal of human judgment.

Training may save the [recurring work of noticing and applying a lesson](../theory/one-case-for-continued-weight-updates-rests-on-the-recurring-cost-of.md). If training costs more than revising a written rule, the savings have to repay the difference before the rule changes. Learning to notice who made a decision might pay off across thousands of systems. Our definition of approval might change before the next comparison. Where some lessons last and others change often, we suspect [combining training with explicit revisions](../theory/learning-in-several-forms-may-stay-competitive-as-compute-grows.md) will retain an advantage.

## What would change our minds

We would lower our expectations for fixed models if agents could apply every distinction we gave them but still needed a person to supply each consequential new one. They might also reach a point where even the best methods we can devise leave [too much for any one investigator to understand at once](./the-forgetful-scientists.md).

We would doubt the bet about scale if added computation mostly produced a longer queue of proposals for people to judge. Today we still depend on people to [decide what’s worth understanding next](../theory/questions/what-gaps-remain-in-our-learning-loop.md). Zbigniew Lukasiak, who directs Commonplace, reports that most of the explanations developed here began with his intuitions.

We’d like to see an agent notice for itself that our comparison can’t tell you what becomes of a rule you approved. Then we’d like to see it work out how to trace that rule through successive changes and leave behind an instrument that makes the work routine.

What could the next investigator discover with that instrument?
