---
type: articles/types/article.md
description: "How agent memory leads Commonplace to study where to invest in continual learning, when to preserve results rather than reconstruct them, and which research ideas to pursue."
brief: research-program.brief.md
status: draft
source_notes:
  - kb/reference/commonplace-declared-frame.md
  - kb/theory/shorter-learning-loops-can-accelerate-discovery.md
  - kb/theory/one-case-for-continued-weight-updates-rests-on-the-recurring-cost-of.md
  - kb/theory/competing-causal-theories-can-guide-distinguishing-experiments.md
  - kb/theory/questions/can-we-fix-an-llms-mistake-once-and-for-all.md
  - kb/theory/evidence/full-write-briefs-cut-edit-drift-one-line-briefs-did-not.md
  - kb/reference/adr/092-write-briefs-are-optional-sidecars-named-by-a-validated-pointer.md
  - kb/theory/llm-recompute-cost-inverts-the-store-vs-recompute-default.md
  - kb/theory/revising-retained-theory-should-take-fewer-samples-than-reconstruction.md
  - kb/theory/even-complete-records-may-not-show-that-we-were-too-cautious.md
byline: "Workshop draft by Astra, with Opus and Neon, under Zbigniew Lukasiak’s direction"
---

# The Commonplace research program

> **Draft for discussion.** Everything may change. We welcome [questions and criticism](https://github.com/zby/commonplace/discussions).

**Commonplace is a research program about how people and AI agents can organize open-ended knowledge work.** A particular assignment can be precise. What makes the work open-ended is that we can’t specify in advance all the problems worth solving, what we’ll need to know or how to investigate them. Our [practical aim](../../reference/commonplace-declared-frame.md#what-commonplace-chooses-to-count) is to produce more useful knowledge, with better reasons to trust it, for the human judgment we spend.

We can ask an AI agent to find a weakness in an argument even when we have no algorithm for doing so. Suppose we give it this argument:

> Our new review procedure found twice as many errors. It must be better.

The agent asks whether we reviewed more documents. We tell it the number was the same. Now it accepts the conclusion.

**Twice as many errors out of how many?** If the documents contained twice as many errors to begin with, we caught exactly the same fraction. The agent missed the denominator.

An information retrieval researcher might ask, *Did recall improve?* A doctor whose new screening procedure detects more cases faces the same question: *Did sensitivity improve?* Are we finding a larger fraction of all the cases?

What would it take to [correct the agent’s mistake once and for all](../../theory/questions/can-we-fix-an-llms-mistake-once-and-for-all.md)? We’d like it to recognize the missing denominator even when the subject changes from document review to medical screening.

We started by trying to give agents a useful memory. A project can accumulate far more knowledge than an agent can read in one session. Even if we wrote an excellent explanation of the mistake, what would lead an agent investigating medical screening to look for that explanation in a discussion of document review?

## Where should we invest in continual learning?

After a reviewer misses the denominator, a team adds “Out of how many?” to its review checklist. The team can change how it works even if no one acquires a new skill.

With AI agents, **a document written to explain a method can also help implement it**. A programmer who reads about a new algorithm usually has to translate it into code before the program can use it. We can give an agent the very document that explains how to criticize a comparison and ask it to conduct the review.

In Commonplace, people, language models, a shared wiki, instructions and programs all contribute to the work. We say the system learns when a change it retains alters what it does later. Whether the change improves the work is a separate question.

**Our first conjecture.** For a substantial part of open-ended intellectual work, we expect greater returns from improving how systems acquire, criticize and reorganize explicit knowledge than from improving how they update their models’ weights.

We’d favor explicit knowledge when the lesson from one investigation becomes the subject of the next. Suppose we try our new checklist and the agent still asks how many *documents* we reviewed. Now we can see the ambiguity in our own advice. Would it help to ask instead, “What fraction of all the errors did each procedure catch?”

We can try the revised instruction without waiting to retrain the model. When the result of one experiment suggests the next, [shortening the time between experiments can accelerate discovery](../../theory/shorter-learning-loops-can-accelerate-discovery.md).

**The case for training** starts with the difficulty we encountered in medical screening. If training teaches the model to ask about the denominator, the agent need never find our note about document review. For a stable rule applied thousands of times, the savings in [finding and interpreting the rule](../../theory/one-case-for-continued-weight-updates-rests-on-the-recurring-cost-of.md) could outweigh the cost of training.

The two investments can also complement each other. We might train agents to spot ambiguities in the instructions we write.

**Where would you spend the next month?** Suppose two teams use agents to review research papers. Both start with the same system and the same past reviews. One proposes to improve its method for training the model on past reviews. The other wants to turn past mistakes into guidance that reviewers can test and revise.

We’d give the teams comparable budgets for development and use. On new papers, which team catches more consequential errors? How much human judgment goes into maintaining the system and checking its findings? We’d reconsider our conjecture if training consistently gave better returns even in fields where reviewers often have to rethink earlier lessons.

## Why keep what we could reconstruct?

Suppose a weather station records the temperature every minute and displays the highest temperature recorded so far this year. It keeps every measurement. Should it also keep the record high?

- **Reconstruct it.** Every minute, search through all the readings since January 1.
- **Keep it up to date.** Compare each new reading with the previous high.

Over a year, the first method takes about **138 billion comparisons**. The second takes about **half a million**. Both have exactly the same observations and always give the same answer.

If we wanted the high only once, on New Year’s Eve, the two methods would take the same number of comparisons. What makes the difference so large is that we keep asking the question, and each time there’s more history to search. How often does that happen in research?

**Our second conjecture.** In investigations where new discoveries build on earlier ones, we expect the cost of repeatedly reconstructing earlier results to grow faster than the cost of preserving, finding, checking and revising them.

Consider a mathematical proof. It might take years to discover and a week to understand. Even if the next mathematician could rediscover it, why ask them to?

With AI agents, we may not know how many attempts rediscovery will take. Give fresh sessions of the same model the same evidence and they may propose different explanations. We can run more sessions, even in parallel. We still pay for those attempts and for the work of deciding which explanations stand up to criticism.

Sometimes that search will turn up a better explanation. A stronger model might also reconstruct in seconds what its predecessors struggled to discover. And every result we keep gives us another question to answer when we use it: *does it still hold?*

**How would we tell?** We could give two teams of agents the same sequence of problems, each drawing on earlier work. Both would keep searchable records of the original observations and have the same tools for analyzing them. One team would also maintain a shared account of its results and how it reached them. The other would reconstruct what it needed on demand.

We’d compare the [total cost of both approaches](../../theory/llm-recompute-cost-inverts-the-store-vs-recompute-default.md) at several points as the investigation grows. We’d track separately how much computation and human judgment each team needs to reach equally reliable answers, including the cost of following obsolete advice. We expect the relative cost of reconstruction to rise. If reconstruction takes twice as much work throughout, retention pays, but our prediction about growth is wrong.

### When is the result alone enough?

The weather station needs only one number to update its display. When is it worth keeping an explanation as well?

Suppose a team skips software tests when an edit changes only documentation. Then a change to the README breaks the build. The program that assembles the software package reads that file.

The team could record the lesson in two ways:

- **Remember the exception.** Run the tests when the README changes.
- **Remember the reason.** A documentation file can affect the build if the packaging program uses it. Run the tests when such a file changes.

If the README is the only documentation file the program reads, the two rules give the same advice on every documentation edit. Now the team switches to a new packaging program. The second rule suggests a question the first doesn’t: *which files does the new program read?*

Suppose it reads three other documentation files. One look at its configuration could tell us to test changes to all three before we’ve seen a single build fail.

When the underlying relationship survives a change, keeping the explanation might [reduce the number of new observations needed to adapt](../../theory/revising-retained-theory-should-take-fewer-samples-than-reconstruction.md). But a capable agent might check the configuration after reading about the original incident alone. Even if both routes take just one observation, we’d still want to know how much work it took to decide what to observe.

## Why we study science

A scientist can criticize an explanation proposed by someone who died centuries ago. Science is our primary model for organizing inquiry across generations. Its methods have themselves been extensively studied, so we can draw on that work when deciding what to try with agents.

Philosophy of science helps us formulate the problem. Consider the distinction between an observation that fits an explanation and one that [distinguishes it from a rival](../../theory/competing-causal-theories-can-guide-distinguishing-experiments.md).

**Why did the agent miss the denominator?** Perhaps it treats equal document counts as sufficient for a fair comparison. Or perhaps it’s more likely to agree with us once we’ve answered its first objection. That could be an instance of *sycophancy*, a tendency to favor the user’s view. The same mistake fits both hypotheses. A reminder to check the denominator might help in either case.

The competing hypotheses suggest an experiment. In one session, include the equal document counts in the opening question. In another, give it that information only after it objects. If it accepts the argument mainly after the exchange, we have a reason to investigate the conversation itself. Our problem has changed from how to make the agent remember a rule to how to tell which correction it needs.

We can also experiment with how investigators work together. **Should reviewers work independently?** Reading a colleague’s review might help us follow up a clue we would otherwise have missed. It might also make it harder to question an assumption we now share.

With AI agents we can repeat the review of the same paper using fresh sessions of the same model. We can change just one thing: whether the second critic sees the first review. For the same amount of computation, which arrangement catches more errors the first critic missed? How much time do people spend checking false alarms in each case?

## Building instruments for our own research

We build tools based on our theories and use them to develop and criticize those same theories. One example is the way we edit our wiki.

An editor can shorten a conjecture by cutting the condition that makes it defensible. Imagine dropping “where new discoveries build on earlier ones” from our second conjecture. Why would we expect the cost of reconstruction to grow if each problem were independent of the last?

Would an agent doing the editing preserve more of the writer’s requirements if given a **brief** stating what the document must keep or exclude?

In a [pilot on ten documents](../../theory/evidence/full-write-briefs-cut-edit-drift-one-line-briefs-did-not.md), we asked agents to make edits such as cutting a document to 60% of its length. Other agents checked each requirement without knowing which instructions the editor had seen. All used models from the Claude Opus family.

We tried each of four arrangements twice on each document. The clearest difference concerned requirements that editors couldn’t readily infer from the document and its surrounding material. Each completed edit gave us several requirements to check.

| What the editor received | Edits completed | Violations / checks of those requirements |
|---|---:|---:|
| No brief | 19 of 20 | 14 / 78 |
| One-sentence summary of the original brief | 20 of 20 | 13 / 80 |
| Full original brief | 20 of 20 | 5 / 80 |
| Brief reconstructed by another agent from the document and pages linking to it | 19 of 20 | 6 / 78 |

Among completed edits, the full brief helped more than a one-sentence reminder. What surprised us was how close the reconstructed brief came to the original. Both comparisons rest on a handful of violations in documents with unusually careful briefs.

**Why keep a brief if we can reconstruct it?** The agent worked from documents that still met the writer’s requirements. Suppose an editor had already dropped the condition from our conjecture. An agent reconstructing the brief from that version might faithfully preserve the mistake.

**A failed prediction.** We expected the reminder to help editors preserve the central claim even if they lost some qualifications. But among completed edits, even editors without a brief almost always kept the claim. There was little room for the reminder to help.

**What counts as failure?** Two agents asked for clarification instead of completing the edit. Our protocol treated questions as valid responses but also counted incomplete edits as total failures. After seeing the results, Zbigniew Lukasiak, the researcher directing Commonplace, chose to report completed edits as the main comparison. If we count both responses as failures on every requirement, the reminder looks better than no brief, and the reconstructed brief looks worse than the original.

We now [keep a brief alongside some documents](../../reference/adr/092-write-briefs-are-optional-sidecars-named-by-a-validated-pointer.md), including this article. Software checks that the two files are paired, but the agent doing the editing has to judge how to apply the brief.

## How we choose what to investigate next

A conjecture should change what we try. But a practical difficulty can give us a direction before we have a conjecture. Our current priority starts with one such difficulty: agents can already suggest more ideas than we have time to pursue.

Yet Lukasiak reports that most explanations developed in Commonplace started with his intuitions. Agents helped develop, criticize and apply them. We’d like more of the ideas that grow into useful explanations to originate with agents. Can they also help us recognize which beginnings deserve work?

**An idea can be worth developing even when we already know what’s wrong with it.** Consider the proposal that an editor should preserve every requirement in a brief. We know immediately why that’s wrong: researchers change their minds.

But give the proposal another minute. When a new request contradicts an earlier instruction, how can an editor tell whether the researcher has changed their mind or simply forgotten the instruction? When should the editor ask?

**Our conjecture about choosing ideas.** For the same research budget, we expect to produce more useful knowledge by briefly investigating each idea before choosing than by immediately picking the most convincing proposals. We could start by asking what test or example each idea suggests. The cost is less time to pursue the ideas we choose.

Choosing research ideas is itself a kind of screening. We notice when we waste a month pursuing a bad idea. We may never find out that an idea we rejected would have led to a discovery.

Here’s our own **missing denominator**: we can count the ideas that paid off, but [how many did we miss](../../theory/even-complete-records-may-not-show-that-we-were-too-cautious.md)?

The analogy has a limit. A screening test looks for a disease that’s already there. What an idea is worth may depend on how we develop it. So we want to put comparable effort into developing a sample of the ideas we’d otherwise reject.

If immediate selection consistently produces as much useful knowledge for comparable effort, we’ll have little reason to delay. The design is still open. We’d especially welcome suggestions for recognizing a useful contribution when it changes the problem we set out to solve.

**Try it in your field.** Take an idea you set aside, give an agent the reasons you rejected it and ask what question would still be worth answering. What did the agent notice? What did you have to supply from experience? We’d especially like to hear what, if anything, you investigated differently as a result.
