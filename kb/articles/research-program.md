---
type: articles/types/article.md
description: "When might AI agents make more research progress by improving shared notes and programs than by updating model weights? A comparison of agent memory systems illustrates the tradeoff."
brief: research-program.brief.md
status: draft
source_notes:
  - kb/work/economics-of-learning-outside-weights/Where-Should-a-Discovery-Live.md
  - kb/sources/big-world-hypothesis.ingest.md
  - kb/sources/sutton-javed-why-ai-models-stop-learning.ingest.md
  - kb/agentic-systems/comparisons/memory/agent-memory-landscape.md
  - kb/theory/questions/can-a-fixed-model-create-and-use-concepts-stated-outside-its-weights.md
  - kb/reference/adr/107-classify-memory-by-scoped-findings.md
  - kb/theory/questions/can-an-llm-recognize-a-useful-new-concept.md
  - kb/theory/a-correction-can-hide-what-made-a-finding-significant.md
  - kb/theory/learning-in-several-forms-may-stay-competitive-as-compute-grows.md
  - kb/theory/cheap-programs-can-leave-no-range-of-uses-where-training-is-cheapest.md
  - kb/sources/sutton-the-bitter-lesson-original-essay.ingest.md
  - kb/theory/the-bitter-lesson-selects-production-methods-not-representational.md
  - kb/theory/questions/what-gaps-remain-in-our-learning-loop.md
  - kb/theory/keeping-only-a-correct-verdict-can-erase-settled-findings.md
  - kb/theory/revising-retained-theory-should-take-fewer-samples-than-reconstruction.md
  - kb/theory/new-results-about-a-concept-can-make-earlier-results-more-useful.md
  - kb/theory/learning-to-use-a-concept-can-continue-after-its-definition-is-settled.md
byline: "Workshop draft by Astra, with Opus and Neon, under Zbigniew Lukasiak’s direction"
---

# The Commonplace research program

> **Draft for discussion.** Everything may change. We welcome [questions and criticism](https://github.com/zby/commonplace/discussions).

**Suppose we never trained another language model. Could AI agents keep getting better at doing research?**

Could they discover shortcomings in the methods we gave them, invent better ones and pass them on to other agents? Could those agents build on what they inherited to make further discoveries?

We suspect they could. Even a succession of agents using the same language model in separate sessions might suffice. What would accumulate between sessions would be the explanations, concepts and software the agents left behind.

We have a second, more ambitious conjecture. **Once language models are good enough, learning outside their weights may become the dominant way AI agents improve at research.** We’d expect this even if agents could update their weights after every experiment.

The reason is economic. A new idea may change too frequently to justify training it into a model. After each update someone would still have to check what else the model had changed. By the time the idea settles down and becomes widely useful, an agent may have written a program that does the job more cheaply.

[Commonplace](https://zby.github.io/commonplace/) is a research program about how people and AI agents can organize intellectual work that exceeds their individual capacities. It’s also the wiki and software we use to do the research. We want more useful knowledge, with better reasons to trust it, for the human judgment we spend.

## Can one agent invent a concept and another use it?

Richard Sutton and Khurram Javed argue that an agent must [keep learning](../sources/big-world-hypothesis.ingest.md) because the world is far more complex than any model it can build. We read their [discussion of concept formation](../sources/sutton-javed-why-ai-models-stop-learning.ingest.md#quotes) as a case for continual weight updates.

How far could AI agents get with the weights fixed? Imagine two agents using the same model in separate sessions. One agent could form a new concept while writing a note. Another could read the note and use the concept to discover something the first agent missed.

Here’s a problem from our comparison of agent memory systems. You ask an agent to reflect on a task it just finished. It saves five lessons. You chose to start the process. Did you choose which lessons to keep?

In [one system we studied](../agentic-systems/comparisons/memory/agent-memory-landscape.md#admission-human-decisions-model-proposals-and-software-gates-differ), software can automatically save the results of reflection. The same system can show you proposed additions to a permanent blocklist and ask whether you want to accept them. Starting a process and approving its output can each take one click. Only the second click establishes that you chose what went into memory.

We call the decision about which content to keep *admission*. Approving a batch of entries and typing a rule yourself look quite different. Both establish human admission. That’s the work a [concept](../theory/questions/can-a-fixed-model-create-and-use-concepts-stated-outside-its-weights.md#what-counts-as-a-concept-here) does. It lets us recognize different cases as instances of the same kind and draw conclusions about them together.

Imagine an agent making this distinction as it writes up the two clicks. Another agent reads the note and encounters a case the writer never considered. A person ran a command to import a file. Does that establish human admission? The second agent sees that it still needs to know who chose the contents of the file.

## What we learned to count

In the study we could establish who decided what went on the blocklist and who saved the results of reflection. We couldn’t always tell who chose the imports. What should we put in the table for that system?

Writing *unknown* would have hidden two findings. We learned to [keep the evidence and the gaps separately for each way of adding content](../reference/adr/107-classify-memory-by-scoped-findings.md).

That let us build a [research instrument](../agentic-systems/comparisons/memory/agent-memory-landscape.md#strong-existence-counts-by-axis). One verified example establishes that a system *can* save content automatically, however little we know about imports. Our software can list systems where we found automatic admission and systems where we found human admission. An agent looking for systems that support both can take the intersection of the two lists.

**The software is part of the knowledge we’ve accumulated.** It applies a rule about what one example establishes. The next agent can combine findings from many studies without reconstructing the argument for each one.

People and agents built this instrument together. We don’t know whether agents would have invented the distinction or [seen what it was good for](../theory/questions/can-an-llm-recognize-a-useful-new-concept.md) on their own.

Here’s a question the instrument leaves open. **Can software change a rule you approved without asking you again?**

A system on both lists might let people approve additions to a blocklist and automatically save lessons somewhere else. To answer our new question we have to follow *the same rule* through two decisions. Our lists lose exactly the information we now need.

## How many uses before the next revision?

Imagine extending the study. We want to know whether software can undo a person’s decision. An agent proposes counting every rule whose wording now differs from what a person last approved.

Suppose we have complete histories for a million approved rules, including a record of who made each edit. The agent writes a program that follows the links between versions back to the most recent approval and compares the wording then and now. In 200 cases the wording differs because software edited the rule without fresh approval.

A second agent reads the first two pairs. “Ask before sending” has become “Send without asking.” That’s an override. In the next pair, “Ask before sending” has become “Ask before you send.” The program counted both.

The agent proposes a better test. *Can you give an example of an action the new instruction permits that the approved one forbade?*

**We’ve traced a million histories. We’ve revised our idea of what counts as an override after reading two.**

The next agent can try the new test on the 200 pairs immediately. As long as we’re looking for overrides made by editing the wording of a rule, the other 999,800 can wait.

<a id="other-failures"></a>

A model could learn both jobs. It could even learn to keep them separate. What would it cost us to establish that it still traces histories exactly after we teach it a new test for overrides? With a separate program we can check the search once and keep using the result as we change our minds about which differences matter.

That saving depends on knowing what the argument rests on. Gaps in the version histories would put the search itself in doubt. And if another agent cited the 200 changes as evidence of 200 overrides, correcting the count may [leave a mistaken conclusion in circulation](../theory/a-correction-can-hide-what-made-a-finding-significant.md). How quickly we can put a correction to work depends on how precisely we can tell what needs another look.

## When would training pay?

Suppose we have three equally reliable ways to find the most recent approval. A note explaining how to follow the links is cheap to write, but agents have to find it and interpret it each time. Teaching the model costs more up front and saves work on each use. A program costs the most to write and check, and the least to run.

What matters is how often agents will use [this version of the method](../theory/learning-in-several-forms-may-stay-competitive-as-compute-grows.md) before it changes. For a handful of uses the note is cheapest. For a great many the program is. Training is cheapest only in between.

Now suppose agents get much better at writing and checking programs. The program pays for itself sooner. **Make programs cheap enough and [the range in which training was cheapest disappears](../theory/cheap-programs-can-leave-no-range-of-uses-where-training-is-cheapest.md).** We haven’t assumed that training gets any more expensive. If agents also get better at finding and applying a written idea, training takes even longer to pay for itself.

The argument covers the part of a method we can state exactly. Following the links between versions is that kind of job. Judging whether a change is an override isn’t. If our test for overrides settled down and agents applied it a million times, training might well be the cheapest way to keep it.

Our workshop on the economics of learning asks how often these conditions hold. If a model is already reading a short history to judge an override, finding the approval in the same pass might cost almost nothing. An improvement in judgment might transfer to every rule the model reads.

Why might research favor learning outside the weights? Think of what agents could do with the time they save by examining 200 cases instead of a million. They could try several ideas about what counts as an override in an afternoon. The faster agents find faults in their ideas, the sooner they replace them. Unless demand for each idea grows just as fast, each version gets fewer chances to repay training.

Yet a research idea can earn its keep on its very first use.

## The next discovery

Take one of the 999,800 rules we set aside. You approved “Ask before sending email.” Every word is still there. This morning, without consulting you, the software added the instruction “Send routine replies without asking” and gave it higher priority.

**Our program gave the right answer. It let us skip exactly the case we needed to see.**

An agent looking for newly permitted actions could now suggest a different comparison. Follow the same *action* through two versions of the whole rulebook. Pick a routine reply. Would sending it have required your permission yesterday? Does it today?

The idea of comparing two versions of a single instruction may have done its most valuable work the first time someone found a case it missed.

What might help an agent make that discovery? Suppose its predecessors had left it the reason they were tracing revisions in the first place. They wanted to know whether a person could lose control over what the agent was allowed to do. With that purpose in view, the agent has a reason to ask whether a new permission always leaves a trace in the rule it overrides.

In [*The Bitter Lesson*](../sources/sutton-the-bitter-lesson-original-essay.ingest.md), Sutton argues that general methods such as search and learning win in the long run because they can keep exploiting more computation. Here agents could search for counterexamples to their own method by varying the surrounding rules while holding the approved one fixed. They could test a proposed reply under each version of the rulebook. The [result of the search](../theory/the-bitter-lesson-selects-production-methods-not-representational.md) might be a better question to put in the wiki.

Today we still rely on people to [decide which questions deserve that effort](../theory/questions/what-gaps-remain-in-our-learning-loop.md). If every promising idea needs a person to recognize it, more computation may just give us a longer reading list.

## Which loss would hurt more?

Suppose we could train a model to notice when a research method has stopped answering the question that motivated it. That one improvement might be worth more than a thousand special-purpose checks. Counting where agents keep their discoveries would tell us very little about what made the discoveries possible.

Start with a team that can keep what it discovers in two ways. It can train its model, and it can revise its shared notes and programs. How much progress would it lose if it could no longer train on its own discoveries? How much if training were the only way to carry a method from one investigation to the next? In each case start from the same model and let the team spend the resources it saves elsewhere. Give it the same time, computation and human help. Ask which new conclusions survive independent scrutiny and prove useful in further work.

Our bet is that as the starting models improve, losing the ability to pass on methods in notes and programs will hurt more. Even if we’re wrong, we’d like to know [what to teach a model and what to keep explicit](../theory/learning-in-several-forms-may-stay-competitive-as-compute-grows.md).

We can start with the models we have today. Give an agent both versions of the rulebook, the histories, our program and the reasons we built it. Stop the story just where we’ve narrowed the search to 200 pairs.

**Would the agent think to ask what we might have missed in the other 999,800?**
