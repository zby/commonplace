---
type: articles/types/article.md
description: "How agent memory leads Commonplace to study where to invest in continual learning, when to preserve results rather than reconstruct them, and which research ideas to pursue."
brief: research-program.brief.md
status: draft
source_notes:
  - kb/notes/are-searchable-raw-logs-enough-for-agent-memory.md
  - kb/theory/what-an-agent-knows-should-predict-which-indexes-improve-recall.md
  - kb/sources/sutton-the-bitter-lesson-original-essay.ingest.md
  - kb/theory/the-bitter-lesson-selects-production-methods-not-representational.md
  - kb/sources/niklaus-evolve-the-harness.ingest.md
  - kb/theory/evidence/niklauss-harness-loop-relied-on-an-outer-human-reflective-loop.md
  - kb/theory/credit-assignment-without-a-chain-rule-is-a-debugging-problem.md
  - kb/sources/sutton-javed-why-ai-models-stop-learning.ingest.md
  - kb/theory/shorter-learning-loops-can-accelerate-discovery.md
  - kb/theory/one-case-for-continued-weight-updates-rests-on-the-recurring-cost-of.md
  - kb/theory/learning-in-several-forms-may-stay-competitive-as-compute-grows.md
  - kb/theory/competing-causal-theories-can-guide-distinguishing-experiments.md
  - kb/theory/questions/can-we-fix-an-llms-mistake-once-and-for-all.md
  - kb/theory/evidence/in-a-small-pilot-full-write-briefs-reduced-edit-drift.md
  - kb/reference/adr/092-write-briefs-are-optional-sidecars-named-by-a-validated-pointer.md
  - kb/articles/the-forgetful-scientists.md
  - kb/theory/abstraction-can-remove-prerequisites-for-the-next-advance.md
  - kb/theory/scaling-absorbs-scaffolding-at-fixed-difficulty-not-at-the-frontier.md
  - kb/theory/checking-retained-results-trades-cost-against-reliance-risk.md
  - kb/theory/model-upgrades-obsolete-notes-by-function-rather-than-uniformly.md
  - kb/theory/first-principles-reasoning-selects-for-explanatory-reach-over.md
  - kb/notes/what-does-a-learning-system-gain-by-retaining-a-theory.md
  - kb/theory/llm-recompute-cost-inverts-the-store-vs-recompute-default.md
  - kb/theory/revising-retained-theory-should-take-fewer-samples-than-reconstruction.md
  - kb/theory/known-target-discovery-benchmarks-show-reachability-not-discovery.md
  - kb/theory/automated-synthesis-is-missing-good-oracles.md
  - kb/theory/even-complete-records-may-not-show-that-we-were-too-cautious.md
byline: "Workshop draft by Astra, with Opus and Neon, under Zbigniew Lukasiak’s direction"
---

# The Commonplace research program

> **Draft for discussion.** Everything may change. We welcome [questions and criticism](https://github.com/zby/commonplace/discussions).

**Commonplace is a research program about how people and AI agents can organize open-ended knowledge work.** Because we can’t anticipate all the problems worth solving, we can’t fully specify in advance the knowledge and methods we’ll need to solve them.

Our practical question is this: **how can we produce more useful knowledge, with better reasons to trust it, for a given amount of human judgment?**

Suppose we ask an agent to review a research paper. Checking its findings might take as much human judgment as reviewing the paper ourselves. What if we catch more serious errors but also need more human judgment? Our objective tells us what to weigh, but not whether the extra work is worth it.

What makes AI agents particularly interesting for open-ended work is that we can ask them to do things we don’t know how to specify algorithmically. For example, we can ask an agent to find a weakness in the following argument:

> Our new review procedure found twice as many errors. It must be better.

The agent asks whether we reviewed more documents. We tell it the number was the same. Now it accepts the conclusion.

**Twice as many errors out of how many?** If the documents contained twice as many errors to begin with, we caught exactly the same fraction. The agent missed the denominator.

An information retrieval researcher might ask, *Did recall improve?* A doctor whose new screening procedure detects more cases faces the same question: *Did sensitivity improve?* In both fields we want to know whether we found a larger fraction of what was there.

What would it take to [correct the agent’s mistake once and for all](../theory/questions/can-we-fix-an-llms-mistake-once-and-for-all.md)? We’d like it to recognize the missing denominator even when the subject changes from document review to medical screening.

**Our first thought was to give agents a memory.** If we could explain the mistake once, perhaps agents could use that explanation whenever they encountered a similar problem.

But a project can accumulate far more knowledge than an agent can read in one session. Even if we wrote an excellent explanation of the mistake, what would lead an agent investigating medical screening to consult a note about document review?

Giving agents a memory leaves us with another problem: **how should we organize what they remember?**

We had to [choose how to organize our own work](../theory/theory-and-capacity-building-make-the-same-kind-of-commitment.md) before we knew which way would work best. Even to compare different approaches, we needed somewhere to record what we tried, what happened and why we changed our minds. We chose a shared wiki: a collection of linked pages that people and agents can both read and edit. The record of our investigations is also part of our agents’ memory.

What attracted us was how little we had to decide in advance. Once we notice what document review and medical screening have in common, we can write a page about comparing detection methods, using the exchange about document review as an example. An agent following a link from our page on screening tests can now find a lesson from a field it had no reason to look up.

Another investigator might notice something quite different about that exchange. The agent accepted our conclusion as soon as we answered its first objection. Does it often do that? She can link to the same exchange from a page comparing cases in which agents stopped criticizing an argument too soon.

Both investigations can draw on the same material. We didn’t have to anticipate either use when we recorded the conversation.

Sometimes [searching past sessions](../notes/are-searchable-raw-logs-enough-for-agent-memory.md) is enough. Sometimes a sentence and a link are all the organization we need. When a need recurs, we can [build an index](../theory/what-an-agent-knows-should-predict-which-indexes-improve-recall.md). For example, if investigators often ask whether we’ve already ruled out a proposal, we can keep an index of decisions.

**We’ve committed to using a shared wiki for our investigations.** How widely we can recommend one is an open question. We hope shared wikis can become as natural a starting point for organizing knowledge work as relational databases are for organizing application data.

## Where should we invest in continual learning?

**Writing something down doesn’t guarantee that it will change what an agent does.** Suppose we add a checklist to our wiki page about comparing detection methods and give it to agents whenever they review such a comparison. We add the question “Out of how many?” Now it reaches the agent reviewing a screening study even if the agent never looks up the original discussion.

We say the system *learns* when a change it retains alters what it does later. Revising the checklist can do that without changing the model’s weights. Whether the work improves is a separate question.

**A document written to explain a method can also help implement it.** A programmer who reads about a new algorithm usually has to translate it into code before the program can use it. We can give an agent the very document that explains how to criticize a comparison and ask it to conduct the review.

When each review gives us a reason to rethink our advice, we can inspect and revise the checklist before the next review. But every item on the checklist takes some of the reviewer’s attention. Would it be better to train the model to ask the question without being reminded?

We have two reasons to investigate how agents can improve written guidance. One concerns where to invest today. The other concerns what will still be worth doing as more computation becomes available.

**1a. Greater returns today.** For much of open-ended knowledge work, we suspect that investing in better methods of acquiring, criticizing and reorganizing explicit knowledge will yield greater returns than investing the same resources in better methods of updating model weights.

**Does this run counter to the Bitter Lesson?** In his essay [*The Bitter Lesson*](../sources/sutton-the-bitter-lesson-original-essay.ingest.md), reinforcement learning researcher Richard Sutton singles out search and learning as methods that can keep taking advantage of more computation. If every improvement to a wiki depends on a person figuring out what to write, how much will more computation help?

That objection applies to much of what we do in Commonplace today. People still identify lessons worth keeping and decide which changes to accept. But [how we discover what works is a different question from how we record it](../theory/the-bitter-lesson-selects-production-methods-not-representational.md). An agent could propose revisions to our checklist, try them on arguments with known flaws and keep the revisions that help reviewers catch more of them.

In [Joel Niklaus’s experiment](../sources/niklaus-evolve-the-harness.ingest.md), an automated process searched for improvements to the code around a fixed model. [People helped steer and repair the process](../theory/evidence/niklauss-harness-loop-relied-on-an-outer-human-reflective-loop.md). On previously unseen legal tasks, the share of grading criteria met rose from 63.4% to 80.1%, though the system solved only 5% of tasks in full. Would the same approach work as well for written guidance as for code? And what would the same investment in training have achieved?

We’d favor explicit knowledge when the lesson from one investigation becomes the subject of the next. Suppose we try our new checklist on the original argument. The agent still asks how many *documents* we reviewed. Now we can see the ambiguity in our own advice. Would it help to ask instead, “What fraction of all the errors did each procedure catch?”

We can try the revised instruction without waiting to retrain the model. When the result of one experiment suggests the next, [shortening the time between experiments can accelerate discovery](../theory/shorter-learning-loops-can-accelerate-discovery.md).

**The case for training** starts with our medical screening example. A model trained to ask about the denominator might do so without the checklist. For a stable rule applied thousands of times, the [recurring cost of finding and interpreting the rule](../theory/one-case-for-continued-weight-updates-rests-on-the-recurring-cost-of.md) could outweigh the cost of training.

Training has another advantage. Given a training example and a measure of error, backpropagation tells us how sensitive that measure is to small changes in each weight. We can use that information to adjust the weights. We still have to decide which examples to use and what to count as an error.

Suppose we agree that an agent missed a flaw in an argument. Should we revise the checklist, the explanation behind it or the instructions that tell the agent when to consult it?

Working out which parts of a system contributed to an outcome is called *credit assignment*. We know of [no equally general method](../theory/credit-assignment-without-a-chain-rule-is-a-debugging-problem.md) for tracing a failure through thousands of interacting instructions, records and checks.

There may also be limits to what agents can discover without further training. In a [discussion of continual learning](../sources/sutton-javed-why-ai-models-stop-learning.ingest.md#quotes), Sutton and his fellow researcher Khurram Javed argue that models need to keep updating their weights to continue forming new concepts. Could a community of agents using fixed models discover a useful distinction and teach it to their successors through examples and explanations?

**TODO:** What observation would distinguish forming a new concept from recognizing one the model already had?

**1b. Persistent complementarity.** A [stronger model might no longer need](../theory/model-upgrades-obsolete-notes-by-function-rather-than-uniformly.md) a reminder to check the denominator. But suppose we’re still working out which findings count as serious errors. We might change that rule three times in a week. How often will we use each version before we replace it?

We suspect that [combining training with revisions to instructions or code will retain an advantage](../theory/learning-in-several-forms-may-stay-competitive-as-compute-grows.md). Training can pay for itself over thousands of uses. For a rule we expect to revise tomorrow, changing a sentence may still be cheaper. As some rules settle, new investigations give us others to reconsider.

These predictions can come apart. Improving training might give us the greatest return today while the best systems still learn some lessons in writing. Or improving our checklists might give us the greatest return today even if training eventually replaces them.

**How would we tell?** To test the first prediction, suppose two teams start with the same system for reviewing research papers. Both can learn from each new round of reviews. One invests in improving how it trains the model on that experience. The other invests in turning mistakes into guidance that reviewers can test and revise.

We’d give the teams comparable development budgets. We’d follow them through many reviews, because an expensive investment in training may take time to pay off. When both teams start reviewing papers from an unfamiliar field, which catches a larger share of the serious errors? We’d count the computation and human judgment spent on reviews and on checking the findings. After each missed error, how much human judgment does each team need to diagnose the failure and decide what to change?

We’d reconsider the case for greater returns today if the team investing in training consistently caught a larger share of the serious errors without using more computation or human judgment. That would have to hold even in fields where reviewers often rethink earlier lessons.

If one team catches more serious errors but needs more human judgment, neither wins outright. We could give both teams the same number of expert hours and the same computing budget, limit false alarms, and ask which team catches more serious errors. A different budget could give a different answer.

To test persistent complementarity, we’d change what the systems can retain between reviews. One could update only weights, another only instructions or code, and a third could do both. We’d repeat the comparison at several larger computing budgets, keeping expert hours and the limit on false alarms fixed. We’d choose reviews that still call for both familiar checks and frequent revisions. If combining the two ways of learning failed to yield a meaningful gain over either alternative at any of those budgets, we’d reconsider the prediction of persistent complementarity.

## How much of the past must we reconstruct?

Even if we never update a model’s weights, we still have a choice. Which parts of the work should the next investigator have to do again?

A mathematician may spend years discovering a proof that another mathematician can understand in a week. But even a week would be a considerable expense if everyone who used the theorem had to read the proof.

An index helps us find the proof. A good exposition helps us follow it. **A theorem we have grounds to accept can spare us the trouble of reading the proof altogether.**

Suppose we use ten such theorems to prove a new one. Our proof must establish that the assumptions of all ten hold where we use them. Someone applying *our* theorem needs to check only that its assumptions hold in the new case. The work of checking those ten applications can serve everyone who uses our result.

This is one sense in which **abstraction is a form of compression**. A few lines stating a theorem can stand in for hundreds of pages of reasoning. We can keep the proofs available for criticism without requiring every mathematician to study them.

What if following all those proofs would take longer than a mathematician’s lifetime? Now the question is whether the next discovery is possible at all. Even if preparing results for others to use costs the community more work in total, it may bring the next step within one investigator’s reach.

Our companion essay, [*The forgetful scientists*](./the-forgetful-scientists.md), asks whether agents can keep making discoveries once the work they build on exceeds what any one agent can reconstruct in a session.

**Would larger context windows make abstraction less important?** Perhaps for some problems. We don’t know how much context we need to solve the problems we already face, and [we expect our ambitions to grow with our capabilities](../theory/scaling-absorbs-scaffolding-at-fixed-difficulty-not-at-the-frontier.md). The two advances may complement each other: larger contexts let us consider more material at once, while better abstractions let us [build on more knowledge than we can consider at once](../theory/abstraction-can-remove-prerequisites-for-the-next-advance.md).

Suppose all the evidence an agent needs is in the logs of earlier investigations, but it won’t fit in one context window. The agent might work through the logs in stages, recording intermediate conclusions as it goes.

**[Why discard that work](../notes/are-searchable-raw-logs-enough-for-agent-memory.md#logs-alone-make-the-agent-repeat-its-work) at the end of the investigation?** The next investigator may need the same intermediate results to answer an entirely different question.

Here the question is economic. If the agent has to work out those results anyway, [what extra work would it take to make them reusable](../theory/llm-recompute-cost-inverts-the-store-vs-recompute-default.md#what-does-it-cost-to-keep-work-already-done)? A later investigator might find a conclusion in seconds yet spend hours working out whether to trust it. Which assumptions did it depend on? Who checked them? Did later findings overturn it?

We could leave each investigator to reconstruct those answers from the logs. Or we could maintain an account of what we know and the conditions under which others can rely on it.

**Our second conjecture.** In investigations where new discoveries build on earlier ones, the cost of repeatedly reconstructing what we know will grow faster than the cost of maintaining and using an up-to-date account of it.

Why should reconstruction become relatively more expensive? Checking one result may send us back to several earlier investigations, each with its own dependencies. As in the proof, we’d like to establish once what follows under stated conditions, so the next investigator can check just those conditions. The history behind a result can then grow much faster than the work of applying it.

Of course, the library grows too. We have to find the right account and [check that it still holds](../theory/checking-retained-results-trades-cost-against-reliance-risk.md). If a change to one assumption forces us to revisit dozens of later conclusions, upkeep alone could consume the savings.

There’s also a benefit to working things out afresh. Different sessions of the same model can produce different explanations of the same evidence. Repeating the search might turn up a better one, though we have to count the work of judging the alternatives.

To test our conjecture, we’d compare two costs at successive stages of an investigation:

- **Reconstruction:** working out again from the logs which earlier results still hold and why.
- **Reuse:** preparing results for others to use, finding them, checking them and keeping them current.

We’d require equally reliable conclusions and exclude from both costs the work the original investigation required in any case.

We predict that the ratio of reconstruction cost to reuse cost will rise. Suppose reconstruction costs twice as much as reuse at every stage. Keeping the account would pay off, but the ratio would stay constant. Our prediction would be wrong.

**TODO:** Specify how to count the cost of preparing a result once when investigators reuse it at several stages.

## What makes explanations valuable?

What belongs in the account we leave for the next investigator? A rule can tell us what to do without telling us why it works.

Suppose a team skips software tests when an edit changes only documentation. Then a change to the README breaks the build. The program that assembles the software package reads that file.

The team could **remember the exception**: run the tests when the README changes. It could also **remember the reason**: a documentation file can affect the build if the packaging program uses it.

When the team switches packaging programs, the explanation suggests a question the exception doesn’t: *which files does the new program read?* One look at its configuration might tell us to test changes to three other files before we’ve seen a single build fail.

We expect explanations to earn their keep especially when investigators repeatedly have to adapt earlier results to new circumstances. They might [need fewer new observations](../theory/revising-retained-theory-should-take-fewer-samples-than-reconstruction.md) or spend less time deciding what to observe. But a capable agent might check the configuration given just the README exception.

To test [what the explanation adds](../notes/what-does-a-learning-system-gain-by-retaining-a-theory.md), we could give two groups the same rule about the README and tell only one why the rule worked. If the savings across successive changes rarely cover the work of writing, checking and revising the explanations, we’d reconsider.

**We don’t yet understand how compression, abstraction and explanation are related.** A theorem can spare us a long argument. A single principle can also explain a collection of facts we used to learn separately. And it may tell us [what to expect in circumstances nobody considered](../theory/first-principles-reasoning-selects-for-explanatory-reach-over.md) when developing it.

When an explanation lets us replace a long list of facts with a short account, what makes that possible? Is it also what helps us discover something new?

## Why we study science

Science gives us some of the most striking examples of explanations that both organize existing knowledge and lead to new discoveries. It also gives us centuries of experience in organizing the work of producing, criticizing and improving those explanations.

A scientist today can use an explanation proposed centuries ago and can still challenge it. With AI agents, we face a similar challenge every time a fresh session starts: how can the next investigator build on earlier work without taking its conclusions for granted?

We turn to philosophy of science for help in formulating the problems we investigate. When several explanations fit the same observation, for example, we can ask [what further observation would distinguish them](../theory/competing-causal-theories-can-guide-distinguishing-experiments.md).

**Why did the agent miss the denominator?** Perhaps it treats equal document counts as sufficient for a fair comparison. Or perhaps it’s more likely to agree with us once we’ve answered its first objection. That could be an instance of *sycophancy*, a tendency to favor the user’s view. The same mistake fits both hypotheses. A reminder to check the denominator might help in either case.

The competing hypotheses suggest an experiment. In one session, include the equal document counts in the opening question. In another, give it that information only after it objects. If it accepts the argument mainly after the exchange, we have a reason to investigate the conversation itself. We started by asking how to make the agent remember a rule. Now we’re asking which correction it needs.

We can also experiment with how investigators work together. **Should reviewers work independently?** Reading a colleague’s review might help us follow up a clue we would otherwise have missed. It might also make it harder to question an assumption we now share.

With AI agents we can repeat the review of the same paper using fresh sessions of the same model. We can change just one thing: whether the second critic sees the first review. For the same amount of computation, which arrangement catches more errors the first critic missed? How much time do people spend checking false alarms in each case?

## Building instruments for our own research

Our own wiki gives us a place to try out these ideas. We build tools based on our theories and use them to develop and criticize those same theories. Take the way we edit research notes.

An editor can shorten a conjecture by cutting the condition that makes it defensible. Imagine dropping “where new discoveries build on earlier ones” from our second conjecture. Why would we expect the relative cost of working from logs to rise if each problem were independent of the last?

Would an agent doing the editing preserve more of the writer’s requirements if given a **brief** stating what the document must keep or exclude?

In a [pilot on ten documents](../theory/evidence/in-a-small-pilot-full-write-briefs-reduced-edit-drift.md), we asked agents to make edits such as cutting a document to 60% of its length. We varied what the editor received and tried each arrangement twice per document. Other agents checked each requirement without knowing which instructions the editor had seen. All used models from the Claude Opus family.

The table shows how often editors violated requirements that were difficult to infer from the document and its surrounding material. We counted violations only for completed edits.

| What the editor received | Edits completed | Violations / checks of those requirements |
|---|---:|---:|
| No brief | 19 of 20 | 14 / 78 |
| One-sentence summary of the original brief | 20 of 20 | 13 / 80 |
| Full original brief | 20 of 20 | 5 / 80 |
| Brief reconstructed by another agent from the document and pages linking to it | 19 of 20 | 6 / 78 |

Editors violated fewer of these requirements with either the full brief or the reconstructed brief. The one-sentence reminder made little difference.

**What counts as failure?** Two editors asked for clarification. Our protocol allowed questions but counted incomplete edits as total failures. After seeing the results, the operator (the person directing the agents) chose to compare completed edits. If we count incomplete edits as total failures, the reminder looks better than no brief and the reconstructed brief looks worse than the original.

**A failed prediction.** We expected the one-sentence reminder to help editors preserve the central claim even if they lost some qualifications. But among completed edits, even editors without a brief almost always kept the claim. There was little room for the reminder to help.

The surprise was how close the reconstructed brief came to the original. The comparison rests on a handful of violations in documents with unusually careful briefs.

**Why keep a brief if we can reconstruct it?** The agent reconstructed each brief from a document that still met the writer’s requirements. What if an earlier editor had already dropped the condition from our conjecture? An agent reconstructing the brief might faithfully preserve the mistake.

How much did reconstruction depend on the organization of the wiki itself? The agent could read not only the document but also the pages linking to it. Would it have done as well with the document alone?

Our second conjecture suggests two further questions. How would the costs compare over successive rewrites? Would reconstruction remain as reliable?

We now [keep a brief alongside some documents](../reference/adr/092-write-briefs-are-optional-sidecars-named-by-a-validated-pointer.md), including this article. Software checks that the two files are paired, but the agent doing the editing has to judge how to apply the brief.

## How we choose what to investigate next

Our conjectures guide what we investigate. But we don’t always start with a conjecture. Sometimes we start with a practical difficulty and have to work out what problem we’re trying to solve.

The same conversation can help us investigate why agents miss denominators and why they sometimes stop criticizing an argument too soon. But someone has to notice these connections before we can record them in the wiki.

**How do we discover such connections in the first place?**

One possibility is to pick two ideas at random and ask an agent what might follow from combining them. The operator explored this approach in an earlier experiment, [DayDreaming](https://github.com/zby/DayDreamingDayDreaming).

How would we know whether such a method works? We could give the agent the ingredients of a discovery we already know about and see whether it makes the connection. But then [we know which idea to look for](../theory/known-target-discovery-benchmarks-show-reachability-not-discovery.md). When we’re looking for something new, how do we [recognize a promising idea](../theory/automated-synthesis-is-missing-good-oracles.md) among all the proposals the agent generates?

We already face that problem in Commonplace. Agents suggest more ideas than we have time to pursue. Improving their ability to generate ideas without improving our ability to evaluate them might simply increase the demands on human judgment.

Yet the operator reports that most explanations developed here started with his intuitions. Agents helped develop, criticize and apply them.

We’d like agents to originate more of the ideas that grow into useful explanations. Before concluding that they rarely propose such ideas, we should ask how many we overlook. That’s why our current priority is to investigate how we choose which ideas to pursue.

**An idea can be worth developing even when we already know what’s wrong with it.** Consider the proposal that an editor should preserve every requirement in a brief. We know immediately why that’s wrong: researchers change their minds.

But give the proposal another minute. When a new request contradicts an earlier instruction, how can an editor tell whether the researcher has changed their mind or simply forgotten the instruction? When should the editor ask?

**Our conjecture about choosing ideas.** For the same research budget, we expect a greater return in useful knowledge if agents briefly investigate each proposal before people choose which to pursue. The alternative is to pick the most convincing ones immediately.

We could ask an agent to suggest a test for each idea. Comparing the proposed tests might help us decide where to spend our time. But an agent might make a poor idea sound persuasive without making it any better. We might spend so much time checking false leads that we have little left to pursue the best ones.

Choosing research ideas is itself a kind of screening. We notice when we waste a month pursuing a bad idea. We may never find out that an idea we rejected would have led to a discovery.

Here’s our own **missing denominator**: we can count the ideas that paid off, but [how many did we miss](../theory/even-complete-records-may-not-show-that-we-were-too-cautious.md)?

The analogy has a limit. A screening test looks for a disease that’s already there. What an idea is worth may depend on how we develop it.

We could give two groups the same proposals and the same total budget. One would choose immediately. The other would spend part of its budget having agents investigate the proposals before choosing. If the first group consistently produces as much useful knowledge, we’ll have little reason to delay.

A separate study could give a sample of ideas rejected by each group as much attention as the ones it chose. What did each method miss? We’d especially welcome suggestions for recognizing a useful contribution when it changes the problem we set out to solve.

**Try it in your field.** Take an idea you set aside, give an agent the reasons you rejected it and ask what question would still be worth answering. What did the agent notice? What did you have to supply from experience? We’d especially like to hear what, if anything, you investigated differently as a result.
