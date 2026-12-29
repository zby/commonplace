# The Commonplace research program

> Draft for discussion. We welcome [questions and criticism](https://github.com/zby/commonplace/discussions).

**Suppose we never trained another language model. Could AI agents keep getting better at doing research?**

Imagine giving a team of agents a problem today. We can keep bringing them observations, objections and new problems. But we leave it to them to decide what to investigate next and how to improve their methods. A year from now, could they show us what we missed in posing the original problem and teach us a better way to investigate it?

We suspect they could. The agents might all use the same language model in separate sessions. What would change between sessions would be the theories they developed, the evidence they collected and the software they wrote.

We have a separate bet about what happens if we *can* keep training. **Once models can reliably put a new research method to work from a written explanation, improving shared explanations and programs may contribute more to research progress than further training.** A team could benefit from that division of labor even if people still chose every question.

Why? Investigators make some decisions over and over, such as which cases to leave out of a study. What we know about making those decisions can change with every investigation. If we can put new advice to work at the moment of decision, we may get the benefit of several revisions in the time it takes to train and check a model once. How often we can do that at a cost worth paying is an open question.

[Commonplace](https://zby.github.io/commonplace/) is both a research project and the wiki and software we use to conduct it. Today people still direct much of the work. Even if both bets lose, we want more useful knowledge, with better reasons to trust it, for the human judgment we spend.

## What can one investigator leave another?

Khurram Javed and Richard Sutton argue that an agent has to [keep learning](../../sources/big-world-hypothesis.ingest.md) because the world is far more complex than any model it can build. We read their [discussion of concept formation](../../sources/sutton-javed-why-ai-models-stop-learning.ingest.md#quotes) as a case for continuing to update the model’s weights. How far could a community of agents get by developing new concepts in writing instead?

Here’s a concept we needed when we [compared agent memory systems](../../agentic-systems/comparisons/memory/agent-memory-landscape.md#admission-human-decisions-model-proposals-and-software-gates-differ). We read the code to find out who decides what goes into memory. We call that decision *admission*.

In **pi-self-learning**, you can ask an agent to reflect on a task it just finished. Suppose it saves five lessons. You chose to start the process. Did you choose which lessons to keep?

In **cass_memory_system**, the software can show you proposed additions to a permanent blocklist and ask whether to accept them. Here you do choose the content. Approving a batch and typing a rule yourself look different. Both establish human admission.

Now consider a third way to add content: importing a file. Suppose keeping the whole investigation in context leaves an agent too little room to examine the import code. It can start a fresh session with the distinction and the findings it checked. When it sees that a person ran the import command, it knows what to ask: *Who chose the contents of the file?*

Making room this way is ordinary context management. The harder question is whether an agent could [invent the distinction and recognize what it was good for](../../theory/questions/can-a-fixed-model-create-and-use-concepts-stated-outside-its-weights.md).

In cass_memory_system we couldn’t always tell who chose the imports. Putting *unknown* in the table for the whole system would have hidden both the human decision about the blocklist and the fact that software can save other entries automatically. So we kept [the evidence and the gaps separately for each way of adding content](../../reference/adr/107-classify-memory-by-scoped-findings.md).

That choice made a research instrument possible. One verified example establishes that a system *can* save content automatically, however little we know about imports. Our software can list systems where we found automatic admission and systems where we found human admission. To find systems that support both, take the intersection.

Across [225 analyses grounded in source code](../../agentic-systems/comparisons/memory/agent-memory-landscape.md#strong-existence-counts-by-axis), we found strong evidence of at least one automatic route in 221 and at least one human decision in 63. Only three analyses reported complete coverage of admission. We could say a great deal about what was possible and very little about how many systems relied *only* on automatic admission.

**The software is part of the knowledge we’ve accumulated.** It applies a rule about what one example establishes. People and agents built the instrument together. We don’t know whether agents would have invented the distinction or seen its value on their own.

## What did we decide for the agents?

Here’s a question the lists can’t answer. **Can software undo a decision you approved without asking you again?**

A system on both lists might let you approve a blocklist and automatically save lessons somewhere else. We want to follow the *same rule* through two decisions.

Imagine extending the study. We have complete histories for a million approved rules, including who made each edit. An agent writes a program that follows the links between versions back to the most recent approval. In 200 cases the wording now differs because software edited the rule without fresh approval.

We put a decision in the study plan: send those 200 pairs of texts for review. The other 999,800 can wait.

An agent reads the first two pairs. “Ask before sending” has become “Send without asking.” That’s an override. In the next pair, “Ask before sending” has become “Ask before you send.” The program counted both.

The agent proposes a better test. *Can you give an example of an action the new instruction permits that the approved one forbade?*

Imagine the team inventing more tests, finding counterexamples among the pairs and passing the best tests on to future investigators. It could improve on every round without asking us a single question.

**We chose the 200 pairs.**

## What happened to the other 999,800?

Take a rule we set aside. You approved “Ask before sending email.” Every word is still there. This morning the software added “Send routine replies without asking” and gave it higher priority.

Our program gave the right answer. It let us skip exactly the case we needed to see.

Suppose the first investigators left their successors the reason they were tracing revisions. They wanted to know whether a person could lose control over what an agent was allowed to do. With that purpose in view, a successor has a reason to ask whether a new permission always leaves a trace in the rule it overrides.

Now follow the same *action* through two versions of the whole rulebook. Pick a routine reply. Would sending it have required your permission yesterday? Does it today?

The team could leave behind a corrected count. It could also leave an explanation of how the investigation went wrong: *We looked for a change in one record. What we cared about was a change in its effect. Other records help determine that effect.*

Would anyone think to use that explanation in a different investigation?

## Who changes the way we investigate?

We don’t know. We do have an example of an earlier discovery helping with a different decision, and we know who made that decision.

Back in the real memory study, we had found a way to keep uncertainty attached to each finding. Later, two investigations stopped without publishing because some issues remained unresolved. Should one local uncertainty hold up an otherwise useful report?

We could publish the report with a warning at the top. But the next agent compiling a comparison might extract just the value it needed. The warning would stay behind.

Our [publication policy](../../reference/adr/109-publish-analyses-with-declared-limits.md) drew on the earlier design. For a disputed value to appear in a published comparison profile, the uncertainty had to travel with the value itself. Otherwise the issue blocked publication.

A person chose that policy. The decision record explains what made the policy possible. At the time, no model run had yet tried it.

**Could agents take over the part we played?** Could they notice that withholding a whole report and publishing an unqualified value both lose something important? Could they devise a third option, try it and decide what to do when it too falls short?

In [*The Bitter Lesson*](../../sources/sutton-the-bitter-lesson-original-essay.ingest.md), Sutton argues that search and learning win in the long run because they can keep exploiting more computation. In our imagined study, agents could search for counterexamples by varying the surrounding rules while holding the approved one fixed. But if a person has to suggest looking outside the approved rule, we still depend on that person for the decisive idea.

Why suspect agents could supply that idea? We’ve seen agents [question whether an argument addresses the claim its source actually makes](../../reference/case-studies/who-reconsidered-the-two-concept-formation-notes.md) when asked to reconsider drafts. Could they turn that same criticism on a study plan without a special invitation? Our plan rests on a claim: every override changes the approved words. Once an investigator makes that claim explicit, the same search for counterexamples that helped test a rule can also test the method for finding rules. The hard part is recognizing which assumption deserves that effort when every check we gave the team passes.

That’s the loop we want to close. Agents would develop and criticize theories about how they investigate, just as they do about what they investigate. Their discoveries would change [which questions they pursue next](../../theory/questions/what-gaps-remain-in-our-learning-loop.md). The challenge from *The Bitter Lesson* is whether more computation can help them find and challenge more consequential assumptions without people having to point each one out.

## Would further training matter more?

Go back to the moment we wrote down which cases would go to review. Here’s a practice the team could introduce. Whenever investigators record a decision to set cases aside, ask:

**Why would every event we care about have left the trace we searched for?**

An edit to the wording must change the wording. A loss of control need not.

The next team need never have heard of our rulebook study. The software that records the study plan can ask the question at the right moment. If it wastes people’s time on obvious cases, the team can narrow the instruction and try the revision on the next study.

This is why we’re interested in decisions that recur even as our advice changes. We can reuse the occasion for asking a question while revising the question itself.

For a step we can specify exactly, like tracing a rule back to its last approval, we can ask how many times we’ll use it before it changes. Suppose a note is cheapest to prepare, a program is cheapest to run and training falls between them on both counts, all at equal reliability. If the program pays for itself against the note before training does, [training gets no turn as the cheapest option](../../theory/cheap-programs-can-leave-no-range-of-uses-where-training-is-cheapest.md).

Judging an investigator’s reason for excluding cases is a different matter. A prompt can arrive on time and get a terrible answer. Training might improve the answer across thousands of studies. It might also help an agent catch a mistake made before anyone records an exclusion, when the team quietly substitutes an easier question for the one it set out to answer.

**The faster we replace our tests, the more often we may need the ability to criticize them.** That ability might repay training even if none of the individual tests would.

Our bet rests on what a better starting model can already do. If it can find a counterexample once someone states the assumption, a small change to the study plan can put that ability to work across many teams. We suspect that increasingly often the missing ingredient will be knowing what to ask and when. If better models still need substantial training to answer well, or if most crucial decisions pass unnoticed, we’d expect much less from changing the plan.

## Which loss would hurt more?

Counting discoveries in notes and programs tells us little about what made them possible. Instead, start three teams with the same model, library and tools. All can use scratch space during an investigation. Change only how they can carry new methods into later investigations.

- One team can update both its model and its shared notes and programs.
- One can revise its notes and programs but must keep the model fixed.
- One can train its model but must keep the starting library and tools fixed.

Give each the same time, computation and human help. A team that saves time on training can spend it investigating more cases. A team that saves time maintaining procedures can spend it training. Ask which new conclusions survive independent scrutiny and prove useful in further work.

[Having both options](../../theory/learning-in-several-forms-may-stay-competitive-as-compute-grows.md) might beat having either alone. Our stronger prediction is that as starting models improve, losing the ability to revise shared notes and programs will hurt more. We could be wrong about that even if agents learned to direct their own research.

## Where would you stop the story?

Our human-directed studies haven’t shown that agents can take over the direction of research. Here’s one place we could start. Give an agent both versions of the whole rulebook, the histories, the program and our reason for building it. Stop just where we’ve narrowed the search to 200 pairs. Don’t supply the question about exclusions.

**Would the agent think to ask what we might have missed in the other 999,800?**

If across varied studies agents kept improving tests inside the limits we set and questioned those limits only when prompted, that would count against our first bet. One success would still leave the harder question.

**Which investigation would the agent change next, without waiting for us to point out the resemblance?**
