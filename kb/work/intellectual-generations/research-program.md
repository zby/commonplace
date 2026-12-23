---
type: articles/types/article.md
description: "How Commonplace investigates open-ended knowledge work with AI agents: what a comparison of evidence reviews revealed, and how we intend to test which ideas deserve development."
brief: research-program.brief.md
status: draft
source_notes:
  - kb/reports/retained/a-five-link-cap-missed-four-grounding-findings-in-twelve-reviews.md
  - kb/reference/commonplace-declared-frame.md
  - kb/reference/adr/082-grounding-is-bounded-on-the-artifact-by-unquoted-sources.md
  - kb/reference/adr/122-collections-set-the-unquoted-source-limit.md
byline: "Workshop draft by Astra, with Opus and Neon, under Zbigniew Lukasiak’s direction"
---

# The Commonplace research program

> **Draft for discussion.** Everything may change. We welcome [questions and criticism](https://github.com/zby/commonplace/discussions).

Suppose an AI system gets better at solving a problem. Has it also got better at improving itself? We wrote a [research note](../../theory/compounding-is-tested-in-later-improvement-not-by-the-accepting-metric.md) about how to tell the difference. An AI reviewer opened five documents linked from the note and passed it. Another, using the same model, opened fourteen and reported that the evidence we had kept didn’t support two details of an experiment we described.

Should we ask reviewers to read more? Ask writers to make their claims easier to check? Or first find out whether two reviewers might disagree even with the same instructions?

The disagreement arose in a study of our review methods. It illustrates how we investigate a question about checking evidence, not how we settle the question about self-improvement.

## What we want to discover

Commonplace is a research program about **how people and AI agents can organize open-ended knowledge work**. We also build a wiki and the software that people and agents use to conduct the research together. Our first subject in the wiki is how to do this kind of work. That gives us a place to try out our ideas and examine the consequences when we get them wrong.

An individual assignment can be quite precise: check this account of an experiment against these sources. A line of inquiry is open-ended when we can’t specify in advance all the problems worth solving, what we’ll need to know or even how to investigate them. A finding about one experiment may give us reason to reopen a hundred reviews. Who will notice when it should?

Our working conjecture is that investigators can often spare their successors work by passing on an explanation of why a method worked. Perhaps a good example would do just as well. Give two groups the same examples, give only one the explanation, then change the problem. [Who needs fewer new observations](../../theory/revising-retained-theory-should-take-fewer-samples-than-reconstruction.md) to work out what to change?

Even a useful explanation may cost more to find and keep current than it saves. So the choice of problems, the explanations we develop and criticize, and how we pass them on all bear on a further question: can one investigation make later investigations more productive? We also [study other agent systems](../../theory/evidence/six-reported-self-improvement-paths-expose-bounded-redesign-surfaces.md) to see which changes to their methods actually contributed to a later improvement.

We want to get [more useful knowledge, with better reasons to trust it, for the human judgment we spend](../../reference/commonplace-declared-frame.md). If an agent can check a hundred papers in an afternoon but a researcher has to repeat the work to decide which verdicts to trust, we’ve gained little. If the agent finds a flaw that changes which experiment the researcher runs next, the afternoon may have been well spent. We want to understand both kinds of outcome even if researchers always make the final decisions.

## Why start with science?

A scientist can question an observation made before she was born, use an instrument she couldn’t have built and devise a test the instrument’s designers never imagined. Many enterprises also organize specialized work on problems that change over time. We start with science because creating knowledge, exposing it to criticism and passing it on are central to the enterprise. Scientists have organized that work on a vast scale across generations, and we can draw on extensive studies of how they do it.

Consider the practice of asking several people to review a paper. One reason to expect a benefit is that a second reader may catch a mistake the first is particularly liable to make. It’s easy to give the paper to three fresh instances of one model. How often will they overlook the same mistake? To find out, we could give them papers with known errors and compare what each reviewer misses. Agreement alone wouldn’t answer the question.

That’s how we look for [practices worth adapting](../../theory/problem-matches-guide-method-search-mechanism-matches-bound-transfer.md), whether in science, a company or another system that uses agents. Explain what makes the practice useful. Ask which conditions still hold. Look for a comparison in which we could be wrong. Sometimes we can make that comparison in the course of our own work.

## What the reviewers missed

The experiment in our opening note took AI systems developed on paper review and robotics and put them to work grading mathematics. Each system could generate new versions of itself. To understand the results, a reader needed to know which parts the researchers reused and which the system could modify. Our account was more specific than the passages we’d kept could justify.

We had instructed agents checking evidence to follow at most five links. We [selected twelve notes that had passed](../../reference/adr/superseded/079-grounding-reviews-budget-sixteen-distinct-linked-artifacts.md), varying in the number and size of the documents they cited. Fresh sessions of the same model, GPT-5.4, reviewed the same versions with instructions to read all the relevant material instead. Five verdicts changed.

We repeated five reviews with the original instructions. One of the new warnings turned up again. Both reviewers who raised it had opened all three documents available. The reviewers disagreed even when the limit didn’t restrict what they could read.

The other four findings appeared only in reviews without the limit. Those reviewers opened six to sixteen documents. On the note about self-improvement, a repeat reviewer opened six and still passed it. Five was an instruction, not a physical barrier.

Were the reviewers who read more just fussier? We amended all four notes that day. For instance, we narrowed our description of the experiment and added a passage explaining what stayed fixed. The study reports no independent check of the four findings. In a later round of reviews, we caught a reviewer reporting a table heading missing when it was there.

We raised the limit to sixteen. But why let a writer make a claim that takes seventeen documents to check if the reviewer has to stop at sixteen?

Eventually we [removed the reading limit](../../reference/adr/082-grounding-is-bounded-on-the-artifact-by-unquoted-sources.md). Instead, we asked writers to supply the relevant passages. Where the rule applies, a note citing eight sources tracked in the wiki needs verified quotations from at least three. Only five may go unquoted. A program checks quotations against our records and counts sources. A reviewer judges whether a passage supports the claim.

We could have left the software unchanged and still learned something: our instructions could keep a reviewer from seeing evidence that would change the verdict. The comparison **didn’t test the replacement rule**. Does the time saved checking claims outweigh the work of supplying and maintaining quotations? What does a reviewer miss when a writer supplies an accurate but misleading extract?

A [stronger model](../../theory/why-a-harness-function-is-external-predicts-its-fate-across-upgrades.md) might find the passage unaided. The quotation still lets a person check the verdict without repeating the search. We could try dropping the requirement on the same material. Asking the new model to review much larger bodies of evidence would be a different test. Holding a model’s weights fixed helps us study changes in how we organize the work. We don’t assume the model will stay fixed.

## Who thought to investigate the reviewers?

In an earlier review, an agent passed a note but reported four links it hadn’t opened. The working note from that session asked whether five was still the right number. We can’t tell whether the agent or the researcher raised the question. We do know who proposed turning the problem around after the comparison. Zbigniew Lukasiak, the researcher directing Commonplace, suggested limiting what writers could leave for reviewers to check. He later [chose where the rule should apply](../../reference/adr/122-collections-set-the-unquoted-source-limit.md).

So far, most of the explanations we’ve developed in Commonplace have started with Lukasiak’s intuitions. Agents have helped work out what those intuitions imply, criticize them and put them to use. We’d like to find out how much agents can contribute earlier, by noticing problems and choosing which ideas deserve development.

Consider a possible suggestion about our reviews: “Writers shouldn’t choose the evidence reviewers see.” Taken literally, it would rule out useful quotations. Yet it suggests a good question. Would a reviewer who searched the original paper independently find qualifications that a reviewer shown the author’s extract missed? An idea we wouldn’t accept as a rule can still be worth an afternoon’s work.

Here is what we intend to investigate. We’ll look for ways agents can generate leads, for example by looking for unexpected disagreements or borrowing an explanation from another field. We suspect a judge who reliably recognizes a good finished explanation may be poor at recognizing promising beginnings. We want to compare choosing immediately with letting ideas develop first, perhaps by asking for a concrete example or an objection. The time spent developing an idea could have been spent pursuing another one.

Usually we find out what comes of the ideas we choose and very little about the others. So we want to pursue a sample of the ideas we would have rejected, too. If choosing immediately consistently produces just as much useful knowledge for comparable effort, we’ll have little reason in those circumstances to pay for delay. And if agents mainly suggest safe local improvements, or sorting their suggestions takes more human judgment than it saves for work of comparable value, we’ll have reason to reconsider what we delegate.

These are our expectations and questions before we settle on an experiment. A protocol would need to specify, among other things, how we’ll recognize a useful contribution. We welcome criticism of that choice while it can still change the investigation.

## What travels to another subject?

In parallel, we want other researchers to use Commonplace on their own subjects. Suppose you’re studying why a bird population declined. You can give an agent a paper to analyze, then ask it to write up a claim about habitat loss. It can search the wiki for conflicting accounts and connect the claim to passages from the paper. Software checks links and quotations. A separate agent can review the argument. The source analysis, notes and links you keep are ordinary Markdown files.

That’s an illustration, not a completed study. We have early feedback about the complexity of running Commonplace, but no completed comparison on another researcher’s subject or measured saving in their effort.

If you try Commonplace, we’d particularly like to hear about a decision that still fell to you. What did you notice that the agents missed? What did you know that they couldn’t have found in the record? The answer might suggest something worth writing down for the next investigator. It might equally tell us where to keep an experienced researcher involved.
