---
type: articles/types/article.md
description: "How practical problems with agent memory lead Commonplace to study where to invest in continual learning, the value of explanations and how researchers choose which ideas to develop."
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

**Commonplace studies how people and AI agents can organize open-ended knowledge work.** We can’t specify in advance all the problems worth solving, what we’ll need to know or how to investigate them. Our [aim](../../reference/commonplace-declared-frame.md#what-commonplace-chooses-to-count) is more useful knowledge, with better reasons to trust it, for the human judgment we spend.

We can ask an agent to find a flaw in an argument even if we have no algorithm for doing so. Suppose we give it this one:

> Our new review procedure found twice as many errors. It must be better.

The agent asks whether we reviewed more documents. We say no. Now it accepts the conclusion.

**Twice as many errors out of how many?** If the documents contained twice as many errors to begin with, we caught exactly the same fraction. The agent missed the denominator.

An information retrieval researcher might ask, *Did recall improve?* A doctor whose new screening procedure detects more cases faces the same question: *Did sensitivity improve?*

What would it take to [correct the agent’s mistake once and for all](../../theory/questions/can-we-fix-an-llms-mistake-once-and-for-all.md), so it asks the doctor, “More cases out of how many actual cases?”

A project can accumulate more knowledge than an agent can read in one session, so it has to search. But a search for medical screening is unlikely to turn up a note about document review. To give agents a useful memory, we have to work out what the two mistakes have in common and test whether the lesson transfers.

## Where should we invest in continual learning?

A team can add “Out of how many?” to its review checklist. We can give an agent the very document that explains how to criticize a comparison and ask it to conduct the next review. We needn’t translate the method into code or change the model.

In Commonplace, the team includes people and agents who share a wiki, instructions and programs. We say the system *learns* when a change it retains alters what it does later. Whether the work improves is a separate question.

**Our first conjecture.** For a substantial part of open-ended intellectual work, we expect greater returns from improving how systems acquire, criticize and reorganize explicit knowledge than from improving how they update their models’ weights.

We’d favor explicit knowledge when **the lesson from one investigation becomes the subject of the next**. Another reviewer can challenge our reasoning about document counts, extend it to screening or [try a correction immediately](../../theory/shorter-learning-loops-can-accelerate-discovery.md).

Reading the guidance won’t tell us how a model will interpret it. The two investments can complement each other: training might make the model a better critic of written explanations. And if reviewers apply the same lesson thousands of times, training may save them the cost of [finding and interpreting it afresh](../../theory/one-case-for-continued-weight-updates-rests-on-the-recurring-cost-of.md).

**How would we tell?** To isolate the effect of wiki revisions, we could give fresh sessions of the same model different versions of the wiki. We’d choose new problems independently of the revisions and hold instructions fixed so we don’t credit the wiki for gains from better prompting. Which revisions pay off may depend on the model: a stronger one might reconstruct from the records what earlier models needed spelled out.

To compare investments, we’d give two teams reviewing research papers the same starting system, past reviews and budget for development and use. One team would improve how it trains the model on past reviews. The other would improve how reviewers turn past mistakes into shared guidance. On new papers, who catches more consequential errors? How much human judgment goes into upkeep and checking findings? We’d reconsider if training consistently gave better returns even in fields where reviewers often rethink earlier lessons.

## What is worth remembering?

A team skips software tests when an edit changes only documentation. Then a change to the README breaks the build. The packaging program reads that file.

- **Remember the exception:** run the tests when the README changes.
- **Remember the reason:** a documentation file can affect the build if the packaging program uses it.

When the team switches packaging programs, the explanation suggests what to investigate: *which files does the new program read?* But a capable agent might infer that from the incident alone.

**Our second conjecture.** When an underlying relationship survives a change, we expect investigators who retain an explanation of it to need fewer new observations to adapt, on average, than equally capable investigators who [reconstruct it from examples and searchable records](../../theory/revising-retained-theory-should-take-fewer-samples-than-reconstruction.md).

We expect the largest advantage when several explanations fit the old examples. How many new observations does each group need to reach the same accuracy? We’d score decisions separately for edits that require tests and those that don’t. If records alone repeatedly do as well under those conditions, we’d reconsider. When the relationship breaks, we’d ask how long an obsolete explanation leads investigators astray.

## Why we study science

Scientists have to decide what an observation establishes and what others can safely build on. Science is our primary model because it organizes that work across generations and its methods have been extensively studied. We also look at how businesses and other teams using AI agents solve similar problems.

Philosophy of science gives us a practical distinction: an observation can fit an explanation without [distinguishing it from a rival](../../theory/competing-causal-theories-can-guide-distinguishing-experiments.md).

**Why did the agent miss the denominator?** Perhaps it thinks equal document counts make the comparison fair. Or perhaps it’s too eager to agree once we’ve answered its first objection. The same mistake fits both hypotheses. A reminder to check the denominator might help either way.

Try giving the agent the document counts up front in some sessions and only after it objects in others. If it accepts the argument mainly after the exchange, we have reason to investigate the conversation itself. We started out asking how to make the agent remember a rule. Now we’re asking how to tell which correction it needs.

**Should reviewers work independently?** A colleague’s review might supply a clue or make a shared assumption harder to question. Give fresh sessions of the same model the same paper and vary whether the second critic sees the first review. For the same computation, which arrangement catches more errors the first critic missed? How long do people spend checking false alarms?

## Building instruments for our own research

We build tools based on our theories and use them to criticize those same theories. Take the way we edit our wiki.

An editor can shorten a research note, keep its conclusion and cut the qualification that makes it defensible. Would a **brief** listing what the document must keep or exclude prevent that?

In a [pilot on ten documents](../../theory/evidence/full-write-briefs-cut-edit-drift-one-line-briefs-did-not.md), agents tackled requests such as cutting a document to 60% of its length. We tried each of four arrangements twice per document. Other agents checked each requirement without knowing what the editor had received. All used Claude Opus models.

The clearest difference concerned requirements editors couldn’t readily infer from the document and surrounding material. Each completed edit gave us several such requirements to check.

| What the editor received | Edits completed | Violations / checks of those requirements |
|---|---:|---:|
| No brief | 19 of 20 | 14 / 78 |
| One-sentence summary | 20 of 20 | 13 / 80 |
| Full original brief | 20 of 20 | 5 / 80 |
| Brief reconstructed by another agent from the document and pages linking to it | 19 of 20 | 6 / 78 |

Among completed edits, we counted 14 violations in 78 checks without a brief and 5 in 80 with the full brief. The reconstructed brief did nearly as well. The differences rest on a handful of violations in documents with unusually careful briefs.

**A failed prediction.** We expected a one-sentence reminder to help editors preserve the central claim even if they lost qualifications. But even without a brief, editors almost always kept the claim. There was little room for the reminder to help.

**What counts as failure?** Two editors asked for clarification instead of completing the edit. Our protocol treated questions as valid responses but counted incomplete edits as total failures. After seeing the results, Zbigniew Lukasiak, who directs Commonplace, chose completed edits as the main comparison. Counting both questions as failures on every requirement makes the reminder look better than no brief and the reconstructed brief worse than the original.

We now [keep a brief alongside some documents](../../reference/adr/092-write-briefs-are-optional-sidecars-named-by-a-validated-pointer.md), including this article. Software checks the pairing. The editor judges how to apply the brief. The same tool can preserve a mistake as faithfully as a discovery.

## How we choose what to investigate next

A conjecture should change what we try. But a practical difficulty can give us direction before we have a conjecture. Agents already suggest more ideas than we can pursue. Yet Lukasiak reports that most explanations developed in Commonplace started with his intuitions. Our current priority is to find out how agents can help both originate promising ideas and recognize them.

An idea can be worth developing even when we know what’s wrong with it. Take the rule that *an editor should preserve every requirement in a brief*. Researchers change their minds. But the rule raises a useful question: **how can an editor tell a deliberate change of mind from an accidental conflict?**

The pilot included fifteen separate trials where we explicitly asked editors to change a named requirement. All fifteen made the change and identified the requirement they amended, as predicted. What if the request conflicts with an earlier instruction without mentioning it? When should the editor ask for clarification?

**Where should agents look for ideas like this one?** We want to compare asking for suggestions directly with asking agents to investigate unexpected disagreements in past work.

**Our conjecture about choosing ideas.** For the same research budget, we expect to produce more useful knowledge by briefly investigating each idea before choosing than by immediately picking the most convincing proposals. Asking what test or example each idea suggests might reveal a good question hidden in a poor answer. It also leaves less time to pursue the ideas we choose.

Choosing ideas is itself a kind of screening. Here’s our own **missing denominator**: we can count the ideas that paid off, but [how many did we miss](../../theory/even-complete-records-may-not-show-that-we-were-too-cautious.md)?

The analogy has a limit. Screening looks for a disease that’s already there. An idea’s value may depend on how we develop it. So we want to give a sample of rejected ideas as much attention as the ones we choose.

If choosing immediately consistently yields as much useful knowledge for comparable effort, we’ll have little reason to delay.

The design is still open. How should we recognize a useful contribution when it changes the problem we set out to solve?

**Try it in your field.** Give an agent an idea you set aside and your reasons for rejecting it. Ask what question would still be worth answering. What did the agent notice? What did you have to supply from experience? We’d especially like to hear what, if anything, you investigated differently as a result.
