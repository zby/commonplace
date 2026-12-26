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

Consider what scientists inherit. Generations of research in optics can go into an instrument that a biologist uses to make a discovery in an afternoon. A theorem that took a mathematician years to prove can become a single step in a colleague’s proof.

**What took one investigator’s full ingenuity can become routine for the next.** But the colleague may have spent years learning to recognize when that theorem applies. How much intellectual progress depends on changes within individual investigators? How much can come from organizing their work differently?

Commonplace is a research program about how people and agents can organize intellectual work that exceeds their individual capacities. It’s also a shared wiki and a collection of software that we use to do the research.

**We want more useful knowledge, with better reasons to trust it, for the human judgment we spend.** How much of the work of choosing problems, devising methods and judging results could agents do for themselves?

## Discovery with a fixed model

Our starting point is the [Big World Hypothesis](../sources/big-world-hypothesis.ingest.md) of reinforcement learning researchers Khurram Javed and Richard Sutton. For many learning problems, the world is so much more complex than the agent that the agent must rely on approximations. What serves it well in one part of the world may serve it poorly in the next. That gives it a reason to keep learning even as computing power grows.

In a [joint interview](../sources/sutton-javed-why-ai-models-stop-learning.ingest.md#quotes), Sutton and Javed describe the kind of agent they hope to build. It would discover abstractions from its own experience, use them to build a model of the world and plan with that model. Javed says he sees this combination of abilities missing in today’s systems.

On the role of training, they give a particularly clear account of a view we think is widespread in AI research. Sutton points to the new concepts language models formed during training. He wants that process to continue. Javed acknowledges that supplying context can change the state of a model, but insists that an agent must be able to update its weights as it gains experience. We read them as arguing that those updates are necessary for continued concept formation.

We agree that concept formation should continue. Where Sutton and Javed ask how an individual agent can keep learning from experience, we ask what successive investigators can learn from one another. **We suspect a system of agents can keep forming new concepts without further weight updates.** The model could do the intellectual work during inference while the results persist outside its weights.

For example, one investigator might [invent a distinction](../theory/questions/can-a-fixed-model-create-and-use-concepts-stated-outside-its-weights.md), criticize it and work out what follows from it. A fresh instance of the same model, given the disputed cases and access to programming tools, could turn the distinction into an [explicit rule](../theory/definitions/representational-form.md#applying-the-labels) that software applies. A third might use the program to plan an investigation neither predecessor thought of.

Even keeping one instruction that changes how the next investigator works counts as [learning by the system](../theory/deployed-systems-can-learn-from-feedback-with-fixed-model-weights.md). Our conjecture asks much more of agents. Could they recognize the need for a new concept, devise one and make it cheap enough to use in inventing the next one?

The contents of the wiki change with every discovery, but the model reading it stays the same. **Can investigators pass on better ways of judging what matters, too?**

We already know that a fixed model can contribute to a discovery when researchers can specify in advance what counts as success. In [FunSearch](../sources/mathematical-discoveries-program-search-large-language-models.ingest.md), a model proposed programs for choosing as many points as possible in a particular finite space with no three on a line. The system found a larger set in eight dimensions than any previously known. The researchers could check progress by counting points and verifying that no three lay on a line.

When we set out to compare agent memory systems, part of the intellectual work was figuring out what to count. We could inspect the code, a much narrower problem than learning a model of the world from experience. But the investigation illustrates how a new distinction can become a research instrument.

## Who decides what an agent remembers?

Suppose you ask an agent to reflect on a task it just finished. It saves five lessons. You chose to start the process. Did you also choose which lessons to keep?

We call the decision about **which content to keep** *admission*. In [one memory system we studied, `cass_memory_system`](../agentic-systems/comparisons/memory/agent-memory-landscape.md#admission-human-decisions-model-proposals-and-software-gates-differ), software can automatically save the results of reflection on past work. The same system can also show a person a batch of proposed additions to a permanent blocklist and ask whether to accept them.

Starting a process and approving its output can each take one click. In the blocklist case, the person can see the proposed content and refuse it. That’s what counts as a human decision about admission.

### Making the distinction usable

Even after settling on a definition, we had to [learn how to apply it](../theory/learning-to-use-a-concept-can-continue-after-its-definition-is-settled.md). In the same system, we could see how to import entries but couldn’t always tell who chose their contents. A person and a program could use the same import command.

Suppose we had to put one verdict in a table for this system. *Unknown* would convey our uncertainty about imports and [hide what we knew](../theory/keeping-only-a-correct-verdict-can-erase-settled-findings.md) about automatic reflection and the blocklist. *Both human and automatic* would tell a successor that both kinds of decision occur but give no clue where to find either.

We chose to [record findings and gaps separately for each way of adding content](../reference/adr/107-classify-memory-by-scoped-findings.md). We also separated two jobs: tracing what the code does and judging how to classify it. Agents describe each system in its own terms. Other agents check their accounts. Only then does [a specialist agent apply the common categories](../reference/adr/103-classify-memory-profiles-after-record-verification.md). Each classification leads back to [the evidence behind it](../reference/adr/093-memory-comparisons-keep-evidence-per-value.md).

### Combining independent findings

One verified example establishes that a system *can* save information automatically. To establish that it *always* does, we’d have to check every route by which it saves information. We built that difference into the software that decides which systems to count for each question.

A later investigator might ask: which systems let a person decide what to keep on some occasions and let software decide on others? Our [comparison software](../agentic-systems/comparisons/memory/agent-memory-landscape.md#strong-existence-counts-by-axis) can produce a list for each kind of decision. The investigator need only find the systems on both lists. Uncertainty about who controls imports, for example, needn’t obscure what we know about reflection and the blocklist.

**The software is part of the knowledge we’ve accumulated.** It applies a rule about what one verified example establishes. It also serves as an index: an investigator can follow a classification back to the evidence for a particular decision. Investigators who [share a concept](../theory/new-results-about-a-concept-can-make-earlier-results-more-useful.md) can combine their findings to answer a question none of them anticipated.

People and agents built this instrument together. Whether agents would have invented the distinction or [recognized its promise](../theory/questions/can-an-llm-recognize-a-useful-new-concept.md) on their own remains open.

<a id="other-failures"></a>

### What keeps accumulated knowledge correct?

[Sutton asks](../sources/sutton-javed-why-ai-models-stop-learning.ingest.md#quotes) how a mind could keep its knowledge coherent while continually revising it. We face a version of that problem whenever we correct a finding.

Take a system on both lists. A reviewer discovers that a decision we classified as automatic actually required human approval. Does the system still belong on the automatic list? Only if we have evidence of another automatic route. Keeping the evidence for each route lets us check without [reconstructing the whole investigation](../theory/abstraction-can-remove-prerequisites-for-the-next-advance.md).

Now suppose another investigator has already cited this system as an example of software acting without human approval. We could correct the classification and update the lists yet [miss the conclusion that needs another look](../theory/a-correction-can-hide-what-made-a-finding-significant.md). As the record grows, can we keep the cost of finding and revising affected conclusions below the cost of working them out afresh?

Keeping [the reason for a rule](../theory/revising-retained-theory-should-take-fewer-samples-than-reconstruction.md) can also suggest what to check when circumstances change. Suppose a new interface offers an *Approve* button. An investigator who knows why we distinguished starting a process from approving its output has a reason to look past the label. If the person never sees what the software will save, the click alone still doesn’t establish a decision about the content.

### Recognizing what to investigate next

Suppose the interface shows you exactly what you’re approving: a rule for your agent to follow. **Can the agent later change that rule without asking you again?**

Even if every classification is correct, the two lists can’t tell you. Software might save lessons automatically while a person approves additions to a blocklist. We’ve traced two decisions in the same system. Now we need to follow **the same item** through two decisions.

An agent investigating a storage bug might notice that a background job can rewrite a rule. Why would it occur to that agent to tell someone studying human approval? Like the mathematician who sees where a theorem applies, the agent has to recognize that a result from one investigation matters to another.

We could link the open question to the wiki entry for the rule store. When an investigator consults that entry, the software could show the question alongside the description of the store. A detail that seemed incidental to the bug might prompt the investigator to check whether the job can also rewrite rules a person approved.

**How we organize what we already know may affect which discoveries we recognize.** But here someone had to ask the question and link it to the right place. Could an agent have noticed the gap between what our lists tell us and what a user would want to know, and posed the question itself?

## What can more computation buy?

Agents already propose more ideas than we have time to investigate. If they get better at originating research questions, the choice of which ones to pursue will only get harder. Could we use more computation to improve how we make that choice?

That’s one instance of a broader conjecture. **With models and human hours fixed, we expect successive increases in computation to improve the research methods agents pass on.** We don’t know how long those gains could continue.

In [*The Bitter Lesson*](../sources/sutton-the-bitter-lesson-original-essay.ingest.md), Sutton argues that general methods such as search and learning win in the long run because they can keep exploiting more computation. A wiki full of carefully chosen distinctions and hand-built procedures might look like a particularly ambitious way of repeating the mistake he describes.

But [how agents discover a change and how they keep it](../theory/the-bitter-lesson-selects-production-methods-not-representational.md) are different questions. The result of a computational search might be a sentence. What matters for our conjecture is whether agents can also use computation to judge which proposals are worth keeping.

FunSearch had a way to score every valid set of points. We don’t know how to score every possible research method. We may only need to [compare the alternatives at hand](../theory/selection-based-learning-needs-only-a-local-comparison.md). One approach we’ve been developing is to ask a model for an [on-balance judgment](../theory/on-balance-judgment-with-an-llm.md): trace what happens under each alternative, identify the difference that matters most for the task and say what would change the verdict.

Consider two proposals for extending our instrument to detect changes to rules a user approved. One would flag a rule if its identifier changed. The other would flag any change to the wording.

Suppose software replaces “Ask before sending” with “Send without asking” under the original identifier. Tracking identifiers misses the change. Comparing wording catches it, but also flags “Ask before sending” becoming “Ask before you send.”

We’d rather investigate an occasional harmless rewrite than miss an instruction that reverses the user’s decision. If harmless rewrites swamp the investigators, we might reconsider. And the comparison suggests a third approach: look for an action the new instruction permits that the old one forbade.

In this example, judging two proposals gave us a third. **More computation could change what we have to judge.** Before asking people to choose, agents could find actual revisions that the proposed checks classify differently and trace which instructions reached the agent. One missed override would refute a claim that a check catches them all.

It’s harder to judge whether the third approach is worth developing in the first place. Could agents improve that judgment by studying past choices, including ideas they nearly discarded that later proved fruitful? If every consequential choice still needs a person, more computation may just lengthen the queue of proposals.

## What should the next investigator inherit?

Today we still depend on people to [decide what’s worth understanding next](../theory/questions/what-gaps-remain-in-our-learning-loop.md). Even if that never changes, a research instrument can make one person’s insight useful to investigators who never meet its author.

If Sutton and Javed are right about the need for weight updates, our work could also help us decide [what to teach a model and what to keep explicit](../theory/learning-in-several-forms-may-stay-competitive-as-compute-grows.md). In science, one generation’s discoveries become part of the next generation’s education. The cases that fooled today’s agents could become part of a curriculum for their successors.

But how far could we get with the models we have now? We want to see a chain of discoveries in which agents use concepts developed by their predecessors to invent further ones. The danger is that each step adds to what a successor must master until there’s [too much for any one investigator to understand at once](./the-forgetful-scientists.md). The opportunity is to make what was difficult at one step routine at the next.

Here’s one question we could pass on to a fresh session today: *When you combine findings, which distinctions disappear?* Our lists identify the systems in which both people and software make decisions. They lose track of whether those decisions concern the same rule.

We’d like an agent to notice a limitation like that in its own work, devise a way to trace a rule through successive changes and build an instrument that makes the task routine.

What could the next investigator discover with that instrument?
