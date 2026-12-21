# Commission: state the Commonplace research program

18 December 2026. Written by an agent (Claude Fable 5.2) at the operator's request, for another agent who will write the draft. **Read this file first, then [the material](./material-for-the-draft-article.md).** The two are meant to be enough to start without the conversations behind them.

This file says what the draft must do, keep and exclude. It holds no content for the article. Its sections follow the library's [write brief](../../types/write-brief.md), so that it can become the article's brief when the article is placed.

## Intent

**Write a research program, not a defense of a developed thesis.** A technical reader new to Commonplace should understand what we want to find out, why it is difficult and worth pursuing, and how we could make progress even if our best current guess turns out to be wrong.

**What it is for.** The operator will read the draft to decide whether this statement of the program is right. The rest of [the plan](./plan.md) follows from that decision: the old research note, the other articles and the navigation pages are rewritten to agree with it. A draft that states the program plainly and shows its weak points serves that decision better than a polished one.

**Done means:** one file, `kb/work/research-programme-rewrite/draft-research-article.md`, that a reader can follow from start to finish, with every factual claim about the library linked to its source and every unsettled point marked as unsettled.

**Boundaries.**

- Write only that file. Do not edit the library, the old research note, any article or the navigation pages.
- Do not run experiments or paid model calls.
- Do not rename or move anything.
- Do not commit unless the operator asks.

## How to write a program still taking shape

**Let the question determine what evidence we need, not the available evidence determine the question.** Our evidence so far is weak. Use an episode to show how a problem arose or why competing explanations are hard to distinguish. Say separately what the episode establishes. A good example can motivate a conjecture without testing it.

Develop the most promising tentative answer far enough to explain why it might work. Give the strongest reason to doubt it. Where two accounts fit what we have seen, ask what we would expect to see next if one rather than the other were right. For example, an agent might have made a good decision because of a retained lesson, or it might have made the same decision all along. What would we need to preserve today to tell the difference later?

For each smaller conjecture, explain which part of the larger question it bears on, what would count against it and what even a favorable result would leave open. If we cannot yet say what would distinguish the answers, keep the question open and name the difficulty. Showing why a convincing demonstration is hard can itself advance the reader’s understanding of the program.

**The route is yours.** This is a way to reason about the article, not a required outline. The [material](./material-for-the-draft-article.md) offers starting points. Keep the [article short](./keeping-the-article-short.md): develop the questions that matter most rather than cataloguing every relevant result or prescribing experimental protocols.

**If you cannot finish,** prioritize the problem, the tentative explanation and its strongest rival, then the smaller questions that could discriminate between them. Mark gaps. Stop and report a conflict with a fixed point below rather than writing around it.

## Must keep

Fixed by the operator. Dates are 2026. Do not reopen these.

- **The focus.** "Commonplace investigates open-ended learning in localized forms." The full statement is the [research focus](../../reference/commonplace-declared-frame.md#research-focus) in the declared frame. Localized forms are the natural-language and formal-symbolic [representational forms](../../theory/definitions/representational-form.md#applying-the-labels) together.
- **The scope is stated by form, not by what can be inspected** (17 December). Whether a question about a system can be answered from its parts needs a stated question, and "the learning needs to be open ended and we cannot limit it to predefined operations". A form "does not mean that we'll always have the decomposition that we need".
- **The main question orients the work and is not a conjecture under test** (18 December). "The main question is very hard - it is hard to even state it precisely - because we don't know what is possible, we can compare it with humans - but even for humans we don't know if 'further development of the system' is possible, we don't even know what is 'further development', we don't know what tasks the future system is supposed to have."
- **Find smaller questions** (18 December): "smaller questions that can be turned into conjectures and which would kind of support our direction".
- **The point to attack** (18 December). Science and technology accumulate in writing, mathematics and procedures, while the people who take part keep learning. "This might be the main point to attack - our target is that continual learning that is required for using current systems", where current systems means the scientific and technological process.
- **The practical question and the fixed-weight bet** (20 December). Ask how to organize what agents leave behind so that successors can accomplish more than they could without it. Distinguish the conjecture that today’s models are already capable enough for sustained development from the research strategy of holding weights fixed. Also ask what the same record adds across upgrades. Treat reflection as a possible mechanism, not the whole ambition.
- **The LLM wiki is the first realization**, not the scope of the program. Other domains may call for developing new software.
- **No more than three main conjectures** (18 December). This is a ceiling, not a quota. The program can be worth pursuing before we have settled which conjectures best express it.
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

The operator reserves these decisions. Make the working assumptions clear without presenting them as settled.

- **Which smaller conjectures best serve the program.** Retention, criticism and method change are candidates, not required sections.
- **Whether transfer is a conjecture or a measure of progress.** The current trial tracks which decisions move to agents. That alone does not establish what the agents learned or whether the work improved.
- **What "research article" means.** Assume a self-standing piece for outside readers, in the register of `kb/articles/`. The old [research note](https://github.com/zby/commonplace/blob/33257abac00ca0fcec2e9d7fe180d13b00492633/kb/theory/commonplace-builds-a-theory-builder-and-tests-whether-it-learns.md) in `kb/theory/` is a different artifact, and its rewrite or retirement follows later. If the operator meant the note, the content still applies and the register changes.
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

Run `commonplace-validate kb/work/research-programme-rewrite/draft-research-article.md` and fix what it reports. Then report what the draft now makes clear about the inquiry, which observation would most change our thinking, what remains too vague to assess, and any departure from the brief or tension with a fixed point.
