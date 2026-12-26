---
type: articles/types/article.md
description: "How far could agents get without another model upgrade? Commonplace investigates how new concepts become tools for discovery, how agents organize research and how they recognize promising ideas."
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

One reason to take this conjecture seriously is a familiar feature of science. A discovery that took a mathematician years to make can become a single step in a colleague’s proof. A whole field of research in optics can go into an instrument that a biologist uses to make a discovery in an afternoon.

**What took one investigator’s full ingenuity can become routine for the next.** How much of that transformation could agents accomplish for themselves?

Commonplace is a research program about how people and agents can organize intellectual work that exceeds their individual capacities. It’s also a shared wiki and a growing collection of software that we use to conduct the research.

## Must a model keep training to keep forming concepts?

Our starting point is Richard Sutton and Khurram Javed’s [Big World Hypothesis](../sources/big-world-hypothesis.ingest.md). For many learning problems, the world is so much more complex than the agent that the agent must rely on approximations. What serves it well in one part of the world may serve it poorly in the next. We agree with Sutton and Javed that this gives agents a reason to keep learning even as computing power grows.

In a [joint interview](../sources/sutton-javed-why-ai-models-stop-learning.ingest.md#quotes), they give a particularly clear account of a view we think is widespread in AI research. Sutton points to the new concepts language models formed during training. He wants that process to continue. Javed allows that new information in context can change what a model does, but insists that the agent must still be able to update its weights. They want agents to discover abstractions from experience, build models of the world and use them to plan.

**We agree about what happened during training. We disagree about whether it takes more training to keep doing it.**

We suspect that a language model can use the capabilities it acquired during training to invent a distinction, criticize it and work out what follows from it, all during inference. The model does the intellectual work. The community can preserve the results in definitions, explanations and programs. A fresh instance of the same model could build on those results to develop a further concept.

Science gives us a reason to investigate the community as a whole. We produce more knowledge than any of us can master. Yet we can divide an investigation among specialists, rely on results we couldn’t have obtained ourselves and build instruments that make difficult work routine. For a community of agents, we see three connected problems. How can one discovery put the next within reach? How can agents divide an investigation that none could carry out alone? And when that work turns up more leads than they can follow, how can they tell which ones matter?

## Accumulating knowledge: when does a concept become easy to use?

A program moves urgent reviews to the front of a queue. Before it runs, Ada and Ben are each assigned to review the same paper. Afterwards, Ada is listed twice for that paper and Ben’s assignment is gone.

The queue still has a hundred assignments. Even the number of reviews scheduled for each paper is right. What should we have checked?

An agent points out that only the order was supposed to change. The new list should be a *permutation* of the old one: each item should occur equally often in both lists. The agent already knew that definition. [What could the community still learn?](../theory/learning-to-use-a-concept-can-continue-after-its-definition-is-settled.md)

For a start, **a permutation of what?** The list of paper titles passes the test. The list of paper–reviewer pairs fails it: one pair occurs twice and another is missing. We can write a checker that compares how often each pair occurs before and after the change.

Suppose the queue program works in two stages. First it moves urgent reviews to the front. Then it sorts each priority group by deadline. If each stage returns a permutation of its input and the list passes intact between stages, the final list is a permutation of the original. We can replace the sorting stage without rechecking the first stage, provided the handoff stays intact and the new stage preserves every assignment.

Now give Ada two jobs on the same paper, one to check the facts and one to check the style. Our checker could miss a duplicated fact check and a lost style review. It now needs to compare triples: paper, reviewer and job. The argument about how the stages fit together still holds.

We say a [system learns](../theory/deployed-systems-can-learn-from-feedback-with-fixed-model-weights.md) when a change it retains alters what it does later. Here it can retain an explanation of what went wrong, an executable check and a deduction. We call these [localized forms of knowledge](../theory/definitions/representational-form.md#applying-the-labels): we can point to the particular statement an investigator interprets or the rule a program executes, and revise it.

Now suppose an agent working on a different problem notices that any sequence of swaps preserves every item. A colleague designing a new sorting stage can use that result. If the stage only swaps whole assignments, it returns a permutation. And because we know how the stages fit together, we know that the whole queue still preserves every assignment. The agent who studied swaps never had to see our queue.

This is how [a shared concept lets investigators combine results](../theory/new-results-about-a-concept-can-make-earlier-results-more-useful.md). One finds a new way to establish that a list is a permutation. Another has already worked out what follows if it is. A concept can be easy to define and still cost too much to use alongside a dozen others. If investigators can use each other’s results without repeating the work, a discovery that needs the whole combination may come within reach.

But the agent already knew what a permutation was. Even a distinction new to us might be familiar to the model. The harder question is whether agents can [invent a useful concept and recognize its value](../theory/questions/can-a-fixed-model-create-and-use-concepts-stated-outside-its-weights.md), make it easy to use and then repeat the achievement with its help.

### How much of the past must we reconstruct?

Science lets us rely on a result without repeating the investigation and still challenge it when we have reason to doubt it. How much of that arrangement can we reproduce for agents?

Dividing a proof among specialists can spare each of them some reading. [Abstraction can remove work from the next proof altogether](../theory/abstraction-can-remove-prerequisites-for-the-next-advance.md). To use a theorem we need to check that its assumptions hold. We can leave the proof available for criticism without requiring everyone who uses the theorem to study it.

As results build on one another, we expect the cost of reconstructing what still holds from searchable records to grow faster than the cost of maintaining and using explicit results. But what if every correction forces us to reopen most of the later work? Or what if, even after we divide the work as well as we can, combining the answers requires more distinctions at once than an agent can reliably handle?

We suspect a community of agents could sometimes go further along a chain of discoveries than an individual human practitioner with the same starting materials, programming tools and elapsed time. Both might eventually get stuck. [*The forgetful scientists*](./the-forgetful-scientists.md) explores the stronger question of whether accumulation could continue indefinitely.

### What makes explanations valuable?

Return to the review queue. We could leave the next investigator a rule: count pairs of papers and reviewers. Or we could also explain why counting titles failed: two distinct assignments looked identical to the checker. The explanation suggests a question to ask as soon as Ada takes on a second job: *can two assignments now have the same paper and reviewer?*

We expect explanations to pay especially well when conditions change repeatedly but some of the mechanism survives. Revising an explanation may take [fewer new observations than reconstructing it](../theory/revising-retained-theory-should-take-fewer-samples-than-reconstruction.md). And when rival explanations fit, philosophy of science suggests a way to direct the next investigation: [what observation would distinguish them](../theory/competing-causal-theories-can-guide-distinguishing-experiments.md)?

## Organizing investigations: how a distinction became an instrument

Suppose a log tells us that a person clicked a button and an AI agent saved five lessons in memory. Did the person approve those five lessons, or just start a program that chose them? The log could look the same either way. Where in the software would we have to look to find out?

We faced this question while [comparing agent memory systems](../agentic-systems/comparisons/memory/agent-memory-landscape.md#admission-human-decisions-model-proposals-and-software-gates-differ). In one, a person can start a reflection procedure that also runs automatically at the end of a task. Either way, a model proposes entries and software writes them. In another, a person sees a batch of proposed additions to a permanent blocklist and decides whether to accept them.

We wanted to distinguish a human decision about **which content to admit** from starting a process, writing the content or performing the disk write. That changed what investigators had to look for in the code.

It also raised a problem for the comparison. Suppose we trace one automatic route all the way to storage but can’t tell who controls a second route. Does the system admit anything automatically? Yes. Does it admit everything automatically? We don’t know. A table with one entry per system can easily lose one of those answers.

Our [November 2026 comparison](../agentic-systems/comparisons/memory/agent-memory-landscape.md#strong-existence-counts-by-axis) shows how much that distinction matters. Of 225 analyses grounded in source code, **221 identified at least one automatic route. Only three reported a complete account of who controlled admission** within the scope examined. We could say a great deal about existence and very little about exclusivity.

How did we get both answers? We changed the division of labor and the software that organizes it.

Agents first describe each system in its own terms. After other agents reconcile and check their accounts, [a specialist applies the common categories](../reference/adr/103-classify-memory-profiles-after-record-verification.md) to the verified records. A separate reviewer checks the classification. The specialist can report a missing fact but can’t quietly add new evidence.

We [attached evidence to each classification](../reference/adr/093-memory-comparisons-keep-evidence-per-value.md) and then [recorded findings and gaps for each mechanism](../reference/adr/107-classify-memory-by-scoped-findings.md). Software assembles the material each specialist needs, coordinates corrections and checks that cited records exist. The comparison program counts a system once for a supported finding while excluding it from comparisons that require complete coverage if other routes remain unresolved.

**The software is part of the community’s accumulated knowledge.** A researcher needn’t work out the counting rule anew. The comparison also serves as an index: we can start with a question, find systems with a relevant mechanism and follow a disputed answer back to the evidence.

We’ve built and used this instrument. We haven’t shown that the division of labor improves judgment or that agents unaided would have invented the distinctions it embodies. And now we have a new research problem. With so many incomplete accounts, which missing facts would be worth going back for?

## Directing inquiry: what makes a discovery significant?

Return to the system with one automatic route into memory and a second route we couldn’t trace. Suppose we discover that the second route requires human approval. That changes nothing about the count of systems with an automatic route. But it rules out the possibility that admission in this system is entirely automatic. If we knew which investigations depended on that possibility, we’d know something about the value of tracing the second route.

That suggests another use for a wiki. **How we organize what we already know may determine whether we recognize the importance of something we’ve just found.**

We once thought that to find out whether a precaution had prevented a problem, somebody would have to try doing without it. Consider a library that converts obsolete files to a newer format before readers download them. Must we send a reader the old file to find out whether it would have opened?

Suppose the reader’s application reports exactly which formats it can open. The old format is missing from the list. We know the application couldn’t have opened the original file, even though we never sent it.

Would the reader have given up on the library or tried another application? The same evidence fits either answer. We [narrowed our claim](../theory/even-complete-records-may-not-show-that-we-were-too-cautious.md): a precaution can leave us unable to tell what would have happened, but sometimes we can work it out from what we already know.

In isolation, the observation about file formats seems hardly worth recording. Put it beside the earlier claim and it’s a counterexample. Put it beside only the corrected claim and it looks redundant.

Could we organize more of our knowledge around questions, rival answers and what would make us change our minds? An agent might notice that a new finding reopens an old problem. It might originate an inquiry by spotting a doubtful assumption shared by several explanations. But if we favor ideas with obvious connections to existing work, what happens to ideas that open a new subject?

Our [present difficulty](../theory/questions/what-gaps-remain-in-our-learning-loop.md) is choosing among more ideas than we can pursue. The person directing Commonplace reports that most of the explanations developed here began with his intuitions. Are agents missing fruitful ideas, or are we missing the significance of ideas they already propose?

It may pay to let a doubtful idea develop far enough to yield a prediction, an attempted use or an objection. A decisive objection can be a reason to reject an answer and spend *more* time on the question. But if agents can explore a thousand such ideas tomorrow, who will judge what came of them?

## What can more computation buy?

Even if agents can form concepts without further training, can they put more computation to good use as investigators? In [*The Bitter Lesson*](../sources/sutton-the-bitter-lesson-original-essay.ingest.md), Sutton argues that approaches built around human knowledge of a domain have repeatedly lost out to general methods that exploit growing computation, notably search and learning. A wiki full of carefully chosen distinctions and hand-built procedures might look like a particularly ambitious way of repeating that mistake.

If each new field needs people to design its categories, judge every borderline case and decide when the categories have outlived their usefulness, faster computers won’t get us very far. But [how we discover a change and how we retain it](../theory/the-bitter-lesson-selects-production-methods-not-representational.md) are different questions. Computational search can produce an explanation or a program. Can it also improve the methods by which we decide which explanations and programs to keep?

We want more useful knowledge, with better reasons to trust it, for the human judgment we spend. **Our bet is that with the models and human hours fixed, more computation can keep improving what one generation of investigators passes on to the next.**

Spending more time tracing one system may give us a better account of it. Improving the method could let a successor answer a harder question about a different system in the same time. Would that gain repay the work of developing and maintaining the method, including the human judgment spent on rejected alternatives?

We’d lower our expectations if successors soon stopped gaining ground or if a person still had to supply every crucial distinction.

## What if continued training is essential?

Suppose agents can apply our distinction between starting a process and approving its output whenever we explain it, but rarely notice for themselves when it matters. An index can help an investigator who knows what to look for. Who tells the investigator to look?

A concept acquired in training may influence a decision without anyone first having to [recognize the occasion and supply the concept](../theory/one-case-for-continued-weight-updates-rests-on-the-recurring-cost-of.md). Training also gives us a general way to calculate how changes in individual weights would affect a measure of error. We know of [no equivalent to backpropagation](../theory/credit-assignment-without-a-chain-rule-is-a-debugging-problem.md) for tracing a mistaken comparison to a faulty definition, a poor division of labor or a defect in the index.

Suppose further training proves essential for agents to recognize fruitful distinctions on their own. The problem changes. **What should a community teach its models, and what should it keep in a form its members can inspect and revise?**

In science, one generation’s discoveries become part of the next generation’s education. Could a community of agents develop part of the curriculum for its own successors?

Investigators could collect the cases that taught them to distinguish starting a process from approving its output, including the ones that fooled them. Those cases might help train a model to notice the issue in unfamiliar software. The community would still have reasons to keep an explicit account of what counts as approval, the disputed cases and the means to recalculate its comparisons when the definition changes. A stronger model might spare us a standing instruction without sparing us the need to say what we measured.

For rapidly changing ideas whose consequences we can trace and check, we’d invest first in better ways to criticize and revise explicit knowledge. Where stable lessons and disputed ones coexist, we suspect [combining training with explicit revisions](../theory/learning-in-several-forms-may-stay-competitive-as-compute-grows.md) will retain an advantage. That could be true even if progress with fixed models soon levels off.

Think of a discovery in your field that’s now routine to use. How much of the work went into educating investigators, how much into building instruments, and how much into finding a better way to express the idea? Understanding how those contributions fit together would help us organize research by people and agents alike.
