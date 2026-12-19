# Can an agent keep improving its methods with fixed model weights?

> **Working draft for discussion.** Everything here may change, including the choice of a wiki as our main example and the three conjectures. We may treat the transfer of decisions to agents as a measure of progress rather than a prediction. We welcome [comments and counterexamples](https://github.com/zby/commonplace/discussions).

We built a shortcut so readers of our wiki could skip a search. We could check whether it was safe to skip the search. **How would we know whether anyone did?**

In [Commonplace](../../index.md), a wiki that people and agents maintain together, each topic has a page of recommended reading. Sometimes a reader needs every note carrying a particular tag. For a time an author could [mark a page complete](../../reference/adr/superseded/026-tag-readme-type-with-completeness-and-coverage-marks.md). Software checked that the page linked to every member. The mark told agents they could skip the membership search.

A separate check asked whether every note tagged with a broad topic also carried at least one of a set of narrower tags. [That check turned up a note our search had missed](../../theory/evidence/tag-readme-trace-observed-causal-connection.md#what-changed-afterward). The note listed its tags across several lines. The search pattern expected them on one. We corrected the instructions.

The operator, our human maintainer, [saw agents checking membership anyway](../../reference/adr/140-tag-heads-are-selective.md). That observation gave us a reason to question the work of keeping all those links current. We retired the mark. Today a program lists every member. Authors recommend what to read.

Could an agent have recognized that a perfectly complete page might be a waste of effort? What would it have to learn from this episode to spot a similar mistake in a different piece of work?

## What must the participants themselves learn?

Science and technology give us examples of people improving their methods over generations. They inherit a record of earlier work, add to it and change how they keep it. But the people who use the record keep learning too. How much of their contribution could come from changes to the record itself?

In [Peter Naur’s account of a compiler handover](../../sources/programming-as-theory-building.ingest.md#quotes), a second team had annotated code, design discussions and access to advice. Yet the original team judged that several proposed extensions damaged the design by ignoring facilities already described in the documentation. The successors needed to recognize when a new request was an instance of a problem the compiler already solved.

Naur argued that this understanding was bound to people. The [handover](../../theory/naurs-compiler-case-tests-one-documentation-and-consumption-system.md) shows how a particular attempt to convey it failed. Even if nobody can spell out every criterion for recognizing a useful resemblance, [could a model exercise that judgment](../../theory/naur-equates-machine-execution-with-formulated-criteria.md) when given the relevant history?

A wiki lets us put that question to work. **The record includes the methods for maintaining the record.** An agent can correct a note, revise the instructions for reviewing notes or change the program that checks them. We can follow the edit into later work. We develop Commonplace this way, although a team can use the wiki for another subject without asking it to improve its own methods.

[Commonplace investigates open-ended learning in localized forms](../../reference/commonplace-declared-frame.md#research-focus). The tag example uses [both forms](../../theory/definitions/representational-form.md#applying-the-labels): the natural-language instruction to skip a search and the formal-symbolic rule enforced by the checker. We can point to each rule and change it. Reading both still won’t tell us what readers do.

We count a retained change as [learning](../../reference/vocabulary-collisions/learning.md) when it alters later behavior. Whether it helps is a separate question. Our [objective](../../reference/commonplace-declared-frame.md#what-commonplace-chooses-to-count) is more useful, better supported knowledge work for the human judgment spent. Today [the operator is part of the system](../../reference/commonplace-declared-frame.md#the-boundary) and helps decide what to propose, reject and retain.

**Can agents with fixed model weights take over those decisions and sustain improvement when they turn to other work?**

We can [judge a particular change](../../theory/defining-improvement-for-open-ended-work.md) against the work we expect it to serve. We don’t know what future work will demand, which new problems agents will have to recognize or how to judge sustained progress across them all. The question directs the research. We have no test that settles it.

## Why might the weights have to change?

Richard Sutton and Khurram Javed argue that a learner must adapt to the small part of a complex world it encounters. They connect continued concept formation to continued weight updates. “So context can be in the state, too. It could be both, but you still need to be able to update the weights.” ([Interview with Sutton and Javed](../../sources/sutton-javed-why-ai-models-stop-learning.ingest.md#quotes), verbatim)

Consider what it costs to use a concept once you have it. An agent may have to recognize that an old lesson matters before it knows to look it up. It may need several earlier lessons just to understand that one. If [the cost recurs on every use](../../theory/one-case-for-continued-weight-updates-rests-on-the-recurring-cost-of.md), adapting the weights could pay. Can we instead teach a program when to run a check, or replace a pile of precedents with a rule an agent can use reliably?

Finding a new concept poses a different problem. Suppose a useful method can be written as a finite program. [Enumerating strings in order of length](../../theory/generate-and-verify-reaches-any-finite-configuration.md) will eventually produce it without changing any weights. Even if [a language model would never generate that program](../../theory/manifold-arguments-bound-llms-as-generators-not-generate-and-verify.md), another generator can. That tells us neither how to recognize the program nor how to find it in time.

Sometimes we know how to check an answer before we know how to find it. [FunSearch](../../sources/mathematical-discoveries-program-search-large-language-models.ingest.md#quotes) combined a frozen large language model (LLM) with an evaluator. The search produced a program that built a larger cap set than any previously known in a particular finite eight-dimensional space: 512 points with no three on a line. The researchers already knew [what to check and what to maximize](../../theory/generate-and-verify-reaches-any-finite-configuration.md#mathematical-discovery-with-a-known-checker): respect the constraint and include as many points as possible.

In the wiki, we knew how to check coverage. We might have found ever cheaper ways to keep the links complete without ever asking how often anyone used the shortcut. The distinction between *permission to skip work* and *work actually saved* suggests three questions about what an LLM could contribute:

- **[Search](../../theory/questions/does-llm-guidance-speed-up-the-search-for-new-concepts.md).** Would its suggestions bring us to a useful change sooner? Would it think to measure searches avoided, or would we have to supply that idea?
- **[Judgment](../../theory/questions/can-an-llm-judge-an-unfamiliar-claim-without-a-decisive-check.md).** Seeing some agents search again doesn’t tell us how much work the shortcut saves overall. Could the model tell what the evidence warrants and find out what would distinguish competing explanations?
- **[Future use](../../theory/questions/can-an-llm-recognize-a-useful-new-concept.md).** Of all the lessons we might keep from the episode, would it pick out this distinction as worth pursuing before anyone showed it another shortcut?

## Three conjectures about learning from ordinary work

The model need not do all three jobs. A program can reject a bad proposal. A reader can report wasted effort. The question for the wiki is what changes on the next job, at what cost and who still has to make the decisions. We propose three predictions about the system as a whole.

### 1. Retention: can the wiki stay useful as it grows?

**We expect the work per decision to grow more slowly than the range of cases the system can handle reliably.**

Suppose we import notes from sources that write tags in different ways. We could ask agents to read a growing list of exceptions. Or we could [put the rules in a parser](../../theory/definitions/codification.md). A person could write the parser and the lookup would cost the same as if an agent had written identical code. A cheap lookup tells us nothing about who can discover a rule that replaces a dozen exceptions.

Count the formats handled to the same standard of reliability. As that number grows, what happens to the cost per lookup? Include the work of [keeping the rules current](../../theory/maintenance-capacity-must-match-harmful-artifact-inflow.md), checking them and investigating errors. How often each format occurs matters: a rare one spreads its upkeep over few lookups.

If cost per lookup grows as fast as the number of formats, the prediction fails here. Even a cheap parser leaves a harder judgment to investigate. Can a reviewer decide whether a note *deserves* the tag without rereading an ever longer history of borderline cases?

### 2. Criticism: does keeping a diagnosis help next time?

**We expect a retained diagnosis to lower the total cost of fixing related failures.**

“The search missed a note” records an outcome. “The pattern assumes all tags fit on one line” tells an agent where else to look. It can check other searches that share the assumption before another reader reports a failure. [One diagnosis could guide several repairs](../../theory/revising-retained-theory-should-take-fewer-samples-than-reconstruction.md).

A maintainer could supply the diagnosis. A script could then flag every use of the faulty pattern. The harder question for the model is whether it can infer the cause and recognize the same assumption in differently written searches.

Would the same model with the same case records find and fix those failures as cheaply without the diagnosis? [Citing it in a repair](../../theory/revision-guided-by-rationale-needs-faithfulness-not-just-legibility.md) doesn’t show that it helped. Compare work at equal repair quality, accounting for missed searches as well as successful fixes. If producing and checking the diagnosis costs as much as the trials it saves, the advantage disappears.

### 3. Transfer: who notices that the check is wrong for the job?

**We expect agents to take over successive kinds of decisions, including ones for which the operator has yet to establish a routine.**

In the [original decision about completeness](../../theory/evidence/tag-readme-trace-as-self-improving-loop.md), a maintainer spotted the problem. An agent drew on an earlier argument about incomplete indexes and helped formulate the change. The maintainer judged whether it was worth adopting. Software checked the promise.

Consider the next proposed shortcut. Suppose the operator leaves the choice of evidence to the agent. The agent might decide that future proposals must show time saved. A shortcut that passes every correctness check could now fail for lack of evidence that anyone benefits. The agent would have [changed the standard for adoption](../../theory/definitions/single-loop-and-double-loop-learning.md) while keeping the objective fixed. Users still judge whether a result is worth what it costs them.

In the [removal test](../../articles/bootstrapping-autonomous-selection-based-learning.md#the-bootstrap), we withhold one kind of operator decision over a stated range of work and period of time. For this example the agent must choose the comparison and the resulting update must pass its checks and take effect. If a reader suggests timing searches, credit the reader with the idea. If the operator dictates the measure, the choice stays with the operator. Applying the same timing rule again is reuse.

A sound rejection can show independent judgment without demonstrating that an update can go through. When changes are warranted, repeated dependence on a person to spot each new kind of problem counts against the conjecture, even if agents handle every familiar case.

## What the evidence can tell us

The [map of agent memory systems](../../agentic-systems/comparisons/memory/agent-memory-landscape.md) draws on 243 analyses. It shows alternative ways to decide what reaches the next task and who receives a correction. It cannot tell us which design saves the most work.

Our own records show a check catching an omission. In [a revision of the research program](../../theory/evidence/commonplace-revision-used-theory-guided-computational-search.md), a model used project notes to develop alternatives and the operator rejected several formulations. We lack a full transcript to isolate the influence of particular notes. Both episodes depended on human decisions. **All three conjectures remain untested.**

The next time an agent questions a shortcut on its own, we’ll have three different things to establish. Did the decision move from the operator? Would the agent have made it without the record of this episode? And [did the change improve later work](../../articles/testing-autonomous-selection-based-learning.md)?

An agent could have spotted the problem all along. Or it could have learned exactly what we taught it and made matters worse.
