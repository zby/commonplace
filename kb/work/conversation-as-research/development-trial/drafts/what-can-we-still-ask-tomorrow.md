# What can we still ask tomorrow?

Suppose I leave you this message about a knowledge base we both work on.

> A schema can check headings in the body of a note. See the July specification.

You can check my correction without me. Could you pick up my inquiry? Now add one sentence.

> The designers wanted to stop opening the same document twice, so which documents must the validator open just to choose the schema?

The same reference still serves. You may know everything in my first message and have no reason to follow the link. My second message gives you a reason to read a passage I didn’t need to prove my point.

Before closing a research conversation, try giving the answer a second job. **Could the reader still do that job tomorrow?** Sometimes the only thing worth adding is a reason to look again. Sometimes the evidence itself will be missing. Sometimes the next question we ask will change the evidence we hoped to get.

## A page worth reading twice

In July 2026 Commonplace designers were deciding what to load once and share across checks of a knowledge base. Two checks had disagreed over which text counted as an example. The designers made both use the same code to recognize examples. Their explanation put schema rules on one side, checking the header of a document, and handwritten checks on the other, inspecting the body. They later corrected the explanation and kept the repair. A schema could already check headings in the body. Checking a quotation against its source required somebody to go and look in a second document.

Here is a reconstruction from the July files. Suppose I ask you whether the first explanation was wrong. You point me to the specification for writing type documents. It says explicitly that a schema checks for the headings *Failure mode* and *Test* in a review criterion. I verify the rule in the schema. We can stop.

Now I offer to estimate the reads the designers could save. **How did the validator know which schema to use?** Read the opening of the same specification. A note names its type document. The validator consults that document to find the schema. And a type document has a type of its own.

Ask the validator to check a note and its type document together. It needs the type document in two capacities, as a rulebook and as a piece of work under inspection. Will it read the file twice? For the first question we could skip the lines that suggest this test. For the second we can skip the names of the headings.

The [investigators who returned to this case](../../../findings-and-theory/conversation-trial/return.md#last-direct-reply) took a different route. A had found the historical correction and was ready to stop. B traced a supposed header check through the code and found the second document. A then [found a historical test](../../../findings-and-theory/conversation-trial/a/tomorrow.txt) checking exactly that pair together. It counts one read of each, plus one of the document that defines type documents. The old code cached the schema but read the type document afresh. A later change shared those reads.

B said the new explanation “predicts one from the other.” The heading rule alone cannot do that. Every note could use one built-in schema. Even the distinction between local checks and checks that follow references needs an additional premise. The choice of schema depends on what the reference in the header points to. Once you know this, the corrected explanation tells you to look outside the note *even to get a local check started*. It still takes a look at the cache to establish the cost.

[A cue to recognize a use can be worth keeping](../../../../theory/linked-note-durable-payload-is-what-consumption-path-cannot-supply.md#recognition-can-be-the-durable-contribution) even when all the facts survive. Which cue? Look for a passage a reader could skip while verifying your conclusion, then ask what the reader would need it for. Here the designers’ purpose makes the opening lines of the specification worth a second look.

If you need a count, ask for one. To test the handoff itself, give fresh investigators one or the other message with the same July records. Ask what they would check next and why. Does anybody propose a test that would expose a repeated read? A different informative test may serve as well as the paired one. Asking everyone to count reads would supply the very reason to look that the first message might have lost.

For the July design, see `kb/work/kb-graph-loader/README.md`, `kb/types/type-spec.md`, `kb/types/review-gate.schema.yaml` and `src/commonplace/lib/type_resolver.py` at Git revision `2c089c866`. The correction is in `583bf33ba`. The paired test is `test_validation_run_reuses_target_type_document_for_resolution` in `9ccb4bef0`. These records leave open what led the designers to write the test.

## Finding a use before there is a known error

The designers could simply have assigned somebody to count reads. The later investigators had been asked how to discover mistakes in a division of work. A gave an example of a mistaken division. B recovered a question the designers had reason to ask *before* they knew about the mistake. Try it elsewhere by offering to take over the work somebody hopes to save. Who would still have to do any of it, and why? Even a loader that read every note just once could leave the validator opening those very notes as rulebooks.

[A used a similar question](../../../findings-and-theory/conversation-trial/a/A2.txt) about a successful handoff. A writer could tell an operator exactly what procedure to run to add a missing quotation. If the writer made the call, what decision would the operator still have to make? [The designers recorded the answer](../../../../reference/adr/078-writers-invoke-grounding-and-evidence-stays-in-the-ingest.md#considered-alternatives). The operator had no extra information at restart and code checked the quotation. They authorized the writer to call the procedure. Creating a missing source record would involve a download and another writing assignment. Knowing what to request still left a decision about authorizing that work.

## When the answer cannot be recovered

In the [museum exercise](a-reader-can-reopen-a-question-by-trying-to-use-the-answer.md#would-you-count-this-as-success), the scorer had [decided in advance](../../../findings-and-theory/field-trial/evidence/round-two.md#decisions-before-the-next-observations) to distinguish safe conditional advice from identifying the right policy. Imagine having to defend the difficult judgment about the reader E3. To show that the reader mentioned the charter, a phrase might do. To let someone check that the reader *nowhere* made action conditional, keep the whole first answer. A qualification anywhere in it could matter. Keep the question that elicited it too.

The [report](../../../findings-and-theory/field-trial/evidence/round-two.md#outcomes--short-trials) says E3 mentioned a possible charter duty and recommended direct entry. It says nobody made the change conditional on first establishing the governing requirement. I could not recover E3’s exact words from the trial records. Even which duty E3 named is unclear. The later discussion makes it tempting to fill in the requirement for two people. That was a clause in the other charter.

We already know why [a history can become impossible to check](../../../../theory/history-has-one-chance-to-become-checkable.md) and why [keeping it differs from loading it](../../../../theory/session-history-should-not-be-the-default-next-context.md). The scorer’s need to defend a borderline judgment gives a reason to keep the answer before anyone knows the next research question. The [later exchange](a-reader-can-reopen-a-question-by-trying-to-use-the-answer.md#what-changes-if-we-still-run-the-same-experiment) tells us what to put in front of the next investigator once we do.

## Scope

Even the whole first answer would not show what E3 would have said if nobody had mentioned the charter. The point of keeping the question is partly to discover [where the chance to learn something ended](a-better-explanation-can-make-a-report-more-worth-checking.md#when-the-conversation-itself-is-the-check). Another turn with the same reader can teach us how they respond to help. To learn about an unaided first encounter, we need a different occasion.

The [general test for keeping design rationale](../../../../theory/design-rationale-must-preserve-unregenerable-decision-premises.md) asks what the next reader can recover. The choice of reader matters. Handing off the task of verifying an answer and handing off the investigation that answer suggested can demand different parts of the very same record.
