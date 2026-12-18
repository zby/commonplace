# Commission: a theory note on the cost form of the case for weight updates

18 December 2026. Written by an agent (Claude Fable 5.2) at the operator's request, for the agent who will write the note. The operator chose this as the one new note worth writing for the research article. This file says what the note must do, keep and exclude, and where its parts already are. Its sections follow the library's [write brief](../../types/write-brief.md).

## Intent

**Write one note in `kb/theory/` that restates the case for continued weight updates as a claim about the cost of using retained experience.**

The claim, in the agent's words, for the writer to sharpen:

> Experience learned into weights is active on every call. Experience retained as text helps only when something retrieves it, and each use is paid for in context. A retained check recovers the always-active property, but only for what can be formalized. So whether weights must keep changing depends on how much of what a learner needs can be compressed into better abstractions or codified into checks, and at what cost.

**What the reader should be able to do afterwards.** Take a statement such as "continual learning needs weight updates" and ask a question that evidence can bear on: for this kind of experience, what does each use cost in each form, and can the use be made independent of retrieval? The dispute stops being about what weights can do in principle.

**Why it is wanted.** The research article needs the opposing position at full strength in two sentences and a link. The note is also needed by the articles revised later in [the plan](./plan.md), by [the note on forms evolving together](../../theory/treat-continual-learning-as-representational-form-coevolution.md), and by the objection listed as open in the notes on the Bitter Lesson. [Keeping the article short](./keeping-the-article-short.md#3-the-case-for-weight-change-is-strongest-as-a-claim-about-cost) gives the search that led here.

**Done means:** one validated note that states the claim, shows how it follows from notes already in the library, says what would count against it, and marks what it does not establish.

**The route is yours.** The title, the structure and the examples are for the writer. The sections "Must keep", "Must exclude" and "Reserved decisions" are not.

**If you cannot finish,** the part that matters most is the derivation from the existing notes. A note that states the claim and derives it, with the scope section thin, is useful.

**Stop and report** if orientation finds that an existing note already states the claim, or if the derivation fails when the source notes are read in full. Either result is worth more than a note written around it.

## Must keep

- **It is a derivation, not a new observation.** The note connects claims the library already holds. Say so. It reports no measurement.
- **Both halves of localized forms.** Natural-language retention is paid for at each use. Formal-symbolic retention can run without spending context. A note that describes the alternative to weight change as "reading text" has dropped half of [localized forms](../../theory/definitions/representational-form.md#applying-the-labels).
- **The limit on the always-active property of checks.** It exists only where a failure can be formalized. [The oracle accumulation note](../../theory/oracle-accumulation-improves-the-selection-environment.md) states this boundary and says accumulation is not free retention. Carry both.
- **The two forms of the cost,** as two consulted models independently stated them:
  - *Recognition.* A frozen agent can miss that past experience matters even with an excellent archive, because nothing triggers the lookup.
  - *Depth.* When a concept rests on earlier ones, a learner that changes absorbs the lower layers and keeps its working memory free. An agent with fixed weights reloads their definitions each time.
- **The limit on the objection itself,** from one of the models: weight change is necessary only given limits that also prevent learning an adequate external detector, index or procedure.
- **Conjectural force, visible.** The theory collection requires that a hypothesis be recognizable as one in the title, description or opening.
- **What would count against it.** For example: experience whose use cannot be triggered by any learned index or check and cannot be stated; or a case where the cost of compressing and codifying exceeds the cost it saves across uses.

## Must exclude

- **Any claim that localized forms suffice.** The note reframes the question. It does not answer it.
- **Any claim about what weights cannot do.**
- **The comparison of "two clocks",** in which fixed weights means fixed between a provider's releases. Three readings rejected it.
- **Commonplace's own program, conjectures or wiki.** Those are statements about what Commonplace chose and belong in the article. The collection's placement test asks whether a claim about the design space remains after the system's choices are scoped away. This note should pass with Commonplace not mentioned, or mentioned once as an example.
- **Sources the library has not ingested.** The interview with Sutton and Javed is the only outside source the note needs.
- **A dismissal of the interview as promotional.** The ingest records that it reports no methods or results. One of the consulted models pointed out that leaning on this attacks a weak target. State the position at its strongest and answer that.

## Reserved decisions

- **The title.** A working title, as a claim: *The case for weight updates is a claim about the cost of using retained experience.* The operator has not seen it.
- **Whether the note is a conjecture or a derivation with a stated scope.** The agent thinks the derivation is sound and the conclusion that the dispute "reduces to" a cost comparison is the conjectural step. The writer should decide after reading the source notes and say which.
- **Tags.** Likely `continual-learning` and `learning-theory`. Read each tag's README before assigning.

## Where the parts are

Read these in full. The agent who wrote this commission read only their openings.

- [Semantic work can be relocated but not eliminated](../../theory/semantic-work-can-be-relocated-but-not-eliminated.md). A judgment that looks free at the point of use was paid earlier. It can be moved upstream in time (amortization) or off a loaded context (offloading). [Codification](../../theory/definitions/codification.md) is the limiting case. This is the theory the note applies.
- [Oracle accumulation improves selection for later candidates in its maintained domain](../../theory/oracle-accumulation-improves-the-selection-environment.md). A retained lesson "helps exactly the tasks that retrieve it". A retained check "runs against every candidate in its scope, whether or not anything remembered to look". This is the counterpart, inside localized forms, of experience that is always active.
- [A retrieval miss is a local reflective-path failure](../../theory/a-retrieval-miss-is-a-local-reflective-path-failure.md). What a miss costs.
- [Recognition, not linking, is the hard problem in knowledge systems](../../theory/recognition-not-linking-is-the-hard-problem-in-knowledge-systems.md). Naming a recognized structure amortizes later recognition.
- [Soft degradation often binds before the hard cap](../../theory/soft-degradation-often-binds-before-the-hard-cap-when-evidence-fits.md) and [context efficiency](../../theory/context-efficiency-is-the-central-design-concern-in-agent-systems.md). The cost of loading more.
- [Frontloading spares execution context](../../theory/frontloading-spares-execution-context.md). A registered term for paying before the work.
- [The interview with Sutton and Javed](../../sources/sutton-javed-why-ai-models-stop-learning.ingest.md) and [the big world paper](../../sources/big-world-hypothesis.ingest.md). The opposing position and its premise. The first ingest already notes that the premise is a reason to keep adapting and not a reason the adaptation must be in weights.

Notes that would link to the new one, to check for agreement and not to edit: [forms evolving together](../../theory/treat-continual-learning-as-representational-form-coevolution.md), [the Bitter Lesson applies compute to design](../../theory/the-bitter-lesson-applies-compute-to-design-not-execution.md), [the deployed system is the unit of learning](../../theory/the-deployed-system-not-the-model-is-the-unit-of-learning.md) and [only explicit retention is durable, writable and addressable](../../theory/only-explicit-retention-is-durable-writable-and-addressable.md).

## Procedure and rules

These are standing rules of the repository, restated because a worker may not receive them.

- **Write through `cp-skill-write`.** The note adds a substantive claim, so run [Orient before writing](../../instructions/orient-before-writing.md) first and act on its report. Read `kb/theory/COLLECTION.md` and the note type before drafting.
- **Write only the new note.** Do not edit the notes it draws on, the articles or the ingests. Suggest connections afterwards; do not apply them.
- **Grounding.** A quotation from a source is taken from the ingest's quoted passages and followed at once by its citation, marked `verbatim`. At most five sources may be cited without a quotation. A source cited as evidence is cited in the body.
- **Sentences.** Short and literal, one main point each. Keep a condition next to its claim. State causes explicitly.
- **One term per concept.** Use the registered term where one exists and link it at first use: localized forms, representational form, codification, frontloading, context engineering.
- **"Learning" names a process:** a retained change that alters later behavior. Write "improvement" for the outcome.
- **Capitalize Commonplace** in prose.
- **Do not commit** unless the operator asks.

## Checking and return

Run `commonplace-validate` on the new note and fix what it reports. Then report to the operator: the title chosen, whether the note is stated as a conjecture, what orientation found, where the derivation needed a premise the source notes do not supply, and any item under "Must keep" that the source notes contradict.
