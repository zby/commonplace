---
type: articles/types/article.md
description: "The Commonplace research program tests whether agents can improve shared methods with fixed models and expert hours. It compares investments in continual learning, reconstruction costs, the value of explanations and ways to choose research ideas."
brief: research-program.brief.md
status: draft
source_notes:
  - kb/notes/are-searchable-raw-logs-enough-for-agent-memory.md
  - kb/theory/theory-and-capacity-building-make-the-same-kind-of-commitment.md
  - kb/theory/definitions/representational-form.md
  - kb/theory/localized-retention-pays-where-change-is-sparse-in-a-matching.md
  - kb/theory/readable-artifact-loop-is-the-tractable-unit-for-continual-learning.md
  - kb/notes/how-can-we-test-whether-an-agent-improves-its-own-methods.md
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

**Can a community of AI agents keep making discoveries if every new agent starts with the same model?**

Imagine that one agent finds a flaw in a paper and adds a question to a review checklist. A second agent follows the checklist and still misses the same flaw in another paper. It works out why the question was misleading. Reading that explanation, a third agent thinks of an experiment neither predecessor proposed.

We suspect that today’s language models can already do much of this work. What would let that sequence continue?

**Our bet is that we can improve the next review without giving the next reviewer a better model or more time.** Give the earlier agents more computation to investigate mistakes, try alternatives and revise the methods they pass on. Hold fixed the hours people spend directing and checking the work. We expect the methods to keep improving as the computing budget grows.

The gains might soon level off. If a person has to spot every promising idea and check every proposed change, more computation may simply give us more work.

Commonplace is a research program about how people and AI agents can organize open-ended knowledge work. We can’t anticipate all the problems worth solving, let alone specify the methods we’ll need. Our practical question is how to produce more useful knowledge, with better reasons to trust it, for a given amount of human judgment.

## What can one reviewer teach the next?

Suppose we ask an agent to find a weakness in this argument:

> Our new review procedure found twice as many errors. It must be better.

The agent asks whether we reviewed more documents. We tell it the number was the same. Now it accepts the conclusion.

**Twice as many errors out of how many?** If the documents contained twice as many errors to begin with, we caught exactly the same fraction. The agent missed the denominator.

An information retrieval researcher might ask, *Did recall improve?* A doctor whose new screening procedure detects more cases faces the same question: *Did sensitivity improve?* In both fields we want to know whether we found a larger fraction of what was there.

What would it take to [correct the agent’s mistake once and for all](../theory/questions/can-we-fix-an-llms-mistake-once-and-for-all.md)? We could train the model to ask for the denominator. Let’s see how far we can get with the checklist instead.

Suppose we put “Out of how many?” on the checklist. The next reviewer dutifully asks how many *documents* we reviewed. The question needs to specify what to count. We try “What fraction of all the errors did each procedure catch?”

That’s better advice for document review. But why would an agent reading a medical study consult a checklist about documents? We could explain what the two problems have in common. We could even write a program that flags a comparison if either fraction is missing. A reviewer would still have to judge whether we counted the right things.

If a change the system retains alters what it does later, we say the system has *learned*. Whether it does better is a separate question.

Explanations, instructions and code let us point to a particular sentence or rule and revise it. We call these [localized forms of knowledge](../theory/definitions/representational-form.md#applying-the-labels). An explanation can even do double duty: the same paragraph that tells us why we changed a procedure can guide an agent carrying it out.

The hard part may be finding out what else we changed. [One sentence can affect every review](../theory/localized-retention-pays-where-change-is-sparse-in-a-matching.md). We’d start with [changes whose consequences we can trace and afford to check](../theory/readable-artifact-loop-is-the-tractable-unit-for-continual-learning.md).

## Can more computation buy better methods?

So far we’ve had to spot the ambiguity and rewrite the question ourselves. If every improvement depends on a person figuring out what to write, what would we do with a hundred times more computation?

In his essay [*The Bitter Lesson*](../sources/sutton-the-bitter-lesson-original-essay.ingest.md), reinforcement learning researcher Richard Sutton singles out search and learning as methods that can keep taking advantage of more computation. We could have agents propose alternative questions, try them on arguments with known flaws and keep the changes that help reviewers catch more errors without raising more false alarms. [How we discover what works is a different question from how we record it](../theory/the-bitter-lesson-selects-production-methods-not-representational.md). The result of a computational search can be a sentence.

In [Joel Niklaus’s experiment](../sources/niklaus-evolve-the-harness.ingest.md), a language model proposed changes to the code around a fixed model. A program scored each change and decided whether to keep it. On previously unseen legal tasks, the share of grading criteria met rose from 63.4% to 80.1%, though the system solved only 5% of tasks in full. [People helped steer and repair the process](../theory/evidence/niklauss-harness-loop-relied-on-an-outer-human-reflective-loop.md).

Where we have a reliable automatic test, we can try many alternatives. What interests us most is work where someone has to exercise judgment. Did the reviewer find a serious error, or merely an omission that made the paper harder to read? If agents make those judgments, how much of their work will people have to check?

### What did the next reviewer inherit?

Suppose an agent gets twice as much computation and catches more errors. Perhaps it read the paper twice. To find out whether it [improved the method](../notes/how-can-we-test-whether-an-agent-improves-its-own-methods.md), we’d separate the work of revising the procedure from the work of using it.

**First, vary the budget for revision.** Give several groups the same model, starting procedure and practice papers. In the comparison we care most about, agents must find the flaws in those papers and judge proposed revisions without an expert answer key. In a parallel comparison, give them a list of errors identified by experts. If only the second approach works, we’ve learned something important about how much judgment we still have to supply.

In each comparison, double the computation available for investigating mistakes and testing revisions in successive trials. Hold expert hours fixed. Charge the time spent preparing any answer key, directing the work, checking findings and judging proposals, including those we reject.

**Then hold the budget for each review fixed.** Give fresh agents the original or a revised procedure. Test them on unseen papers from the practice field and, separately, from an unfamiliar field. That way we can tell whether a better method failed to travel. On both sets, experts would identify serious errors independently of the tests the agents devise. With a ceiling on false alarms, what fraction of those errors does each group catch?

We’d choose the range of budgets and the smallest gain worth a doubling before we see the results. Our prediction is that each doubling within that range will yield at least that gain on fresh papers in the practice field, even without the answer key. If the gains soon level off or depend on increasing expert hours, we’d reconsider. A run of successes would tell us about the range we tested, not how long improvement can continue.

This is a test of one step in the opening story. Can a successor catch errors its predecessors missed? It won’t tell us whether the third agent can think of a worthwhile new experiment. We’ll return to that problem when we ask how to choose research ideas.

### Was improving the procedure worth the cost?

A better procedure might still cost more to develop than it saves. At each budget we’d compare three ways of spending the same total resources over a whole series of reviews:

- Revise the procedure and pass it on.
- Start each paper with the original procedure and spend the savings on independent reviews and extra checks.
- Keep the original procedure but let reviewers search the record of earlier reviews.

If deeper reviews work just as well, the revisions haven’t earned their cost. If the third group keeps up, a searchable record may be enough.

In all three cases experts still set the standard for a good review. Could agents improve that standard too? An agent might notice that our scoring procedure rewards finding several minor errors more than finding one that overturns a paper’s conclusion. That would give us a reason to change the experiment itself.

## Where should we invest in continual learning?

So far we’ve held the model fixed to isolate what agents can learn from one another. If we could also change the model, would we still bother with the checklist?

For a stable rule applied thousands of times, the [recurring cost of finding and interpreting it](../theory/one-case-for-continued-weight-updates-rests-on-the-recurring-cost-of.md) could outweigh the cost of training. And training gives us a way to decide what to change. Given an example and a measure of error, backpropagation tells us how sensitive that measure is to small changes in each weight.

Now suppose a reviewer misses a flaw. Should we revise the checklist, the explanation behind it or the instructions for consulting it? We know of [no equally general method for tracing responsibility](../theory/credit-assignment-without-a-chain-rule-is-a-debugging-problem.md) through thousands of interacting instructions, records and checks.

There’s a deeper objection. **What if forming new concepts requires further training?** In a [joint interview](../sources/sutton-javed-why-ai-models-stop-learning.ingest.md#quotes), Sutton and Khurram Javed describe their approach to continual learning. They founded Oak Lab to build agents that keep learning from experience. Javed distinguishes supplying context from changing weights. Sutton points to the formation of new concepts during training and wants that process to continue.

We share that ambition. We suspect that today’s models, with software to help them assemble evidence and test proposals, can form and assess useful new concepts without further training. But an idea can be [new to our investigators without being new to the model](../theory/the-bitter-lesson-selects-production-methods-not-representational.md#open-questions). Better reviews could come entirely from making better use of familiar distinctions. And if the reviews stop improving, perhaps the agents had good ideas that our tests failed to recognize.

We can investigate the economics of the two approaches without settling the question of concept formation. We need to distinguish where the next investment will pay off from which methods will remain useful in the long run.

**Where will research pay off most today?** For much of open-ended knowledge work, we expect a greater return from improving how agents acquire, criticize and reorganize knowledge in localized forms — explanations, instructions and code — than from investing the same resources in better ways to update weights.

Consider a series of experiments where each result suggests the next question. [Shortening the time between experiments can accelerate discovery](../theory/shorter-learning-loops-can-accelerate-discovery.md). We can edit a checklist in seconds. Even if a training system can update a small set of weights just as quickly, how soon can we trust either change?

If we know which reviews use a rule and can trace its effects, we may need to recheck only those cases. A weight update whose effects are harder to trace may require much broader testing. If we can isolate and check the effects of the weight update just as easily, that advantage disappears.

A fair comparison would take more than a contest between two teams. We’d want several teams starting with the same system and comparable development budgets, randomly assigned to improve either training or the use of localized knowledge. We’d fix the number of reviews before starting and report results along the way, since training may cost more up front. We’d reconsider if investment in training consistently yielded a larger share of serious errors caught within the same limits on computation, expert time and false alarms, even where reviewers often rethink earlier lessons.

**Will the two ways of learning keep complementing each other?** A [stronger model might no longer need](../theory/model-upgrades-obsolete-notes-by-function-rather-than-uniformly.md) a reminder to check the denominator. But suppose we change our rule for counting serious errors three times in a week. What matters for training is how often we’ll use each version *before we replace it*. As some rules settle, new investigations give us others to reconsider.

We suspect that [combining training with revisions to instructions or code will retain an advantage](../theory/learning-in-several-forms-may-stay-competitive-as-compute-grows.md). To test this prediction we’d vary what each system can change between papers. One could update only weights, another only instructions or code, and a third could do both.

The mixed system could simply imitate either alternative. We’re predicting more than a tie. On work that combines stable lessons with frequently revised ones, we expect the mixed system to catch a larger share of serious errors than **each** alternative by a margin worth the extra work of combining them.

We’d set that minimum margin in advance and keep it fixed as we raise the computing budget in stages. Expert hours and the ceiling on false alarms would stay fixed too. Even if the mixed system wins every time, a lead clearly smaller than the minimum at any higher budget would count against our prediction.

These comparisons can give different answers. A mixed system could stay ahead even if all three stopped improving. And the next year of research might pay off most in training even if the best systems still revise written instructions.

## How much of the past must we reconstruct?

Our bet gives each new reviewer the same time to do the work. But every earlier investigation can add another rule, exception or explanation to read. If we make the reviewer work through all of it, the cost of using what the community has learned may soon consume the entire review budget.

Even to study this problem, we had to [commit to a way of organizing the work before we knew whether it would succeed](../theory/theory-and-capacity-building-make-the-same-kind-of-commitment.md). We chose a shared wiki, where the same exchange about document counts can serve as evidence in investigations of both medical screening and how agents respond to criticism.

Links help the next investigator find the exchange. What would let her use a result without having to reconstruct the argument behind it?

A mathematician may spend years discovering a proof that a colleague can understand in a week. Even a week would be a considerable expense if everyone who used the theorem had to read the proof. **A theorem we have grounds to accept can spare us that week.**

Suppose we use ten such theorems to prove a new one. Our proof must establish that the assumptions of all ten hold where we use them. Someone applying *our* theorem needs to check only that its assumptions hold in the new case. The work of checking those ten applications can serve everyone who uses our result.

This is one sense in which **abstraction is a form of compression**. A few lines stating a theorem can stand in for hundreds of pages of reasoning. We can keep the proofs available for criticism without requiring every mathematician to study them.

What if following all those proofs would take longer than a mathematician’s lifetime? Now the question is whether the next discovery is possible at all. Even if preparing results for others to use costs the community more work in total, it may bring the next step within one investigator’s reach.

Our companion essay, [*The forgetful scientists*](./the-forgetful-scientists.md), asks whether agents can keep making discoveries once the work they build on exceeds what any one agent can reconstruct in a session.

A larger context window lets an agent read more at once. Abstraction lets it [build on work that won’t fit](../theory/abstraction-can-remove-prerequisites-for-the-next-advance.md). We expect to need both as [our ambitions grow with our capabilities](../theory/scaling-absorbs-scaffolding-at-fixed-difficulty-not-at-the-frontier.md).

### When does it pay to keep intermediate results?

An agent can work through the logs of earlier investigations in stages, recording intermediate conclusions as it goes. [Why discard that work](../notes/are-searchable-raw-logs-enough-for-agent-memory.md#logs-alone-make-the-agent-repeat-its-work) if another investigator might need the same results for a different purpose?

Consider [what it takes to make a result reusable](../theory/llm-recompute-cost-inverts-the-store-vs-recompute-default.md#what-does-it-cost-to-keep-work-already-done). A later investigator might find the conclusion in seconds yet spend hours working out whether to trust it. Which assumptions did it depend on? Who checked them? Did later findings overturn it?

We could leave each investigator to reconstruct those answers from the logs. Or we could maintain an account of what we know and the conditions under which others can rely on it.

**Our prediction about reconstruction costs.** In investigations where new discoveries build on earlier ones, the cost of repeatedly reconstructing what we know will grow faster than the cost of maintaining and using an up-to-date account of it.

Why should reconstruction become relatively more expensive? Checking one result may send us back to several earlier investigations, each with its own dependencies. As in the proof, we’d like to establish once what follows under stated conditions, so the next investigator can check just those conditions. The history behind a result can then grow much faster than the work of applying it.

Of course, the library grows too. We have to find the right account and [check that it still holds](../theory/checking-retained-results-trades-cost-against-reliance-risk.md). If a change to one assumption forces us to revisit dozens of later conclusions, upkeep alone could consume the savings.

There’s also a benefit to working things out afresh. Different sessions of the same model can produce different explanations of the same evidence. Repeating the search might turn up a better one, though we have to count the work of judging the alternatives.

To test that prediction, we’d compare two costs at successive stages of an investigation:

- **Reconstruction:** working out again from the logs which earlier results still hold and why.
- **Reuse:** preparing results for others to use, finding them, checking them and keeping them current.

We’d require equally reliable conclusions and exclude the work the original investigation required in either case. We’d track both the total cost to date and the extra cost of each stage.

The ratio of total reconstruction cost to total reuse cost can rise simply because we spread a one-time expense over more uses. Suppose preparing a result costs ten hours, using it costs one hour each time and reconstructing it costs two. After ten uses, both approaches have cost twenty hours. After thirty, reconstruction has cost sixty hours and reuse forty. Yet each additional use still costs one hour against two.

To find out whether *deeper dependencies* make reconstruction relatively more expensive, we’d compare investigations with the same number of reuses. In one, a result might depend directly on a single experiment. In another, checking it might require tracing a chain of earlier conclusions.

We predict that the ratio of reconstruction cost to reuse cost for the next step will rise as the chain of dependencies deepens. If reconstruction always takes twice as long, keeping the account pays off but our prediction is wrong.

## What makes explanations valuable?

With a fixed budget for the next investigation, how much is it worth telling the agent? A rule might be enough to prevent a repeat of yesterday’s mistake. What would help it anticipate tomorrow’s?

Suppose a team skips software tests when an edit changes only documentation. Then a change to the README breaks the build. The program that assembles the software package reads that file.

The team could **remember the exception**: run the tests when the README changes. It could also **remember the reason**: a documentation file can affect the build if the packaging program uses it.

When the team switches packaging programs, the explanation suggests a question the exception doesn’t: *which files does the new program read?* One look at its configuration might tell us to test changes to three other files before we’ve seen a single build fail.

We expect explanations to earn their keep especially when investigators repeatedly have to adapt earlier results to new circumstances. They might [need fewer new observations](../theory/revising-retained-theory-should-take-fewer-samples-than-reconstruction.md) or spend less time deciding what to observe. But a capable agent might check the configuration given just the README exception.

To test [what the explanation adds](../notes/what-does-a-learning-system-gain-by-retaining-a-theory.md), we could give both groups the README rule and searchable records of the same failures. Tell only one group why the rule worked. Count both the new observations each group needs and the total work: reading a configuration takes time even if no build fails. If the savings across successive changes rarely cover the work of writing, checking and revising the explanations, we’d reconsider.

The theorem spares us work we’d otherwise have to repeat. The explanation of the broken build does something else: it can [tell us where to look for something we hadn’t anticipated](../theory/first-principles-reasoning-selects-for-explanatory-reach-over.md). We don’t yet understand the connection. When a principle lets us replace a long list of facts with a short account, is that also what helps us discover something new?

## What can we learn from how scientists work together?

Science gives us centuries of experience organizing the work of producing, criticizing and improving explanations. We want agents to do something scientists routinely ask of one another: build on a result, but leave others the means to challenge it.

Suppose a reviewer discovers that two studies used different definitions of a serious error. If the authors published only the rates, she may have to repeat both reviews. If they kept the disputed cases and their reasons for counting each one, she may be able to recalculate both rates on common terms. What we pass on determines how much a successor can afford to question.

We turn to philosophy of science for help in formulating the problems we investigate. When several explanations fit the same observation, for example, we can ask [what further observation would distinguish them](../theory/competing-causal-theories-can-guide-distinguishing-experiments.md).

**Why did the agent miss the denominator?** Perhaps it treats equal document counts as sufficient for a fair comparison. Perhaps it tends to favor the user’s view, a behavior called *sycophancy*. Or perhaps it simply stops looking for flaws once someone answers its first objection.

We could give the document counts up front, have the user supply them after the agent objects, or have an independent reviewer supply them at that point. If the agent accepts the argument mainly when the user answers, we’d investigate deference to the user. If either reply tends to end the search, we’d try asking for a second criticism. We started by asking how to make the agent remember a rule. Now we have a reason to try changing the conversation instead.

That possibility matters for the community of reviewers, too. **Should the second critic see the first review?** Reading a colleague’s review might help us follow up a clue we would otherwise have missed. It might also make it harder to question an assumption we now share.

With fresh sessions of the same model, we can repeat the review of the same paper and vary just who sees whose work. For the same amount of computation, which arrangement catches more errors the first critic missed? How much time do people spend checking false alarms in each case?

## What should one editor pass on to the next?

We can test what agents need to inherit every time we revise this article. Suppose we give an agent a fixed amount of time to shorten it. How much of that time should it spend working out what the writer intended?

An editor can shorten a prediction by cutting the condition that makes it defensible. Imagine dropping “where new discoveries build on earlier ones” from our prediction about reconstruction costs. Why would we expect the relative cost of working from logs to rise if each problem were independent of the last?

Would an editor preserve more of the writer’s requirements if given a **brief** stating what the document must keep or exclude? Or could a fresh agent reconstruct those requirements from the document and the pages that link to it?

In a [pilot on ten documents](../theory/evidence/in-a-small-pilot-full-write-briefs-reduced-edit-drift.md), we asked agents to make edits such as cutting a document to 60% of its length. Someone who had read the briefs designed the requests to put particular requirements at risk. We varied what the editor received and tried each arrangement twice per document. Other agents checked each requirement without knowing which instructions the editor had seen. All used models from the Claude Opus family.

**Two editors asked for clarification** instead of completing the edit. Our protocol allowed questions, but the scoring rule we settled on before seeing which group was which counted every requirement in an incomplete edit as violated. After seeing the results, the operator (the person directing the agents) chose to compare completed edits instead.

Here are both counts for requirements that were difficult to infer from the document and its surrounding material. Each fraction gives violations divided by requirements checked.

| What the editor received | Edits completed | Original scoring rule | Completed edits only |
|---|---:|---:|---:|
| No brief | 19 of 20 | 16 / 80 | 14 / 78 |
| One-sentence summary of the original brief | 20 of 20 | 13 / 80 | 13 / 80 |
| Full original brief | 20 of 20 | 5 / 80 | 5 / 80 |
| Brief reconstructed by another agent from the document and pages linking to it | 19 of 20 | 8 / 80 | 6 / 78 |

Under both rules, editors given the full brief violated fewer requirements than editors given none. The reconstructed brief looks closer to the original when we exclude the two incomplete edits. The apparent benefit of the one-sentence reminder also shrinks. The pilot doesn’t tell us how often ordinary requests put requirements at risk or how much a brief would help in everyday use.

**A failed prediction.** We expected the one-sentence reminder to help editors preserve the central claim even if they lost some qualifications. But among completed edits, even editors without a brief almost always kept the claim. There was little room for the reminder to help.

**What would happen after several rewrites?** The agent reconstructed each brief from a document that still met the writer’s requirements. If an earlier editor had already dropped a condition, an agent reconstructing the brief might faithfully preserve the mistake. We’d like to know when that happens, how much the links to other pages help and how the cost of repeated reconstruction compares with keeping the brief up to date.

We now [keep a brief alongside some documents](../reference/adr/092-write-briefs-are-optional-sidecars-named-by-a-validated-pointer.md), including this article. Software checks that the two files are paired, but the agent doing the editing has to judge how to apply the brief. The pilot tested what editors did with the information they received. It didn’t test the software check or whether agents could have chosen this change to our editing procedure on their own.

## How we choose what to investigate next

The pilot began with a practical problem: editors sometimes lose requirements. Someone had to notice the connection between that problem and the question of what investigators can reconstruct. Who notices connections like that in the first place?

In Commonplace, agents already suggest more ideas than we have time to pursue. Yet the operator reports that most explanations developed here started with his intuitions. Agents helped develop, criticize and apply them. Are agents failing to propose promising ideas, or are we overlooking the ones they do propose?

We could pick two ideas at random and ask an agent what might follow from combining them. The operator explored this approach in an earlier experiment, [DayDreaming](https://github.com/zby/DayDreamingDayDreaming).

How would we know whether such a method works? We could give the agent the ingredients of a discovery we already know about and see whether it makes the connection. But then [we know which idea to look for](../theory/known-target-discovery-benchmarks-show-reachability-not-discovery.md). When we’re looking for something new, how do we [recognize a promising idea](../theory/automated-synthesis-is-missing-good-oracles.md) among all the proposals the agent generates?

That’s why our current priority is to investigate how we choose which ideas to pursue. We want agents to help both originate ideas and recognize their promise before anyone has a good explanation.

Consider those two editors who asked for clarification. We scored their questions as failures under one rule and left them out under the other. What if asking was the right thing to do?

Suppose someone proposes that an editor should preserve every requirement in a brief. We could reject that idea at once: researchers change their minds. But give it another minute. When a new request contradicts a brief, how can an editor tell whether the researcher has changed their mind or forgotten an earlier instruction? **When should the editor ask?**

**Our conjecture about choosing ideas.** For the same research budget, we expect a greater return in useful knowledge if agents briefly investigate each proposal before people choose which to pursue. The alternative is to pick the most convincing ones immediately.

We could ask an agent to suggest a test for each idea. Comparing the proposed tests might help us decide where to spend our time. But an agent might make a poor idea sound persuasive. We might spend so much time checking false leads that we have little left to pursue the best ones.

Choosing research ideas is itself a kind of screening. We notice when we waste a month pursuing a bad idea. We may never find out that an idea we rejected would have led to a discovery.

Here’s our own **missing denominator**: we can count the ideas that paid off, but [how many did we miss](../theory/even-complete-records-may-not-show-that-we-were-too-cautious.md)?

The analogy has a limit. A screening test looks for a disease that’s already there. What an idea is worth may depend on how we develop it.

We could give two groups the same proposals, deadline and total budget. One would choose immediately. The other would spend part of its budget having agents investigate the proposals before choosing. At the deadline, independent researchers who don’t know how the ideas were chosen could compare the results. Which set gives them better grounds to change what they believe or what experiment they’d run next? If choosing immediately consistently works as well, we’d have little reason to delay.

A separate study could give a sample of rejected ideas as much attention as the chosen ones. Which investigations would we wish we’d pursued? We still need a way to weigh one result that changes the problem itself against several useful answers to the original question.

When we give our own agents more computation, will we get a longer list of plausible ideas to read, or will we run a worthwhile experiment we would otherwise have missed?

**Try it in your field.** Take an idea you set aside, give an agent the reasons you rejected it and ask what question would still be worth answering. What did the agent notice? What did you have to supply from experience? We’d especially like to hear what, if anything, you investigated differently as a result.
