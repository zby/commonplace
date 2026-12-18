# Commission: a theory note on the cost form of the case for weight updates

18 December 2026. Written by an agent (Claude Fable 5.2) at the operator's request, for the agent who will write the note. The operator chose this as the one new note worth writing for the research article. This file says what the note must do, keep and exclude, and where its parts already are. Its sections follow the library's [write brief](../../types/write-brief.md).

Revised the same day after a reading by Astra (gpt-6.3-astra), passed on by the operator. The reading accepted the commission and made three corrections, all adopted: the first version conflated representational form with how retained content is delivered, it claimed the dispute reduces to cost when the cost argument does not reach the formation of new concepts, and its example of counterevidence would have counted against a strategy and not against the claim.

## Intent

**Write one note in `kb/theory/` that states one case for continued weight updates as a claim about cost, and marks what that case leaves open.**

The claim, in Astra's wording, for the writer to sharpen:

> One case for continued weight updates rests on the recurring cost of making retained experience influence later decisions.

The note separates three problems a learner has with any new concept:

1. **Formation.** Discovering a useful new representation.
2. **Recognition.** Identifying when it applies.
3. **Application.** Using it within the available computation.

The cost case concerns recognition and application. The library's existing notes support a derivation for those two. Formation is outside it, and the note must say so.

**What the reader should be able to do afterwards.** Take a statement such as "continual learning needs weight updates" and ask which of the three problems it is about. For recognition and application, ask a question that evidence can bear on: for this kind of experience, what does it cost to make it influence a later decision in each arrangement? For formation, know that the cost argument does not answer.

**Why it is wanted.** The research article needs the opposing position at full strength in two sentences and a link. The note is also needed by the articles revised later in [the plan](./plan.md), by [the note on forms evolving together](../../theory/treat-continual-learning-as-representational-form-coevolution.md), and by the objection listed as open in the notes on the Bitter Lesson. [Keeping the article short](./keeping-the-article-short.md#3-the-case-for-weight-change-is-strongest-as-a-claim-about-cost) gives the search that led here.

**Done means:** one validated note that states the claim, shows how it follows from notes already in the library, names the two questions it leaves open, and separates the analysis from the conjectures it generates.

**The route is yours.** The title, the structure and the examples are for the writer. The sections "Must keep", "Must exclude" and "Reserved decisions" are not.

**If you cannot finish,** the part that matters most is the derivation from the existing notes. A note that states the claim and derives it, with the scope section thin, is useful.

**Stop and report** if orientation finds that an existing note already states the claim, or if the derivation fails when the source notes are read in full. Either result is worth more than a note written around it.

## Must keep

- **It is a derivation, not a new observation.** The note connects claims the library already holds. Say so. It reports no measurement.
- **Form and delivery are separate.** [Representational form](../../theory/definitions/representational-form.md) does not decide how retained content reaches a decision. Two properties vary independently: whether use depends on a discretionary retrieval, and whether use consumes the model's context. Astra's table, for the writer to check against the definition:

  | How it is retained | Needs discretionary retrieval? | Consumes model context? |
  |---|---|---|
  | Updated model weights | No | No added input |
  | Instructions that are always loaded | No | Yes |
  | Retrieved notes | Usually | Yes |
  | Automated checks that always run | No | No, for the check itself |

  The cost case is strongest against retrieved notes. Two arrangements in localized forms each remove one of the two costs, and checks remove both where a failure can be formalized.
- **Weights do not guarantee recognition.** Having learned something into weights does not ensure the model sees that it applies. The advantage is that it can influence recognition without a separate retrieval step.
- **The limit on checks.** They exist only where a failure can be formalized. [The oracle accumulation note](../../theory/oracle-accumulation-improves-the-selection-environment.md) states this boundary and says accumulation is not free retention. Carry both.
- **The two forms of the cost,** as two consulted models independently stated them:
  - *Recognition.* A frozen agent can miss that past experience matters even with an excellent archive, because nothing triggers the lookup.
  - *Depth.* When a concept rests on earlier ones, a learner that changes absorbs the lower layers and keeps its working memory free. An agent with fixed weights reloads their definitions each time. This is the application problem as it grows.
- **Two open questions, both preserved and kept apart.**
  - Can arrangements in localized forms overcome the costs of recognition and application? This is empirical.
  - Can a system with fixed weights keep forming the new concepts it needs? Suppose retrieval were perfect and context unlimited. The cost argument would then have nothing left to say, and this question would remain. Sutton and Javed's claim is mainly about this one.
- **The analysis and its conjectures are stated separately.** The analysis says where the costs fall. It is a way of dividing the question and should not be presented as something an experiment refutes. The conjectures it generates are refutable, and each needs its own failing observation. Without this separation the note makes a claim that accommodates every finding.
- **What would count against the cost reading itself.** An advantage of weight updates that persists when retrieval is reliable and context is ample. That would show the case is not a cost case there, and would point to formation.
- **Conjectural force, visible.** The theory collection requires that a hypothesis be recognizable as one in the title, description or opening.

## Must exclude

- **Any claim that localized forms suffice.** The note divides the question. It does not answer it.
- **Any claim that the dispute reduces to cost.** The first version of this commission said so. The cost case is one case, and it does not reach formation.
- **Counterevidence aimed at the wrong target.** A case where codification costs more than it saves is consistent with the cost case. It counts against one strategy for overcoming the cost.
- **"Active on every call" as a property of weights alone.** Always-loaded instructions and always-run checks share it.
- **Any claim about what weights cannot do.**
- **The comparison of "two clocks",** in which fixed weights means fixed between a provider's releases. Three readings rejected it.
- **Commonplace's own program, conjectures or wiki.** Those are statements about what Commonplace chose and belong in the article. The collection's placement test asks whether a claim about the design space remains after the system's choices are scoped away. This note should pass with Commonplace not mentioned, or mentioned once as an example.
- **Sources the library has not ingested.** The interview with Sutton and Javed is the only outside source the note needs.
- **A dismissal of the interview as promotional.** The ingest records that it reports no methods or results. One of the consulted models pointed out that leaning on this attacks a weak target. State the position at its strongest and answer that.

## Reserved decisions

- **The title.** A working title, from Astra's wording: *One case for continued weight updates rests on the recurring cost of using retained experience.* The operator has not ruled on it.
- **Whether formation gets its own note.** It bears most directly on the research program, which concerns learning how to represent. This note only marks it as open. A separate note or a standing question may be warranted. That is the operator's decision.
- **Whether the note is a derivation with a stated scope or a conjecture.** With the claim narrowed to "one case", the agent now thinks it is a derivation and the conjectures are the questions it generates. The writer should decide after reading the source notes and say which.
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

Run `commonplace-validate` on the new note and fix what it reports. Then report to the operator: the title chosen, whether the note is stated as a conjecture, what orientation found, where the derivation needed a premise the source notes do not supply, whether the table of form and delivery agrees with the definition of representational form, and any item under "Must keep" that the source notes contradict.
