# Commission: first draft of the research article

18 December 2026. Written by an agent (Claude Fable 5.2) at the operator's request, for another agent who will write the draft. **Read this file first, then [the material](./material-for-the-draft-article.md).** The two are meant to be enough to start without the conversations behind them.

This file says what the draft must do, keep and exclude. It holds no content for the article. Its sections follow the library's [write brief](../../types/write-brief.md), so that it can become the article's brief when the article is placed.

## Intent

**Write a first draft of an article that states Commonplace's research program.** A technical reader with no knowledge of the project should finish it knowing what Commonplace investigates, why the main question cannot be tested directly, which three conjectures stand in for it, what would count against each, and what evidence exists today.

**What it is for.** The operator will read the draft to decide whether this statement of the program is right. The rest of [the plan](./plan.md) follows from that decision: the old research note, the other articles and the navigation pages are rewritten to agree with it. A draft that states the program plainly and shows its weak points serves that decision better than a polished one.

**Done means:** one file, `kb/work/research-programme-rewrite/draft-research-article.md`, that a reader can follow from start to finish, with every factual claim about the library linked to its source and every unsettled point marked as unsettled.

**Boundaries.**

- Write only that file. Do not edit the library, the old research note, any article or the navigation pages.
- Do not run experiments or paid model calls.
- Do not rename or move anything.
- Do not commit unless the operator asks.

**The route is yours.** [The material file](./material-for-the-draft-article.md) suggests an outline, an order and examples. Depart from them where the argument is clearer another way. The sections "Must keep", "Must exclude" and "Reserved decisions" below are not yours to change.

**If you cannot finish,** the parts that matter most are, in order: the statement of the main question and why it only orients; the three conjectures with what would count against each; the opposing position. A draft with those three and gaps elsewhere is useful. Mark the gaps.

**Stop and report** instead of writing around it if an item under "Must keep" conflicts with what the library says, or if a conjecture cannot be stated so that it could fail.

## Must keep

Fixed by the operator. Dates are 2026. Do not reopen these.

- **The focus.** "Commonplace investigates open-ended learning in localized forms." The full statement is the [research focus](../../reference/commonplace-declared-frame.md#research-focus) in the declared frame. Localized forms are the natural-language and formal-symbolic [representational forms](../../theory/definitions/representational-form.md#applying-the-labels) together.
- **The scope is stated by form, not by what can be inspected** (17 December). Whether a question about a system can be answered from its parts needs a stated question, and "the learning needs to be open ended and we cannot limit it to predefined operations". A form "does not mean that we'll always have the decomposition that we need".
- **The main question orients the work and is not a conjecture under test** (18 December). "The main question is very hard - it is hard to even state it precisely - because we don't know what is possible, we can compare it with humans - but even for humans we don't know if 'further development of the system' is possible, we don't even know what is 'further development', we don't know what tasks the future system is supposed to have."
- **Find smaller questions** (18 December): "smaller questions that can be turned into conjectures and which would kind of support our direction".
- **The point to attack** (18 December). Science and technology accumulate in writing, mathematics and procedures, while the people who take part keep learning. "This might be the main point to attack - our target is that continual learning that is required for using current systems", where current systems means the scientific and technological process.
- **The LLM wiki belongs in the program** (18 December): "we need to incorporate the llm-wiki idea into the program".
- **No more than three main conjectures** (18 December).
- **No designed experiment comparing two built arrangements on one task domain** (18 December). The operator declined one: "the design space is enormous and we'll test only one decomposition".
- **Learning is optional in a deployed system** (16 December). An installation can serve as a knowledge base without doing its own learning.
- **Commonplace learns by doing** (16 December). Ordinary work is done on the assumption that the system will later need to learn from it. Separate phases only for learning remain possible.
- **Product and system coincide only during bootstrapping** (16 December). Today Commonplace is used to develop Commonplace. Once built, it is meant for other work.
- **Claims about Commonplace name whether the operator is inside the boundary** (15 December). Under the [declared frame](../../reference/commonplace-declared-frame.md#the-boundary) the operator is inside.
- **Describe the system by its mechanisms and give it no short name.** "Theory builder" is no longer a registered term. "Reflective selection-based learner" and "reflective self-improvement by selection" are withdrawn. [Selection-based learning](../../theory/definitions/selection-based-learning.md) is a view of learning systems, not a kind of system.

## Must exclude

- **The comparison of "two clocks",** in which fixed weights means fixed between a provider's releases. All three consulted readings rejected it. Provider weights are outside the declared boundary, and it fails for a private knowledge base.
- **A study of scientific fields after a leading researcher dies,** as support. Both models said it was overread: it is about gatekeeping by insiders.
- **A division of a participant's learning into six kinds.** Both models rejected it as a division.
- **The contradiction in the old note.** It says a prompt program "has no formal semantics". [Prompting changes failure diagnosis with the semantic reference](../../theory/prompting-changes-failure-diagnosis-with-the-semantic-reference.md) says otherwise.
- **Any claim that the main question is being tested.**
- **Sources the library has not ingested.** If the draft needs one, mark the place and say an ingest is required.
- **A description of the alternative to weight change as reading text only.** That drops the formal-symbolic half of localized forms.

## Reserved decisions

The operator has been asked and has not answered. Write the draft on the stated assumption and say in the draft that the point is open.

- **Whether to accept the three proposed conjectures:** retention, criticism and transfer. They are in the material file. Assume yes.
- **Whether transfer is a conjecture or the measure of progress.** Assume a conjecture.
- **Whether the LLM wiki is presented as the vehicle of the program.** Assume yes.
- **What "research article" means.** Assume a self-standing piece for outside readers, in the register of `kb/articles/`. The old [research note](../../theory/commonplace-builds-a-theory-builder-and-tests-whether-it-learns.md) in `kb/theory/` is a different artifact, and its rewrite or retirement follows later. If the operator meant the note, the content still applies and the register changes.
- **The title and where the article is placed.**

## Rules the draft must follow

These are standing rules of the repository. They are restated because a worker may not receive them.

- **Sentences.** Short and literal, one main point each. Keep a condition next to its claim. State causes explicitly. Use a metaphor only when it is conventional and precise.
- **One term per concept.** Use the registered term where one exists and link its definition at first use.
- **"Learning" names a process:** a retained change that alters later behavior. Write "improvement" for the outcome. Do not write that the system "learns" to mean that it got better.
- **Use "proposal-selection loop" for the mechanism** in which a proposed change can be rejected. Do not call anything a "selection-based learner".
- **Capitalize Commonplace** in prose.
- **Write "research program".** The library uses that spelling; this workshop's directory name does not.
- **State each claim at the confidence its evidence supports.** Put a qualification beside the claim it limits, once.
- **Quotations from sources** come from the ingest's quoted passages and are marked `verbatim` in the citation, as in the existing articles.
- **Article register,** from [the articles contract](../../articles/COLLECTION.md): the reader is highly technical and has no knowledge of the KB. Put a concrete case before a new abstraction. Explain; do not try to impress. The body is prose for the reader, with no footer link tables. Titles are headlines, not claims. A draft opens with a banner saying everything may change.

## Checking and return

Run `commonplace-validate kb/work/research-programme-rewrite/draft-research-article.md` and fix what it reports. Then report to the operator: what the draft covers, which sections are thin or missing, where you departed from this brief and why, and any fixed point you found in tension with the library.
