---
type: articles/types/article.md
description: "How practical problems with agent memory lead Commonplace to study learning without weight updates, the value of explanations and how researchers choose which ideas to develop."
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
  - kb/theory/revising-retained-theory-should-take-fewer-samples-than-reconstruction.md
  - kb/theory/even-complete-records-may-not-show-that-we-were-too-cautious.md
byline: "Workshop draft by Astra, with Opus and Neon, under Zbigniew Lukasiak’s direction"
---

# The Commonplace research program

> **Draft for discussion.** Everything may change. We welcome [questions and criticism](https://github.com/zby/commonplace/discussions).

**Commonplace is a research program about how people and AI agents can organize open-ended knowledge work.** A particular assignment can be precise. What makes the work open-ended is that we can’t specify in advance all the problems worth solving, what we’ll need to know or how to investigate them. Our [practical aim](../../reference/commonplace-declared-frame.md#what-commonplace-chooses-to-count) is to produce more useful knowledge, with better reasons to trust it, for the human judgment we spend.

Language models let us attempt intellectual tasks before we know how to specify what a good solution would be. Even if we have no algorithm for finding weaknesses in arguments, we can ask an AI agent to find one. The limits of our understanding become apparent when the agent overlooks a flaw and we want to [correct the mistake once and for all](../../theory/questions/can-we-fix-an-llms-mistake-once-and-for-all.md).

Suppose we ask an agent to criticize this argument: “Our new review procedure found twice as many errors. It must be better.” The agent objects that we may have reviewed more documents. We tell it the number was the same. Now it accepts the conclusion. We point out that the documents might have contained twice as many errors to begin with and ask the agent to remember the correction.

The lesson we want it to remember is that finding more errors needn’t mean catching a larger fraction of them. We’d like it to raise the same objection if a doctor credits a new screening procedure with detecting more cases of a disease that has become more common. Yet a search for past discussions of medical screening would give it little reason to look at a note about reviewing documents.

This is how a practical problem of agent memory becomes a research problem. To teach another investigator a lesson that transfers from document review to medical screening, we have to work out what the two mistakes have in common. Then we can test whether the lesson helps on a new problem.

## What can a system learn without changing its models?

We started by trying to give agents a useful memory. A project can accumulate far more knowledge than an agent can read in one session. How could the agent benefit from it anyway?

**A document written to explain a method can also help implement it.** A programmer who reads about a new algorithm usually has to translate it into code before the program can use it. If we write down how to criticize a comparison of two methods, we can give that very document to an agent and ask it to conduct the review.

In Commonplace, people, language models, a shared wiki, instructions and programs all contribute to the work. We say the system learns when a change it retains alters what it does later. Whether the change improves the work is a separate question.

Our first conjecture is that **revising the knowledge, instructions and programs we share can keep improving our work over many investigations, even with the model’s weights fixed**. We mean successive gains, not just one improvement that lasts.

For some tasks we suspect this approach may be preferable even when we can update the weights. We can inspect and correct a written explanation, and the next investigator can [try the correction immediately](../../theory/shorter-learning-loops-can-accelerate-discovery.md). But the text alone won’t tell us how the model will interpret it. And the system may have to [find and interpret it afresh](../../theory/one-case-for-continued-weight-updates-rests-on-the-recurring-cost-of.md) hundreds of times.

To test whether revisions to the wiki keep paying off, we could choose new problems independently of the revisions, including some that require earlier lessons. We’d give fresh sessions of the same model the same mix of problems and vary which version of the wiki they can consult. Keeping the instructions fixed matters: the researcher who built the wiki may also have become better at directing agents.

We’d count the work of finding, applying and maintaining the knowledge. If net gains level off, that would count against further wiki revisions under those instructions. It would leave open whether revising the instructions or programs could produce further gains. A stronger model might also reconstruct from the original records what earlier models needed spelled out. That would change what’s worth keeping. Establishing an advantage over training the model would require a separate comparison with an actual weight update.

## What is worth remembering?

Our second conjecture concerns one way the first might work. **Keeping an explanation of why a method works or fails can help the next investigator adapt the method with fewer observations when circumstances change.**

Suppose a team skips software tests when an edit changes only documentation. Then a change to the README breaks the build. The program that assembles the software package reads that file.

The team could record an exception: run the tests when the README changes. It could also record why: a documentation file can affect the build if the packaging program uses it. When the team changes its packaging software, that explanation suggests checking which files the new program reads, before another edit breaks anything.

A capable agent might infer the same thing from the incident alone. We’d like to [compare investigators given an explanation with others given good examples and searchable records](../../theory/revising-retained-theory-should-take-fewer-samples-than-reconstruction.md). We expect the explanation to help most when a relationship survives the change but several different explanations fit the old examples. We’d count how many new observations each group needs to reach the same level of accuracy. We’d measure accuracy separately for edits that require tests and those that don’t. If the records alone repeatedly do as well under those conditions, that would count against our conjecture. We’d also test changes that break the relationship, to see how long an obsolete explanation leads investigators astray.

## Why we study science

Scientists have long had to decide what an observation establishes, which explanations deserve criticism and what others can safely build on. Science is our primary model because it organizes that work across generations and because its methods have themselves been extensively studied. We also look at how businesses and other systems using AI agents solve similar problems.

Philosophy of science helps us formulate the problem. Consider the distinction between an observation that fits an explanation and one that [distinguishes it from a rival](../../theory/competing-causal-theories-can-guide-distinguishing-experiments.md). In our opening example, the agent might routinely accept comparisons whenever the two document counts are equal. Or it might tend to agree with a user who has just answered its objection. The same mistake fits both explanations. Teaching the agent about rates targets the first explanation but might help in either case.

The distinction suggests an experiment. In one session, include the equal document counts in the opening question. In another, give it that information only after it objects. If it accepts the argument mainly after the exchange, we have a reason to investigate the conversation itself. Our problem has changed from how to make the agent remember a rule to how to tell which correction it needs.

We can also experiment with how investigators work together. Reading a colleague’s review might help a critic follow up a clue or make it harder to notice a shared assumption. We can give fresh sessions of the same model the same material and vary whether the second critic sees the first review. For the same amount of computation, does seeing the first review help the second critic catch errors the first missed? How much time do people spend checking false alarms in each case?

## Building instruments for our own research

We build tools based on our theories and use them to develop and criticize those same theories. One example is the way we edit our wiki.

An editor can shorten a research note without changing its conclusion and still remove the qualification that makes the conclusion defensible. We tested whether agents doing a rewrite would preserve more of the writer’s requirements if given a **brief**: instructions stating what the document must keep or exclude.

In a [pilot on ten documents](../../theory/evidence/full-write-briefs-cut-edit-drift-one-line-briefs-did-not.md), we asked agents to make edits such as cutting a document to 60% of its length. Other agents checked each requirement without knowing which instructions the editor had seen. All used models from the Claude Opus family.

We tried each of four arrangements twice on each document. The clearest difference concerned requirements that editors couldn’t readily infer from the document and its surrounding material. Each completed edit gave us several requirements to check.

| What the editor received | Edits completed | Violations / checks of those requirements |
|---|---:|---:|
| No brief | 19 of 20 | 14 / 78 |
| A one-sentence summary of the original brief | 20 of 20 | 13 / 80 |
| The full original brief | 20 of 20 | 5 / 80 |
| A brief another agent reconstructed from the document and pages linking to it | 19 of 20 | 6 / 78 |

The original brief helped more than a one-sentence reminder. The difference rests on a handful of violations in documents with unusually careful briefs.

The two missing edits raised a question about our own methods. Both agents asked for clarification. Our protocol treated questions as valid responses but also counted incomplete edits as total failures. After seeing the results, Zbigniew Lukasiak, the researcher directing Commonplace, chose to report completed edits as the main comparison. Counting both responses as failures across all requirements instead makes the one-sentence reminder look better than no brief and the reconstructed brief worse than the original.

We now [keep a brief alongside some documents](../../reference/adr/092-write-briefs-are-optional-sidecars-named-by-a-validated-pointer.md), including this article. Software checks that the two files are paired. The agent doing the editing reads the brief and judges how to apply it. The pilot gave us a reason to try this arrangement. It didn’t establish that the requirements were wise. An editing tool can help us preserve a mistake just as faithfully as a discovery.

## How we choose what to investigate next

A conjecture should change what we try. But a practical difficulty can give us a direction before we have a conjecture. Our current priority starts with one such difficulty: agents can already suggest more ideas than we have time to pursue.

Lukasiak reports that most explanations developed in Commonplace started with his intuitions. Agents helped develop, criticize and apply them. We’d like agents to originate more of the ideas we develop. Can they also help us recognize which ones deserve work?

**An idea can be worth developing even when we already know what’s wrong with it.** Imagine proposing that an editor should preserve every requirement in a brief. We’d reject the rule because researchers change their minds. But it points to a useful distinction between a deliberate change of mind and an accidental conflict.

The pilot tested only the first case. We predicted that a brief wouldn’t block an explicit request to change a named requirement. In fifteen separate trials the agents made all fifteen requested changes and identified which requirement they amended. That leaves a harder question: when a request conflicts with an earlier instruction without mentioning it, how should an editor decide whether to ask for clarification?

We suspect a good judge of finished explanations might discard promising beginnings before anyone works out what question they suggest.

We want to compare asking agents for suggestions directly with asking them to investigate unexpected disagreements in past work. We also want to compare choosing immediately with first asking what test or example each idea suggests. Because [rejecting an idea can prevent us from finding out what we missed](../../theory/even-complete-records-may-not-show-that-we-were-too-cautious.md), we want to pursue a sample of the rejected ones too.

If choosing immediately consistently produces as much useful knowledge for comparable effort, we’ll have little reason to delay. The design is still open. We’d especially welcome suggestions for recognizing a useful contribution when it changes the problem we set out to solve.

You can try this in your own field. Take an idea you set aside, give an agent the reasons you rejected it and ask what question would still be worth answering. We’d like to hear what the agent noticed and what you had to supply from experience. For our purposes, the most telling part of the account would be what, if anything, you investigated differently as a result.
