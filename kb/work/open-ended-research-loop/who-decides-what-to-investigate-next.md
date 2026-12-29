# Who decides what to investigate next?

[Workshop](./README.md) · [Thought experiment in §3](./outline.md#3-what-did-we-decide-for-the-agents) · [Historical example in §5](./outline.md#5-who-changes-the-way-we-investigate)

**Open question:** should [What gaps remain in our learning loop?](../../theory/questions/what-gaps-remain-in-our-learning-loop.md) state the following conjecture alongside its account of what still depends on people?

> Agents using a fixed model could sustain open-ended inquiry by developing and criticizing theories, including theories about their own research methods. People could supply purposes, problems and objections. Agents would choose the next investigation and decide which methods to revise and which revisions to adopt.

This is a proposed bet, not a result or a promise of indefinite progress.

## Why the 200 pairs matter

A team can [propose tests, reject poor ones and retain better ones](../../theory/a-proposal-selection-loop-requires-search-evaluation-and-retention.md) without ever reconsidering our choice of cases. If it can inspect only the changed pairs, it cannot establish what actually happened elsewhere. [Learning inside a fixed decomposition](../../theory/learning-inside-a-fixed-decomposition-inherits-its-mistakes.md) explains the limit. If the team has the whole rulebook, the question changes: will it think to look, and why spend time there?

[Choosing where to search](../../theory/open-ended-improvement-allocates-search-before-evaluation.md) comes before the evidence that would vindicate that choice. A team told to find a counterexample among unchanged rules has received the very lead we want to see it originate.

## What carried over in Commonplace?

[ADR 107](../../reference/adr/107-classify-memory-by-scoped-findings.md) addressed a classification mistake. A list of system-wide labels could suggest complete coverage. Replacing it with *unknown* erased established findings. Recording each finding with its limits preserved both. The [memory comparison](../../theory/keeping-only-a-correct-verdict-can-erase-settled-findings.md#what-a-system-wide-label-leaves-out) could count systems with at least one automatic route while withholding an estimate of how many had only automatic routes.

[ADR 109](../../reference/adr/109-publish-analyses-with-declared-limits.md) faced a publication decision after two runs stopped with unresolved findings. Could a report be published without letting a disputed value enter a comparison as settled? A caveat in the overview would not accompany an extracted value. The policy therefore requires the value itself to express the uncertainty or the issue blocks publication. The decision explicitly cites the earlier design as enabling that requirement.

**What the record establishes:** a way of recording uncertainty developed for classification supported a later publication policy. The operator selected the policy. **What it does not establish:** that an agent recovered the earlier explanation, recognized an analogy and redirected a different investigation. At the time of ADR 109 no model run had exercised the policy. This is a design decision, not a measured outcome. It builds on the classification design, not the hypothetical rulebook diagnosis.

For a direct example of who reframed a question, [the concept-formation case study](../../reference/case-studies/who-reconsidered-the-two-concept-formation-notes.md) records 21 local repairs before the operator asked what job a note should do. The [harness audit](../../theory/evidence/niklauss-harness-loop-relied-on-an-outer-human-reflective-loop.md) is a comparison outside Commonplace. Keep both in reserve rather than interrupt the memory example.

## What the library lets us distinguish

- **Who decided?** [Computational closure](../../theory/methodological-and-computational-closure-track-different-changes.md) concerns which decisions still require a person. It does not require the written method to settle every judgment. [The bootstrap account](../../notes/how-can-commonplace-bootstrap-an-autonomous-improvement-loop.md) distinguishes external feedback from a person choosing an internal update.
- **What changed later work?** [Retaining a theory](../../notes/what-does-a-learning-system-gain-by-retaining-a-theory.md#domain-theories-program-theories-and-self-theories) can change how a team investigates its own methods. Selecting successful edits by score alone does not establish that an explanation did the work.
- **Was the change worthwhile?** [Revising methods does not guarantee compounding gains](../../theory/reflective-method-revision-does-not-compound-by-construction.md). A team may get better only at detecting errors its checks already expose. Look for [effects on later investigations](../../theory/compounding-is-tested-in-later-improvement-not-by-the-accepting-metric.md) beyond the score that admitted the revision.

A stronger historical example would need a trace from an earlier diagnosis to a later choice of question or evidence, including who made the connection. Similar outcomes alone would not suffice. A separate note would need to explain something that question and [the account of outgrowing the initial methods](../../theory/a-bootstrap-fits-the-bitter-lesson-only-if-learning-outgrows-it.md) do not already cover.
