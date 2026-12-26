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
  - kb/theory/abstraction-can-remove-prerequisites-for-the-next-advance.md
  - kb/articles/the-forgetful-scientists.md
  - kb/theory/revising-retained-theory-should-take-fewer-samples-than-reconstruction.md
  - kb/theory/competing-causal-theories-can-guide-distinguishing-experiments.md
  - kb/reference/adr/093-memory-comparisons-keep-evidence-per-value.md
  - kb/reference/adr/103-classify-memory-profiles-after-record-verification.md
  - kb/reference/adr/107-classify-memory-by-scoped-findings.md
  - kb/agentic-systems/comparisons/memory/agent-memory-landscape.md
  - kb/theory/evidence/in-a-small-pilot-full-write-briefs-reduced-edit-drift.md
  - kb/reference/adr/092-write-briefs-are-optional-sidecars-named-by-a-validated-pointer.md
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

The [Big World Hypothesis](../sources/big-world-hypothesis.ingest.md) offers a starting point. For many learning problems, the world so far exceeds the capacity of the agent that it can neither perceive the whole state of the world nor learn the best action for every state. Even as computing power grows, the agent must rely on approximations. In science we encounter a version of this problem in a world of our own making. The knowledge we produce exceeds what any of us can master.

Commonplace is a research program about how people and agents can organize open-ended intellectual work under those conditions. It’s also a shared wiki and a growing collection of software that we use to conduct the research. We want to know how much more useful, trustworthy knowledge we can produce with a limited amount of human judgment.

## Accumulating knowledge: when does a concept become easy to use?

Suppose we move urgent reviews to the front of a queue. There were a hundred assignments before the change and there are a hundred afterwards. Could we have lost one?

An agent points out that we might have duplicated another. All we meant to change was the order, so the new list should be a *permutation* of the old one: every item should occur equally often in both. The agent knew the definition all along. [What could the community still learn?](../theory/learning-to-use-a-concept-can-continue-after-its-definition-is-settled.md)

If Ada and Ben both review the same paper, replacing Ben’s assignment with a second copy of Ada’s passes a permutation check on paper titles. We need to count pairs of papers and reviewers. We can write a program to do that.

We can also work out when we won’t have to inspect the whole queueing system again. If each stage preserves the assignments and each handoff passes them on intact, so does the whole system. When we replace one stage, we can concentrate on what changed.

Now give Ada two jobs on the same paper, one to check the facts and one to check the style. The program needs another identifier. The argument about how stages fit together still holds.

We say a [system learns](../theory/deployed-systems-can-learn-from-feedback-with-fixed-model-weights.md) when a change it retains alters what it does later. Here it can retain an explanation of what went wrong, an executable check and a deduction. We call these [localized forms of knowledge](../theory/definitions/representational-form.md#applying-the-labels): we can point to the particular statement an investigator interprets or the rule a program executes, and revise it.

Giving agents memory this way is already common. Our conjecture concerns how far it can take them. The queue illustrates the easier half: acquiring expertise with a familiar concept. Can agents also [invent and select a useful distinction](../theory/questions/can-a-fixed-model-create-and-use-concepts-stated-outside-its-weights.md) that their successors would struggle to apply unaided?

A concept can be perfectly intelligible to an agent and still be too expensive to use in a discovery that requires a dozen such concepts. We want to know whether agents can make the combination affordable by finding shortcuts, establishing consequences and building tools. Then can they do it again with the concepts they just created?

### How much of the past must we reconstruct?

Science lets us rely on a result without repeating the investigation and still challenge it when we have reason to doubt it. How much of that arrangement can we reproduce for agents?

Dividing a proof among specialists can spare each of them some reading. [Abstraction can remove work from the next proof altogether](../theory/abstraction-can-remove-prerequisites-for-the-next-advance.md). To use a theorem we need to check that its assumptions hold. We can leave the proof available for criticism without requiring everyone who uses the theorem to study it.

As results build on one another, we expect the cost of reconstructing what still holds from searchable records to grow faster than the cost of maintaining and using explicit results. But what if every correction forces us to reopen most of the later work? Or what if, even after we divide the work as well as we can, combining the answers requires more distinctions at once than an agent can reliably handle?

We suspect a community of agents could sometimes go further along a chain of discoveries than an individual human practitioner with the same starting materials, programming tools and elapsed time. Both might eventually get stuck. [*The forgetful scientists*](./the-forgetful-scientists.md) explores the stronger question of whether accumulation could continue indefinitely.

### What makes explanations valuable?

A team learns to run software tests whenever the README changes. Why? The program that builds the package reads that file. When the team changes packaging programs, the explanation suggests an investigation the rule alone doesn’t: *which files does the new program read?*

We expect preserving explanations to pay especially well when conditions change repeatedly but some of the mechanism survives. Revising an explanation may take [fewer new observations than reconstructing it](../theory/revising-retained-theory-should-take-fewer-samples-than-reconstruction.md). And when several explanations fit, philosophy of science suggests a way to direct the next investigation: [what observation would distinguish them](../theory/competing-causal-theories-can-guide-distinguishing-experiments.md)?

## Organizing investigations: how a distinction became an instrument

Who decides what an AI agent remembers? Suppose you start a program that asks a model what it got wrong today and saves the answers. You decided to run the program. Did you decide which lessons it should keep?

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

A missing fact about a second route might make no difference to a count of systems with automatic admission. It could overturn a claim that people control every write. If we knew which conclusions depended on that claim, we’d have a reason to pursue this gap rather than a hundred others.

That suggests another use for a wiki. **How we organize what we already know may determine whether we recognize the importance of something we’ve just found.**

Consider a problem we encountered in thinking about precautions. If a publisher always replaces obsolete files before anyone requests them, how can we tell whether the precaution ever spared a reader an unreadable file? We were too quick to assume that someone, or a stand-in, would have to encounter the problem for us to find out.

Suppose the reader’s application reports exactly which formats it can open. We can sometimes tell that the old file would have failed *before* serving it. We still don’t know whether the reader would have abandoned the library. That distinction [narrowed our claim about what precautions prevent us from finding out](../theory/even-complete-records-may-not-show-that-we-were-too-cautious.md).

In isolation, the observation about file formats seems hardly worth recording. Put it beside the earlier claim and it’s a counterexample. Put it beside only the corrected claim and it looks redundant.

Could we organize more of our knowledge around questions, rival answers and what would make us change our minds? An agent might notice that a new finding reopens an old problem. It might originate an inquiry by spotting a doubtful assumption shared by several explanations. But if we favor ideas with obvious connections to existing work, what happens to ideas that open a new subject?

Sometimes a practical difficulty suggests a question nobody set out to answer. In a [pilot on ten documents](../theory/evidence/in-a-small-pilot-full-write-briefs-reduced-edit-drift.md), editors given the writer’s full brief broke fewer requirements than those given none. We now [keep a brief alongside some documents](../reference/adr/092-write-briefs-are-optional-sidecars-named-by-a-validated-pointer.md), including this one. Two editors stopped to ask a question. We counted that as failure under one scoring rule and left those cases out under another. What if asking was the right thing to do? How should an editor tell whether a writer has changed their mind or forgotten an earlier instruction?

Our [present difficulty](../theory/questions/what-gaps-remain-in-our-learning-loop.md) is choosing among more ideas than we can pursue. The person directing Commonplace reports that most of the explanations developed here began with his intuitions. Are agents missing fruitful ideas, or are we missing the significance of ideas they already propose?

It may pay to let a doubtful idea develop far enough to yield a prediction, an attempted use or an objection. A decisive objection can be a reason to reject an answer and spend *more* time on the question.

## What can more computation buy?

In [*The Bitter Lesson*](../sources/sutton-the-bitter-lesson-original-essay.ingest.md), Richard Sutton argues that approaches built around human knowledge of a domain have repeatedly lost out to general methods that exploit growing computation, notably search and learning. A wiki full of carefully chosen distinctions and hand-built procedures might look like a particularly ambitious way of repeating that mistake.

If each new field needs people to design its categories, judge every borderline case and decide when the categories have outlived their usefulness, faster computers won’t get us very far. But [how we discover a change and how we retain it](../theory/the-bitter-lesson-selects-production-methods-not-representational.md) are different questions. Computational search can produce an explanation or a program. Can it also improve the methods by which we decide which explanations and programs to keep?

In a [joint interview](../sources/sutton-javed-why-ai-models-stop-learning.ingest.md#quotes), Sutton points to the formation of concepts during training and wants that process to continue. Khurram Javed identifies a capability he sees missing in current systems: developing abstractions from experience, learning models of the world and planning with them. They give continual deep learning a central place in pursuing that capability.

We share the ambition. We suspect much of this intellectual development can take place outside the weights. Their diagnosis leaves that possibility open. Our examples don’t settle it either. An idea new to us may be familiar to the model, and a model that applies a distinction beautifully may never have proposed it or recognized its value.

**Our bet is that with the models and human hours fixed, more computation can keep improving what one generation of investigators passes on to the next.** Spending more time tracing one system may give us a better account of it. Improving the method could let a successor answer a harder question about a different system in the same time. Would that gain repay the work of developing and maintaining the method, including the human judgment spent on rejected alternatives?

We’d lower our expectations if successors soon stopped gaining ground or if a person still had to supply every crucial distinction.

## What if continued training is essential?

Suppose agents can apply our distinction between starting a process and approving its output whenever we explain it, but rarely notice for themselves when it matters. An index can help an investigator who knows what to look for. Who tells the investigator to look?

A concept acquired in training may influence a decision without anyone first having to [recognize the occasion and supply the concept](../theory/one-case-for-continued-weight-updates-rests-on-the-recurring-cost-of.md). Training also gives us a general way to calculate how changes in individual weights would affect a measure of error. We know of [no equivalent to backpropagation](../theory/credit-assignment-without-a-chain-rule-is-a-debugging-problem.md) for tracing a mistaken comparison to a faulty definition, a poor division of labor or a defect in the index.

Suppose further training proves essential for agents to recognize fruitful distinctions on their own. The problem changes. **What should a community teach its models, and what should it keep in a form its members can inspect and revise?**

Perhaps investigators could collect the cases that taught them to distinguish starting a process from approving its output, including the ones that fooled them. Those cases could help train a model to notice the issue in unfamiliar software. The community would still have reasons to keep an explicit account of what counts as approval, the disputed cases and the means to recalculate its comparisons when the definition changes. A stronger model might spare us a standing instruction without sparing us the need to say what we measured.

For rapidly changing ideas whose consequences we can trace and check, we’d invest first in better ways to criticize and revise explicit knowledge. Where stable lessons and disputed ones coexist, we suspect [combining training with explicit revisions](../theory/learning-in-several-forms-may-stay-competitive-as-compute-grows.md) will retain an advantage. That could be true even if progress with fixed models soon levels off.

Think of a discovery in your field that’s now routine to use. How much of the work went into educating investigators, how much into building instruments, and how much into finding a better way to express the idea? Understanding how those contributions fit together would help us organize research by people and agents alike.
