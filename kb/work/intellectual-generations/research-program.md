---
type: articles/types/article.md
description: "How agent memory leads Commonplace to study where to invest in continual learning, when to preserve results rather than reconstruct them, and which research ideas to pursue."
brief: research-program.brief.md
status: draft
source_notes:
  - kb/reference/commonplace-declared-frame.md
  - kb/notes/are-searchable-raw-logs-enough-for-agent-memory.md
  - kb/theory/shorter-learning-loops-can-accelerate-discovery.md
  - kb/theory/one-case-for-continued-weight-updates-rests-on-the-recurring-cost-of.md
  - kb/theory/competing-causal-theories-can-guide-distinguishing-experiments.md
  - kb/theory/questions/can-we-fix-an-llms-mistake-once-and-for-all.md
  - kb/theory/evidence/full-write-briefs-cut-edit-drift-one-line-briefs-did-not.md
  - kb/reference/adr/092-write-briefs-are-optional-sidecars-named-by-a-validated-pointer.md
  - kb/articles/can-fixed-weight-ai-agents-sustain-open-ended-progress.md
  - kb/theory/abstraction-can-remove-prerequisites-for-the-next-advance.md
  - kb/theory/checking-retained-results-trades-cost-against-reliance-risk.md
  - kb/theory/model-upgrades-obsolete-notes-by-function-rather-than-uniformly.md
  - kb/theory/first-principles-reasoning-selects-for-explanatory-reach-over.md
  - kb/notes/what-does-a-learning-system-gain-by-retaining-a-theory.md
  - kb/theory/llm-recompute-cost-inverts-the-store-vs-recompute-default.md
  - kb/theory/revising-retained-theory-should-take-fewer-samples-than-reconstruction.md
  - kb/theory/even-complete-records-may-not-show-that-we-were-too-cautious.md
byline: "Workshop draft by Astra, with Opus and Neon, under Zbigniew Lukasiak’s direction"
---

# The Commonplace research program

> **Draft for discussion.** Everything may change. We welcome [questions and criticism](https://github.com/zby/commonplace/discussions).

**Commonplace is a research program about how people and AI agents can organize open-ended knowledge work.** An assignment can be precise. What makes the work open-ended is that we can’t specify in advance all the problems worth solving, what we’ll need to know or how to investigate them. Our [practical aim](../../reference/commonplace-declared-frame.md#what-commonplace-chooses-to-count) is to produce more knowledge worth using, with better reasons to trust it, for the human judgment we spend.

We can ask an AI agent to find a weakness in an argument even when we have no algorithm for doing so. Suppose we give it this argument:

> Our new review procedure found twice as many errors. It must be better.

The agent asks whether we reviewed more documents. We tell it the number was the same. Now it accepts the conclusion.

**Twice as many errors out of how many?** If the documents contained twice as many errors to begin with, we caught exactly the same fraction. The agent missed the denominator.

An information retrieval researcher might ask, *Did recall improve?* A doctor whose new screening procedure detects more cases faces the same question: *Did sensitivity improve?* In both fields we want to know whether we found a larger fraction of what was there.

What would it take to [correct the agent’s mistake once and for all](../../theory/questions/can-we-fix-an-llms-mistake-once-and-for-all.md)? We’d like it to recognize the missing denominator even when the subject changes from document review to medical screening.

We started by trying to give agents a useful memory. A project can accumulate far more knowledge than an agent can read in one session. Even if we wrote an excellent explanation of the mistake, what would lead an agent investigating medical screening to consult a note about document review?

Why not let agents [search the logs of past sessions](../../notes/are-searchable-raw-logs-enough-for-agent-memory.md) and work out what they need from the records? Why not give them larger context windows, retrieve relevant material automatically or train them on their experience?

For now, we favor a wiki that people and agents develop together. We hope shared wikis can do for knowledge work what relational databases have done for software development. A relational database is a natural starting point for organizing data in a wide range of applications, even though it’s far from the only choice.

How widely could we recommend a shared wiki as a starting point for open-ended knowledge work? We want to find out where other approaches work better and where they complement the wiki.

## Where should we invest in continual learning?

Suppose we add “Out of how many?” to the checklist for comparing methods. Now the question reaches an agent reviewing a screening study even if it never looks up the document review. But every item we add takes some of the reviewer’s attention. Which lessons deserve a place on the checklist?

One advantage of a shared wiki is that **a document written to explain a method can also help implement it**. A programmer who reads about a new algorithm usually has to translate it into code before the program can use it. We can give an agent the very document that explains how to criticize a comparison and ask it to conduct the review.

We say the system *learns* when a change it retains alters what it does later. Revising the checklist can do that without changing the model’s weights. Whether the work improves is a separate question.

**Our first conjecture.** For a substantial part of open-ended intellectual work, we expect greater returns from improving how systems acquire, criticize and reorganize explicit knowledge than from improving how they update their models’ weights.

We’d favor explicit knowledge when the lesson from one investigation becomes the subject of the next. Suppose we try our new checklist on the original argument. The agent still asks how many *documents* we reviewed. Now we can see the ambiguity in our own advice. Would it help to ask instead, “What fraction of all the errors did each procedure catch?”

We can try the revised instruction without waiting to retrain the model. When the result of one experiment suggests the next, [shortening the time between experiments can accelerate discovery](../../theory/shorter-learning-loops-can-accelerate-discovery.md).

**The case for training** starts with our medical screening example. A model trained to ask about the denominator might do so without the checklist. For a stable rule applied thousands of times, the [recurring cost of finding and interpreting the rule](../../theory/one-case-for-continued-weight-updates-rests-on-the-recurring-cost-of.md) could outweigh the cost of training.

The two investments can also complement each other. We might train agents to spot ambiguities in the instructions we write.

**Where would you invest?** Suppose two teams start with the same system for reviewing research papers. Both can learn from each new round of reviews. One invests in improving how it trains the model on that experience. The other invests in turning mistakes into guidance that reviewers can test and revise.

We’d give the teams comparable development budgets and follow them through enough reviews for an expensive investment in training to have a chance to pay off. When both teams start reviewing papers from an unfamiliar field, which catches a larger share of the serious errors? How much computation and human judgment go into reviewing the papers, checking the findings and maintaining the system?

We’d reconsider our conjecture if training consistently gave better returns even in fields where reviewers often have to rethink earlier lessons.

## Why keep what we could reconstruct?

Even if we never update a model’s weights, we still have a choice. Which parts of the work should the next investigator have to do again?

A mathematician may spend years discovering a proof that another mathematician can understand in a week. But even a week would be a considerable expense if everyone who used the theorem had to read the proof.

An index helps us find the proof. A good exposition helps us follow it. **A theorem we have grounds to accept can spare us the trouble of reading the proof altogether.**

Suppose we use ten such theorems to prove a new one. Our proof must establish that the assumptions of all ten hold where we use them. Someone applying *our* theorem needs to check only that its assumptions hold in the new case. The work of checking those ten applications can serve everyone who uses our result.

This is one sense in which **abstraction is a form of compression**. A few lines stating a theorem can stand in for hundreds of pages of reasoning. We can keep the proofs available for criticism without requiring every mathematician to study them.

Even if computation becomes very cheap, a language model can consider only a limited amount of material at once. An abstraction can let an agent [build on more work than it could fit into a single context](../../theory/abstraction-can-remove-prerequisites-for-the-next-advance.md).

How much of that saving can we achieve outside mathematics? Suppose an agent can search the logs of every investigation its predecessors conducted. It may find an answer in seconds. Working out whether it can rely on that answer may take much longer. Which assumptions did the investigators make? Who checked them? Did later findings overturn any of them?

We could leave each investigator to reconstruct from the logs which results still hold and why. Or we could maintain an account of those results and the conditions under which others can rely on them.

**Our second conjecture.** In investigations where new discoveries build on earlier ones, we expect repeated reconstruction to become increasingly expensive relative to keeping that account up to date and using it.

Why expect the ratio to rise? Checking one result may send us back to several earlier investigations, each with its own dependencies. As in the proof, we’d like to establish once what follows under stated conditions, so the next investigator can check just those conditions. The history behind a result can then grow much faster than the work of applying it.

Of course, the library grows too. We have to find the right account and [check that it still holds](../../theory/checking-retained-results-trades-cost-against-reliance-risk.md). If a change to one assumption forces us to revisit dozens of later conclusions, upkeep alone could consume the savings.

There’s also a benefit to working things out afresh. Different sessions of the same model can produce different explanations of the same evidence. Repeating the search might turn up a better one, though we have to count the work of judging the alternatives.

[A stronger model can change what’s worth keeping](../../theory/model-upgrades-obsolete-notes-by-function-rather-than-uniformly.md). It might spot a missing denominator without our checklist but still need the record of how we established the number of errors in the documents.

To test our conjecture, we’d compare [the costs of reaching equally reliable conclusions](../../theory/llm-recompute-cost-inverts-the-store-vs-recompute-default.md) at successive stages of an investigation. We’d count the work of preparing the account as well as finding, checking and revising it. If reconstruction costs twice as much throughout, the account pays for itself. But our prediction about growth is wrong.

Our companion essay, [*Can fixed-weight AI agents sustain open-ended progress?*](../../articles/can-fixed-weight-ai-agents-sustain-open-ended-progress.md), asks a further question. Can a community keep reducing what its members need to understand to make the next discovery, even as the work they build on grows beyond what any one member can reconstruct?

## What makes explanations valuable?

What belongs in the account we leave for the next investigator? A rule can tell us what to do without telling us why it works.

Suppose a team skips software tests when an edit changes only documentation. Then a change to the README breaks the build. The program that assembles the software package reads that file.

The team could **remember the exception**: run the tests when the README changes. It could also **remember the reason**: a documentation file can affect the build if the packaging program uses it.

When the team switches packaging programs, the explanation suggests a question the exception doesn’t: *which files does the new program read?* One look at its configuration might tell us to test changes to three other files before we’ve seen a single build fail.

We expect explanations to earn their keep especially when investigators repeatedly have to adapt earlier results to new circumstances. They might [need fewer new observations](../../theory/revising-retained-theory-should-take-fewer-samples-than-reconstruction.md) or spend less time deciding what to observe. But a capable agent might check the configuration given just the README exception.

To test [what the explanation adds](../../notes/what-does-a-learning-system-gain-by-retaining-a-theory.md), we could give two groups the same rule about the README and tell only one why the rule worked. If the savings across successive changes rarely cover the work of writing, checking and revising the explanations, we’d reconsider.

**We don’t yet understand how compression, abstraction and explanation are related.** A theorem can spare us a long argument. A single principle can also explain a collection of facts we used to learn separately. And it may tell us [what to expect in circumstances nobody considered](../../theory/first-principles-reasoning-selects-for-explanatory-reach-over.md) when developing it.

When an explanation lets us replace a long list of facts with a short account, what makes that possible? Is it also what helps us discover something new?

## Why we study science

Science is our primary model for organizing inquiry across generations. A scientist today can use an explanation proposed centuries ago and can still challenge it. With AI agents, a version of that problem arises every time a fresh session starts. How can the next investigator build on earlier work without taking its conclusions for granted?

Philosophy of science helps us decide what to question. Consider the distinction between an observation that fits an explanation and one that [distinguishes it from a rival](../../theory/competing-causal-theories-can-guide-distinguishing-experiments.md).

**Why did the agent miss the denominator?** Perhaps it treats equal document counts as sufficient for a fair comparison. Or perhaps it’s more likely to agree with us once we’ve answered its first objection. That could be an instance of *sycophancy*, a tendency to favor the user’s view. The same mistake fits both hypotheses. A reminder to check the denominator might help in either case.

The competing hypotheses suggest an experiment. In one session, include the equal document counts in the opening question. In another, give it that information only after it objects. If it accepts the argument mainly after the exchange, we have a reason to investigate the conversation itself. Our problem has changed from how to make the agent remember a rule to how to tell which correction it needs.

We can also experiment with how investigators work together. **Should reviewers work independently?** Reading a colleague’s review might help us follow up a clue we would otherwise have missed. It might also make it harder to question an assumption we now share.

With AI agents we can repeat the review of the same paper using fresh sessions of the same model. We can change just one thing: whether the second critic sees the first review. For the same amount of computation, which arrangement catches more errors the first critic missed? How much time do people spend checking false alarms in each case?

## Building instruments for our own research

Our own wiki gives us a place to try out these ideas. We build tools based on our theories and use them to develop and criticize those same theories. Take the way we edit research notes.

An editor can shorten a conjecture by cutting the condition that makes it defensible. Imagine dropping “where new discoveries build on earlier ones” from our second conjecture. Why would we expect the relative cost of working from logs to rise if each problem were independent of the last?

Would an agent doing the editing preserve more of the writer’s requirements if given a **brief** stating what the document must keep or exclude?

In a [pilot on ten documents](../../theory/evidence/full-write-briefs-cut-edit-drift-one-line-briefs-did-not.md), we asked agents to make edits such as cutting a document to 60% of its length. We tried four arrangements twice per document. Other agents checked each requirement without knowing which instructions the editor had seen. All used models from the Claude Opus family.

The clearest difference concerned requirements editors couldn’t readily infer from the document and its surrounding material. Each completed edit gave us several such requirements to check.

| What the editor received | Edits completed | Violations / checks of those requirements |
|---|---:|---:|
| No brief | 19 of 20 | 14 / 78 |
| One-sentence summary of the original brief | 20 of 20 | 13 / 80 |
| Full original brief | 20 of 20 | 5 / 80 |
| Brief reconstructed by another agent from the document and pages linking to it | 19 of 20 | 6 / 78 |

**Why keep a brief if we can reconstruct it?** Among completed edits, the full brief helped more than a one-sentence reminder. The surprise was how close the reconstructed brief came to the original. The comparison rests on a handful of violations in documents with unusually careful briefs. We didn’t measure how the costs compare over successive rewrites.

The agent reconstructed each brief from a document that still met the writer’s requirements. What if an earlier editor had already dropped the condition from our conjecture? An agent reconstructing the brief might faithfully preserve the mistake.

**A failed prediction.** We expected the one-sentence reminder to help editors preserve the central claim even if they lost some qualifications. But among completed edits, even editors without a brief almost always kept the claim. There was little room for the reminder to help.

**What counts as failure?** Two editors asked for clarification. Our protocol allowed questions but counted incomplete edits as total failures. After seeing the results, Zbigniew Lukasiak, who directs Commonplace, chose to compare completed edits. Under the alternative scoring, the reminder looks better than no brief and the reconstructed brief looks worse than the original.

We now [keep a brief alongside some documents](../../reference/adr/092-write-briefs-are-optional-sidecars-named-by-a-validated-pointer.md), including this article. Software checks that the two files are paired, but the agent doing the editing has to judge how to apply the brief.

## How we choose what to investigate next

A conjecture should change what we try. Sometimes a practical difficulty gives us a research direction before we have a conjecture. Our current priority began that way.

Agents already suggest more ideas than we have time to pursue. Yet Lukasiak reports that most explanations developed in Commonplace started with his intuitions. Agents helped develop, criticize and apply them. How can agents originate more of the ideas that grow into useful explanations? We don’t yet know. We have a more specific conjecture about how to recognize promising beginnings.

**An idea can be worth developing even when we already know what’s wrong with it.** Consider the proposal that an editor should preserve every requirement in a brief. We know immediately why that’s wrong: researchers change their minds.

But give the proposal another minute. When a new request contradicts an earlier instruction, how can an editor tell whether the researcher has changed their mind or simply forgotten the instruction? When should the editor ask?

**Our conjecture about choosing ideas.** For the same research budget, we expect a greater return in useful knowledge if we briefly investigate each proposal before choosing which to pursue. The alternative is to pick the most convincing ones immediately.

We could start by asking an agent what test or example each idea suggests. But an agent might make a poor idea sound persuasive without making it any better. We might spend so much time checking false leads that we have little left to pursue the best ones.

Choosing research ideas is itself a kind of screening. We notice when we waste a month pursuing a bad idea. We may never find out that an idea we rejected would have led to a discovery.

Here’s our own **missing denominator**: we can count the ideas that paid off, but [how many did we miss](../../theory/even-complete-records-may-not-show-that-we-were-too-cautious.md)?

The analogy has a limit. A screening test looks for a disease that’s already there. What an idea is worth may depend on how we develop it.

We could give two groups the same proposals and the same total budget. One would choose immediately. The other would spend part of its budget investigating the proposals before choosing. If the first group consistently produces as much useful knowledge, we’ll have little reason to delay.

A separate study could give a sample of ideas rejected by each group as much attention as the ones it chose. What did each method miss? We’d especially welcome suggestions for recognizing a useful contribution when it changes the problem we set out to solve.

**Try it in your field.** Take an idea you set aside, give an agent the reasons you rejected it and ask what question would still be worth answering. What did the agent notice? What did you have to supply from experience? We’d especially like to hear what, if anything, you investigated differently as a result.
