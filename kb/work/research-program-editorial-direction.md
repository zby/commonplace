# Can we build a community of agents that keeps learning without retraining its models?

**Editorial direction, 2026-12-25.** The operator wants a bolder account of what Commonplace is trying to discover. This memo is for the next revision of [the research program](../articles/research-program.md) and [its brief](../articles/research-program.brief.md). Neither has been revised to adopt it. The proposed opening is a draft, not required wording. Retire this memo once the editorial choice is settled and the accepted changes are in both files.

## Lead with what we think might be possible

Neon identified the problem: readers learn why we chose a wiki before they learn what we hope to discover. Fable suggested asking what more computation buys us. Take that as the central test of a broader idea: **perhaps we can build a system capable of open-ended learning by changing how agents organize their work together, even when none of their underlying models changes.**

Put the idea before the missing-denominator example. A reader who doubts it should know by the end of the opening what we expect, why it might fail and what we could try.

## Possible opening

> **Can a community of AI agents keep making discoveries even if every new agent starts with the same model?**
>
> Imagine that one agent finds a flaw in a medical study. It explains the mistake and devises a check. A second agent tries the check on a different study, finds an exception and revises the explanation. A third uses the revised explanation to spot a problem neither predecessor had considered. What would let that sequence continue?
>
> We suspect that today’s language models can already do much of the work. What we don’t yet know how to do is organize their investigations so that later agents can build on earlier results, find out when they’re wrong and decide what to try next.
>
> Here’s our bet. **Give the agents more computation, but hold their models and the hours people spend directing and checking the work fixed. We expect them to keep improving the methods they pass on to their successors.** If every promising idea still needs a person to recognize it, more computation may simply give us more work.
>
> Commonplace is a research program about how people and AI agents can organize open-ended knowledge work. We’re starting with a mistake that looks easy to correct.

Return to the article’s exchange about document review. Carry it through “once and for all” and show why the denominator matters in both fields. Then distinguish what a successor might inherit: an explanation of why the fraction matters, a checklist question, a program that flags a missing fraction, or a model trained to ask for it. A reviewer still has to judge whether we counted the right things. A retained change that alters later behavior counts as learning here. Improvement requires a separate test.

Introduce [localized forms](../theory/definitions/representational-form.md) after the examples. Keep the term because “instructions and code” leaves out explanations and theories. Distinguish the [narrower class we would try first](../theory/readable-artifact-loop-is-the-tractable-unit-for-continual-learning.md): rules and dependencies we can inspect, with consequences we can afford to check.

Compress the wiki passage to two or three paragraphs. We needed a record before we knew how best to organize it. Links let one exchange serve investigations we hadn’t anticipated. Cut the index example and save the second investigator’s alternative diagnosis for the section on science.

## Why study science?

A scientist can inherit a result without repeating every experiment that led to it. A successor can also challenge it. How do investigators make both possible? Consider what the next reviewer needs to take a reported error rate for granted, and what they need to reopen the count when they discover a different definition of “error”.

This is the reason to study how science organizes criticism, specialization and the revision of shared results. It suggests things we can vary while keeping the model fixed: which evidence travels with a conclusion, who tries to refute it and how a correction reaches later users. It does not show that a community of fixed models can do what scientists do. Leave the extended thought experiment to [The forgetful scientists](../articles/the-forgetful-scientists.md).

## Three ways the bet could fail

- **Generation:** More proposals may be variations on familiar ideas. Can agents originate a distinction that changes what investigators can ask or measure?
- **Evaluation:** Agents may propose plausible ideas faster than anyone can check them. Can they recognize a promising line of inquiry before they have a good explanation?
- **Accumulation:** Later investigators may spend the entire saving from reuse finding, interpreting, checking and repairing what earlier investigators left them. What can they safely take for granted?

Use these obstacles to give readers a reason to follow the rest of the article. Don’t turn them into a catalogue. Return to the same investigation as the problem changes.

## Three different comparisons

Make scalability the question of the continual learning section, not another numbered item. Keep the two existing predictions distinct from it.

- **Scalability:** As computation increases and expert hours stay fixed, do agents keep improving later reviews by revising what the system retains, or do gains level off?
- **Investment today:** For much open-ended work, would better methods of acquiring, criticizing and reorganizing explanations, instructions and code yield more than the same investment in better ways to update weights?
- **Lasting complementarity:** At each of several increasing computing budgets, does a system that can revise both weights and localized forms outperform systems restricted to either route? More available computation is not the same intervention as making a particular training method cheaper.

A mixed system could stay ahead even if all three systems plateau. Conversely, revisions to prose and code could keep yielding gains while training alone does just as well. Neither comparison tells us where the next research investment will pay most.

## How to test the bet

Reuse the article’s paper-review experiment. Start with the same model and review procedure. Fix expert hours and the ceiling on false alarms. Hold the underlying model fixed for the scaling test. At several increasing computing budgets, let agents propose, test and retain revisions to explanations, instructions and code. Count the human time spent selecting and checking changes as well as checking findings. Record how much judgment each accepted change cost, including time spent on rejected alternatives.

Fable proposed measuring the fraction of serious errors caught on fresh papers from an unfamiliar field. Keep those papers out of the selection process and assess errors independently of tests the agents devise. Otherwise the system might improve its own score without improving reviews.

Add a control: at each budget, let another group spend the same resources reviewing each paper more thoroughly, without carrying changes into later reviews. If both groups improve equally, extra computation helped, but we have no evidence of an advantage from retaining revisions. To isolate what carried over, also compare the original and revised procedures at the same per-paper computing budget.

Reconsider the bet for this setting if gains from retained changes level off after the first budget increases or continue only when expert hours rise roughly in step with computation. A finite comparison can show a trend over the budgets tested, not indefinite improvement.

## Where to put the disagreement

Give the reader a serious alternative. In [their joint interview](../sources/sutton-javed-why-ai-models-stop-learning.ingest.md#quotes), Oak Lab cofounders Richard Sutton and Khurram Javed describe an approach centered on continual deep learning. Javed distinguishes supplying context from updating weights. Sutton wants the formation of new concepts to continue after initial training. We share that ambition. We want to find out how far agents can get by proposing, criticizing and revising explicit ideas without further weight updates. Their research priorities don’t establish that this alternative is impossible.

Neon proposed four contrasts with mainstream work. Address the rival predictions where they matter rather than asserting a field-wide consensus. Lead with [the Bitter Lesson distinction](../theory/the-bitter-lesson-selects-production-methods-not-representational.md): how we discover a change and how we retain it are different questions. Search can produce a better program or explanation. If a person still has to spot every promising idea and approve every improvement, more computation may buy little. Niklaus illustrates both the opportunity and the human work that remained.

Count [uses before the next revision](../theory/learning-in-several-forms-may-stay-competitive-as-compute-grows.md), not lifetime repetitions of the task. Count the cost of checking consequences, not just making edits. [A one-line change can affect every review](../theory/localized-retention-pays-where-change-is-sparse-in-a-matching.md). Can we organize dependencies so we know what to recheck and can afford to do it? If weight edits become equally easy to trace and check, this particular advantage disappears. Keep the counterarguments about recurring attention costs and credit assignment.

## What still needs judgment?

Distinguish three problems. Where we have a reliable automatic test, agents can try many alternatives against it. Niklaus illustrates search with a scoring procedure and human oversight. Our central question concerns work where a person or agent must judge the value of a result. Improving the methods of judgment themselves is a further ambition, not a prediction tested by the paper-review comparison.

## How the rest connects

Use scalability to order the questions, not to make the other conjectures depend on its answer. Even if gains plateau, investigators still need to decide what to reconstruct, what to explain and which ideas to pursue.

- **Reconstruction:** As the record grows, what can a successor safely use without replaying the investigation? Compare maintaining results and their conditions with working from logs. Keep the independent prediction about relative costs.
- **Explanation:** When circumstances change, does knowing why a rule worked help us decide what to investigate next? The README example distinguishes a reason from a remembered exception.
- **Science and instruments:** Show how investigators build on results while keeping them open to criticism. Use our own tools to test these ideas. The broader question about organizing inquiry survives even if the bet fails.
- **Choosing ideas:** Return to the human bottleneck. More proposals can cost us more judgment than they save. Can agents help recognize promise before a good explanation exists? Keep this as today's priority, not the whole program.

Keep the briefs pilot as evidence about retaining versus reconstructing requirements. Software checks file pairing, but the pilot did not test that check or show that agents could automate the selection of improvements.

Give **concept formation** prominence as a scientific ambition, not a fourth result the review experiment can deliver. We suspect existing models, aided by software, can generate and assess useful new concepts. [New to the record, new to the model and new to humanity](../theory/the-bitter-lesson-selects-production-methods-not-representational.md#open-questions) are different claims. Continued gains might come from using familiar distinctions better. A plateau might reflect poor evaluation. Neither outcome tells us whether a fixed model formed a new concept or a prompt elicited one it already had.

## Where to resume

Draft the opening through the first review experiment before revising the rest. Check whether a skeptical reader can explain why a community might improve with the model fixed, how we would distinguish that from spending more on each answer, and what would make us reconsider. If the opening works, carry those questions through the later sections without making the whole program depend on a positive result.

### Implications for the brief

Keep Intent. If adopted, extend Must keep to cover the fixed-human-judgment question, our prediction and the rival plateau, and the distinction between discovering and retaining a change. In Must exclude, guard against implying that the independent conjectures stand or fall together. Preserve the possibility that an investigation changes the problem itself.

Consultation: Fable 5.2, Workjig run `305690746c2f40b98f6b6ae197920b88`. The earlier synthesis retained an explicit bet and the term *localized forms* despite Fable’s preference for the question and plain examples alone. Leading with the community of agents before the denominator example is a subsequent proposal, not a recommendation attributed to Fable or Neon.
