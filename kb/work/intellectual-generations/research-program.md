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

Commonplace studies **how people and AI agents can organize open-ended knowledge work**. A researcher can give an agent a precise assignment, such as checking an account of an experiment against the original paper. The research itself is open-ended. We can’t specify in advance all the problems worth solving, what we’ll need to know or how to investigate them.

We study how investigators choose problems, develop explanations, judge them and pass knowledge on, and how they can get better at all four. We try out our ideas in our own research, using a wiki and software we build for the purpose. A typical wiki note explains a claim and links to supporting documents, including other notes and our accounts of published studies.

To rely on an agent’s work, we need to know what it checked. We found a flaw in the instructions we gave AI agents reviewing notes in our wiki. We asked them to check whether the evidence supported the claims, but told them to follow at most five links. We didn’t require them to report what they skipped. A reviewer could check only part of the evidence and give a verdict that [looked like a complete review](../../theory/a-note-is-an-atomic-step-relative-to-the-check-that-reads-it.md).

We’ll describe how we investigated that problem and what we plan to study next: how agents might help us recognize ideas worth pursuing in the first place.

## What we want to discover

Our [practical aim](../../reference/commonplace-declared-frame.md) is to make better use of human judgment. For the judgment researchers put in, we want them to get more useful knowledge and better reasons to trust it. If an agent checks a hundred papers in an afternoon but a researcher has to repeat the work to decide which verdicts to trust, we’ve gained little. If the agent finds a flaw that changes which experiment the researcher runs next, the afternoon may have been well spent. Both outcomes matter even if researchers always make the final decisions.

Much of the potential gain comes from being able to use earlier work without repeating it. The risk is that the next investigator may rely on a result without knowing what nobody checked. In a [companion essay](../../articles/can-fixed-weight-ai-agents-sustain-open-ended-progress.md), we imagine an astronomer relying on a camera calibration. She doesn’t know that earlier tests always kept each star on the same patch of the detector. When a star’s image moves to a less sensitive patch, the star appears to dim. Like the reader of a partial review, she has no warning that she’s relying on a check no one made.

Even so, the calibration spares her a great deal of work. That points to the broader question behind our research: **can one investigation make later ones more productive?** We’re interested in any way this can happen, in our own work or in [other systems that use agents](../../theory/evidence/six-reported-self-improvement-paths-expose-bounded-redesign-surfaces.md). A better result today isn’t enough to show it. We have to look at [what happens in later work](../../theory/compounding-is-tested-in-later-improvement-not-by-the-accepting-metric.md).

So far we’ve looked into three possibilities, and we haven’t yet tested any of them in an experiment.

The astronomer’s calibration illustrates the first: a result that others can [rely on without mastering the work behind it](../../theory/abstraction-can-remove-prerequisites-for-the-next-advance.md). The companion essay asks how far a community could advance that way.

The second is to pass on an explanation of why a method worked. We conjecture that it helps the next investigator adapt the method when the problem changes. But good examples alone might do just as well. To find out, we could give two groups the same examples and only one of them the explanation. Then we’d change the problem and compare [how many new observations](../../theory/revising-retained-theory-should-take-fewer-samples-than-reconstruction.md) each group needs to adapt.

The third is to keep a guide to past decisions, so that nobody has to search the original records each time. But the guide has costs of its own: someone has to keep it current, and its users have to find and read the relevant part. As the records grow, we’d like to compare [the total cost of each approach](../../theory/raw-accumulation-does-not-create-usable-memory.md) for decisions of similar quality.

## Why we start with science

Science is our main model because creating knowledge, exposing it to criticism and passing it on are central to scientific work. Scientists have organized that work on a vast scale across generations. A scientist can question an observation made before she was born, use an instrument she couldn’t have built and devise a test its designers never imagined. We can draw on extensive studies of how scientists do this.

Businesses also organize specialized work on problems that change over time. Whether we find a promising practice in science, a company or another system that uses agents, we ask [what makes it useful](../../theory/problem-matches-guide-method-search-mechanism-matches-bound-transfer.md). Then we look for a way to test whether the same conditions hold for our agents.

For instance, asking several people to review a paper can help when they tend not to miss the same mistakes. We can easily give a paper to three fresh sessions of the same model. But all three might [overlook the same mistake](../../theory/error-correction-works-above-chance-oracles-with-decorrelated-checks.md). To find out how often that happens, we could give them papers with known errors and compare what each reviewer misses. Measuring agreement alone would tell us little: three reviewers can agree and all be wrong.

## What the five-link limit hid

When we [reviewed the same twelve notes with and without the five-link limit](../../reports/retained/a-five-link-cap-missed-four-grounding-findings-in-twelve-reviews.md), four problems came to light only in the reviews without the limit. Each of those reviewers opened between six and sixteen documents. That’s evidence that the limit could hide problems.

All twelve notes had passed review under the limit. Fresh sessions of the same model, GPT-5.4, then reviewed the same versions with instructions to read all the relevant material. Five verdicts changed. One of those changes came from disagreement between reviewers, not the limit: the note had only three documents available, so the limit made no difference, and the verdict also changed when we repeated the original review. We repeated the review of only one of the other four notes. It passed again under the limit, while the reviewer who opened all fourteen of its documents found two details inadequately supported. For that note, the repeat strengthens the case that the limit hid the problem. Ordinary disagreement could still explain the other three changes.

We took the findings seriously enough to amend all four notes. The study reports no independent check of the four findings. Reviewers can raise false alarms: in a later round, a reviewer reported a table heading missing when it was there.

## What we changed and what we still need to test

We first [raised the limit to sixteen](../../reference/adr/superseded/079-grounding-reviews-budget-sixteen-distinct-linked-artifacts.md). That allowed enough reading for every finding in our sample, but the next note could still need seventeen documents to check.

Zbigniew Lukasiak, the researcher directing Commonplace, proposed reducing the work writers leave to reviewers. We [removed the reading limit](../../reference/adr/082-grounding-is-bounded-on-the-artifact-by-unquoted-sources.md) and asked writers to supply the relevant passages. Lukasiak later [chose where the rule should apply](../../reference/adr/122-collections-set-the-unquoted-source-limit.md). The new rule counts sources left unquoted. A note on theory, for example, may cite up to five sources without verified quotations, so one that cites eight needs quotations from at least three. A program checks quotations against our records and counts sources. A reviewer judges whether a passage supports the claim.

We’d have learned about the weakness in our instructions even if we’d never changed the rule. The comparison **didn’t test the new requirement for quotations**. To find out whether it makes later work more productive, we’d compare reviews of notes prepared with and without it, and let both groups of reviewers read without a limit. Do reviewers catch as many problems for less total work, including the work of supplying and maintaining quotations? The problems should include those a reviewer might miss when a writer supplies an accurate but misleading extract.

A [stronger model](../../theory/why-a-harness-function-is-external-predicts-its-fate-across-upgrades.md) might no longer need writers to find the relevant passages. A person checking its verdict might still need the quotations. To see whether we could drop the requirement, we’d compare the effort and accuracy of both reviewers and human readers on the same material. Giving the new model much larger reviews would answer a different question.

## Our next priority: choosing ideas worth developing

Before we could compare reviews, someone had to decide that the reading limit was worth investigating. An agent had passed a note but volunteered that it hadn’t opened some of the links. A working note from that session, which we haven’t published, asked whether five was still the right number. We can’t tell whether the agent or the researcher raised the question.

Choosing ideas is one part of the program and, we think, the weakest part of our methods today. Most explanations in Commonplace have started with Lukasiak’s intuitions. Agents have helped develop, criticize and apply them. We want agents to contribute earlier. They can already produce plenty of ideas, and we think some will be good. The difficulty is choosing which to develop. A smaller question is where the promising ones come from. Asking agents to look for surprises, such as a reviewer volunteering what it skipped, might give us better leads than simply asking for suggestions.

**We expect that judging ideas too early will sometimes cost us good lines of inquiry.** Even a reliable judge of finished explanations might miss a promising beginning. For example, imagine someone objecting to our new policy: “Writers shouldn’t choose the evidence reviewers see.” We’d reject that as a policy, because it would exclude useful quotations. But developing the objection a little suggests an experiment. Would a reviewer who searched the original paper without seeing the note writer’s extract find qualifications that a reviewer shown the extract missed?

So we want to compare two ways of choosing. In one, we pick which ideas to develop straight away. In the other, we first ask what concrete question each idea would let us test, as we did with the objection to quotations.

Either way, we’ll turn some ideas down. If nobody develops them, [even complete records may not show](../../theory/even-complete-records-may-not-show-that-we-were-too-cautious.md) whether we missed a good one. So we also want to try a sample of the ideas we’d otherwise reject. Most of them may fail, and each takes time we could spend on something else. But if none of the ideas we pursue ever fails, we may simply be [too cautious](../../theory/aiming-for-zero-failures-ignores-what-caution-costs-us.md).

If immediate choice consistently produces as much useful knowledge, without taking more of researchers’ judgment or more work overall, we’ll have little reason in those circumstances to delay the choice. We’ll also reconsider what we delegate if sorting agents’ suggestions costs more human judgment than the results are worth, for instance because most of them are safe local improvements.

We’re stating our expectations before settling on an experiment. A protocol would need to specify, among other things, how we’ll recognize a useful contribution. We welcome criticism of that choice while it can still change the investigation.

## Using Commonplace on other subjects

In parallel, we want other researchers to use Commonplace on their own subjects. Suppose you’re studying why a bird population declined. You can give an agent a paper to analyze, then ask it to write up a claim about habitat loss. It can search the wiki for conflicting accounts and connect the claim to passages from the paper. Software checks links and quotations. A separate agent can review the argument. The source analysis, notes and links you keep are ordinary Markdown files.

We have early feedback about the complexity of running Commonplace, but no completed comparison on another researcher’s subject or measured saving in their effort.

If you [try Commonplace](https://github.com/zby/commonplace), we’d particularly like to hear about a decision that still fell to you. Tell us what you noticed that the agents missed and what you knew that they couldn’t have found in the record. Your experience may suggest something worth writing down for the next investigator. It may equally tell us where to keep an experienced researcher involved.
