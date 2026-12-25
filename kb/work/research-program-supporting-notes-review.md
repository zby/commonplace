# How to improve the notes behind the research program

Requested by the operator on 2026-12-24. Reviewed by Opus 5.6 against commit `19b9fe634`. Astra 6.3 commented on the first version, and this version includes the corrections (see [Astra's comment](#astras-comment)). The findings below describe the pages as reviewed; see [Status](#status-on-2026-12-25) for what has changed since.

**Target.** The request named `kb/work/intellectual-generations/research-program.md`. That workshop closed, and the article moved to [kb/articles/research-program.md](../articles/research-program.md) in `12b069fc7`. This report covers the 27 entries in its `source_notes` and one further page it links from the body. I read each page in full, and read the passages in the library that link to them. I did not re-read the external sources behind the ingests.

## Status on 2026-12-25

**Done**

- The automatic reviews ran on all 28 pages. Their three failures are fixed: the Niklaus ingest, the automated-synthesis note's claim about task completion, and the Bitter Lesson note's attribution to Sutton (`f485bf77a`).
- The Niklaus ingest and audit no longer overstate what the run shows (`2092d68d5`).
- The write-brief pilot states its scoring dependence at the start and explains its item counts. ADR 092 no longer rests on the one-line or rebuilt-brief verdicts (`3b09c8f1c`). The note was then renamed (`39d40ade1`).
- The five misdirected links in section 3, the "learning" sentence and the gradient sentence are corrected.

**Changed by other work, so recheck before acting**

- The declared frame no longer lists hypotheses (`f3b85ad5f`). Section 2 and the frame comparison in section 1 describe the earlier version.
- The article now separates greater returns today from persistent complementarity, and the second has [its own note](../theory/learning-in-several-forms-may-stay-competitive-as-compute-grows.md). Section 1's advice on that conjecture and the line numbers in section 4 predate this.
- The Bitter Lesson note was revised separately (`1375c1d1b`).

**Open**

- The article's own repairs: the theory-and-capacity note in `source_notes`, the extra links, and failure records for the group without the explanation.
- The theory-revision note's test counts cases where the theory fails completely, but its scope excludes them. Needs the operator's decision.
- The accounting for the reconstruction conjecture, then whether it gets its own note.
- The remaining revisions in sections 5 to 7, including automated synthesis, theory revision and the store-versus-recompute filename.

## Main findings

1. **The article's three conjectures have no owner in the library.** The notes support the steps around each conjecture, but none states the conjecture itself. The strongest counterargument to the second one sits in an unadopted proposal the article does not link.
2. **The declared frame and the article select different hypotheses, and nothing maps one to the other.** Two of the article's three conjectures are missing from the frame's list of four, and the third appears in a different form.
3. **Five library pages send readers looking for "the research program" to the wrong article.** They link the companion essay.
4. **Two article links promise more than their targets say**, and one proposed test gives explanations an easier opponent than the supporting note requires.
5. **Most notes do their job.** Eleven of the 28 need no change for the article. The heaviest repairs are to three notes: the theory-revision note, the automated-synthesis note and the theory-and-capacity note.

## 1. Give each conjecture an owner

### Reconstruction costs grow faster than reuse costs

The article predicts that the **ratio** of reconstruction cost to reuse cost rises as discoveries build on one another. A constant ratio refutes it. Nearby pages say something else:

| Page | What it says |
|---|---|
| [Raw accumulation](../theory/raw-accumulation-does-not-create-usable-memory.md) | Preparing material pays when the same work would otherwise be repeated often enough. This is a break-even condition, not a growth claim. The article does not link it. |
| [Store versus recompute](../theory/llm-recompute-cost-inverts-the-store-vs-recompute-default.md#what-does-it-cost-to-keep-work-already-done) | Which costs to charge to retention. Nothing about growth. |
| [Searchable raw logs](../notes/are-searchable-raw-logs-enough-for-agent-memory.md#what-would-show-us-wrong) | Notes should cost less than logs alone as investigations combine more records. A constant twofold advantage would count in favor here and against the article's conjecture. |
| [Frame](https://github.com/zby/commonplace/blob/19b9fe634388b1ecea54c3a8248cb87652f66159/kb/reference/commonplace-declared-frame.md#research-focus), second hypothesis | Maintained knowledge can cost less than reinterpreting history **for recurring decisions**. The article's condition is that discoveries build on earlier ones. |
| [Traces proposal](../theory/proposals/retained-theories-compared-with-retained-traces-under-resource-limits.md#some-decision-budgets-require-reuse) | Growing history alone does not make reuse necessary. A bounded lookup may suffice, and rebuilding at doubling sizes can bound the average work per record. |

**Recommendation: write one conjecture note in `kb/theory/`.** It should:

- **settle the accounting first.** Suppose preparing a result costs 10 once, each reuse costs 1 and each reconstruction costs 2. After *n* uses the cumulative ratio is 2*n*/(10 + *n*), which rises even when the tasks are independent. A rising cumulative ratio is therefore weak evidence that growing dependencies are the cause. Report cumulative costs and the cost of each further stage separately, and compare dependency chains of different depth at the same number of reuses. This also bears on the article's TODO at line 162;
- state the ratio claim and the dependency structure it relies on;
- answer the two objections in the traces proposal, in ordinary words, since a proposal cannot serve as a premise;
- say when upkeep grows as fast as reconstruction. [Localized retention](../theory/localized-retention-pays-where-change-is-sparse-in-a-matching.md) says when checking a change stays local: few units change, few others depend on them, and those dependencies are known. It gives no growth rate, so the note must supply that step;
- distinguish "reuse is cheaper" from "reuse gets relatively cheaper", and say which observation bears on which;
- address Hatchery's result, quoted in the logs reply: a wiki added after each task helped Sonnet 5.5 but added nothing for Opus 5.5. That suite measured reward, so it says nothing about relative cost growth in either direction. It is a reason to repeat the comparison across model strengths.

The logs reply, the frame and the article can then link to that note.

### Invest in explicit knowledge rather than training methods

[The Bitter Lesson note](https://github.com/zby/commonplace/blob/19b9fe634388b1ecea54c3a8248cb87652f66159/kb/theory/the-bitter-lesson-selects-production-methods-not-representational.md#the-conjecture-and-the-stake) conjectures that learning in more than one form **can remain on the efficient frontier**. The article claims **greater returns** from one investment for much of open-ended work. The article's claim is much stronger, and a reader following the link will not find it.

**Recommendation: let the article own this bet, and link to it from the frame.** The parts that transfer already have notes: shorter loops, recurring use costs and credit assignment. A theory note would mostly repeat them. In the article, make clear that the linked note supports only the distinction between how knowledge is found and how it is recorded.

### Investigate proposals briefly before choosing

No note states this prediction. The [caution note](../theory/even-complete-records-may-not-show-that-we-were-too-cautious.md#take-the-risk-on-purpose), linked just before the proposed studies, already covers the design of both: when an equal-effort comparison is enough, and when to sample rejected ideas and use a different judge. Four more notes bear on the conjecture:

- [Search must be allocated before decisive evaluation](../theory/open-ended-improvement-allocates-search-before-evaluation.md) explains why the choice comes before the evidence.
- [A search controller is tested by what it brings forward](../theory/a-search-controller-is-tested-by-what-it-brings-to-stronger-evaluation.md) supports the article's two-group comparison.
- [Unsteered LLM peers](../theory/unsteered-llm-peers-spot-discrepancies-more-than-promising-problems.md) conjectures the weakness the operator reports: agents notice local discrepancies more readily than promising problems.
- [Can an LLM recognize a useful new concept?](../theory/questions/can-an-llm-recognize-a-useful-new-concept.md) asks the article's question directly.

**Recommendation: point to the caution note's section first, then consider the first and last of these. Do not write a new note yet.** The article hints at a mechanism: asking for a test can expose a useful question inside a flawed proposal. That improves the proposal, which differs from helping people select among proposals. The study should record whether the winning question existed before the preliminary investigation.

## 2. Align the frame with the article

| Frame hypothesis | In the article? |
|---|---|
| Agents can repeatedly reduce what successors must understand | Mentioned, then left to the essay |
| Organizing knowledge can cost less than reinterpreting history | Yes, as a stronger claim under a different condition |
| Retained explanations need fewer new observations | Yes, as a possibility rather than a named conjecture |
| Investigations can make later investigations more productive | No |

The article's first and third conjectures are missing from the frame. The article's opening question matches the frame's practical objective, not its research question about sustaining open-ended progress. None of this is a contradiction, and the article's brief rules out a catalogue of the program. The gap is that a reader of either page cannot tell how its claims relate to the other's.

**Recommendation.** Add links from the frame to the article's conjectures, and say where the article's version is stronger or has a different condition. Neither page needs a complete list.

## 3. Repair links that go to the wrong place

These pages say "research program" but link [The forgetful scientists](../articles/the-forgetful-scientists.md):

| Page | Better target |
|---|---|
| [Competing causal theories](../theory/competing-causal-theories-can-guide-distinguishing-experiments.md), line 53 | `research-program.md#what-makes-explanations-valuable` |
| [Theory and capacity building](../theory/theory-and-capacity-building-make-the-same-kind-of-commitment.md), line 47 | `research-program.md#what-makes-explanations-valuable` |
| [Open-ended knowledge work](../theory/open-ended-knowledge-work-shares-one-epistemic-layer-across-roles.md), line 129 | `research-program.md` |
| [Theory-builder tag page](../tags/theory-builder-README.md), line 32 | `research-program.md#what-makes-explanations-valuable` |
| [Improvement-loop tag page](../tags/improvement-loop-README.md), line 55 | Neither article asks its question. Link the frame's fourth hypothesis or rewrite the line. |

The [compression workshop](./compression-abstraction-and-explanation/README.md) has the same problem. It calls the essay "the research program article", so its commission no longer says which article its results should serve.

## 4. Where the article and its support disagree

- **Dependent conclusions (article line 149).** The article says one changed assumption may force us to revisit dozens of conclusions. The linked [checking note](../theory/checking-retained-results-trades-cost-against-reliance-risk.md) covers how often to check one result, not how changes spread. Add a link to the localized-retention note.
- **Cost of training (line 97).** The article says recurring use costs could outweigh the cost of training. The linked [cost note](../theory/one-case-for-continued-weight-updates-rests-on-the-recurring-cost-of.md#scope) leaves that comparison open. The article's "could" is defensible, but it should say the linked note covers only the use side.
- **Testing explanations (line 176).** Both groups get the same rule and only one gets the reason. The [supporting reply](../notes/what-does-a-learning-system-gain-by-retaining-a-theory.md#bet-three-carrying-the-tested-account-across-jobs-saves-work) also gives the group without the explanation searchable records of the earlier failures. Without them, the explanation may win only because it carries extra evidence. Add the records to the article's test. Count new observations separately from total work: reading a configuration costs work even when no build fails.
- **New concepts (TODO, line 107).** [Does LLM guidance speed up the search for new concepts?](../theory/questions/does-llm-guidance-speed-up-the-search-for-new-concepts.md#who-supplied-the-distinction) already asks how to tell a familiar idea from a new one. Link it from the TODO.
- **Why the agent missed the denominator (lines 190–192).** The two explanations and the experiment come from [Can we fix an LLM's mistake?](../theory/questions/can-we-fix-an-llms-mistake-once-and-for-all.md#what-could-we-change), which this passage does not link. It links a note whose example is an abstract probability model.
- **Lineage.** The article links the theory-and-capacity note at line 63 but omits it from `source_notes`.

## 5. Division of work between notes

- **The build-failure case appears twice, for two purposes.** In the theory-retention reply, an indirect include exposes a gap in a patch. In the [theory-revision note](../theory/revising-retained-theory-should-take-fewer-samples-than-reconstruction.md), the exporter later *gains* include support, and the case leads into scoring predictions. Keep the diagnosis in the reply. Keep a shorter version beside the scoring argument, and link the two.
- **The article's version is a third case.** Switching packaging programs may only require applying the unchanged explanation to a new list of files. The theory-revision note could use it as a contrast between applying a theory and revising one.
- **The denominator example appears in the article, the question note and the index note.** This is reasonable: each uses it for a different question. Leave it.
- **The incident table is well divided.** The logs reply holds the case and the store-versus-recompute note holds the accounting. Leave it.
- **The index note does three jobs:** a conjecture with its test, a comparison of lookup routes, and the harder case where the agent must first recognize its problem. The article needs only the first. Wait for the parked [wiki workshop](./why-a-wiki/README.md) before splitting, because it starts from the third.
- **The caution note covers rejected ideas and unneeded guards.** The article uses only the first. Do not split it: both follow from one argument, and the operator directed the current arrangement.

## 6. Note by note

"Fits" means the note supports the sentence that links it.

| Page | Support | Action |
|---|---|---|
| [Declared frame](https://github.com/zby/commonplace/blob/19b9fe634388b1ecea54c3a8248cb87652f66159/kb/reference/commonplace-declared-frame.md) | Fits the objective, not the program | Align the hypotheses (section 2) |
| [Searchable raw logs](../notes/are-searchable-raw-logs-enough-for-agent-memory.md) | Fits both uses | Say how its test relates to the ratio claim. Widen the description, which covers only replies to Hatchery's article |
| [Index conjecture](../theory/what-an-agent-knows-should-predict-which-indexes-improve-recall.md) | Fits | Defer the split (section 5) |
| [Theory and capacity building](../theory/theory-and-capacity-building-make-the-same-kind-of-commitment.md) | Fits | Fix the link and the use of "learning" (section 7) |
| [Can we fix an LLM's mistake?](../theory/questions/can-we-fix-an-llms-mistake-once-and-for-all.md) | Strong | None. Link it a second time from the article |
| [The Bitter Lesson, Sutton](../sources/sutton-the-bitter-lesson-original-essay.ingest.md) | Fits | None |
| [Bitter Lesson and production methods](../theory/the-bitter-lesson-selects-production-methods-not-representational.md) | Fits the distinction, not the conjecture | Cite the ingests. Add Niklaus as a harness-search case |
| [Niklaus ingest](../sources/niklaus-evolve-the-harness.ingest.md) | Fits. The three figures match | Point to the audit note. It still says the code was not inspected |
| [Niklaus audit](../theory/evidence/niklauss-harness-loop-relied-on-an-outer-human-reflective-loop.md) | Strong | Add inbound links. Among the pages I scanned, only the article links it |
| [Credit assignment](../theory/credit-assignment-without-a-chain-rule-is-a-debugging-problem.md) | Partly | Correct the gradient claim and address textual gradients (section 7) |
| [Sutton and Javed](../sources/sutton-javed-why-ai-models-stop-learning.ingest.md) | Fits | None |
| [Shorter learning loops](../theory/shorter-learning-loops-can-accelerate-discovery.md) | Strong. Its arithmetic checks | None |
| [Recurring cost of experience](../theory/one-case-for-continued-weight-updates-rests-on-the-recurring-cost-of.md) | Partly (section 4) | Loosen the dense paragraphs on recognition and application, within the brief's 900-word limit |
| [Competing causal theories](../theory/competing-causal-theories-can-guide-distinguishing-experiments.md) | Fits, but hard to enter | Open with a plain case. Move the two compression paragraphs out: the title claim does not need them |
| [Write-brief pilot](../theory/evidence/in-a-small-pilot-full-write-briefs-reduced-edit-drift.md) | Strong. All table figures match | Qualify the opening and explain the item counts (section 7) |
| [ADR 092](../reference/adr/092-write-briefs-are-optional-sidecars-named-by-a-validated-pointer.md) | Fits | None |
| [The forgetful scientists](../articles/the-forgetful-scientists.md) | Strong | None |
| [Abstraction and prerequisites](../theory/abstraction-can-remove-prerequisites-for-the-next-advance.md) | Strong | None. It does not support "abstraction is a form of compression", which the article asserts without a link |
| [Scaling and scaffolding](../theory/scaling-absorbs-scaffolding-at-fixed-difficulty-not-at-the-frontier.md) | Fits | None |
| [Checking retained results](../theory/checking-retained-results-trades-cost-against-reliance-risk.md) | Partly (section 4) | None in the note. Add the second link in the article |
| [Model upgrades](../theory/model-upgrades-obsolete-notes-by-function-rather-than-uniformly.md) | Strong | Trim the 14-entry footer, which mostly repeats body links |
| [Explanatory reach](../theory/first-principles-reasoning-selects-for-explanatory-reach-over.md) | Fits | Remove the footer source it calls "not load-bearing here" |
| [Retaining a theory](../notes/what-does-a-learning-system-gain-by-retaining-a-theory.md) | Fits. Its test is stricter than the article's | None. Keep it as owner of the build case |
| [Store versus recompute](../theory/llm-recompute-cost-inverts-the-store-vs-recompute-default.md) | Fits | Rename the file (section 7) |
| [Revising retained theory](../theory/revising-retained-theory-should-take-fewer-samples-than-reconstruction.md) | Fits, but too long to follow | Shorten it (section 7) |
| [Known-target benchmarks](../theory/known-target-discovery-benchmarks-show-reachability-not-discovery.md) | Fits | Cite the GIANTS ingest. Cut the repeated statements of the main distinction |
| [Automated synthesis](../theory/automated-synthesis-is-missing-good-oracles.md) | Weak | Revise it (section 7) |
| [Complete records and caution](../theory/even-complete-records-may-not-show-that-we-were-too-cautious.md) | Strong. Its sampling arithmetic checks | None |

## 7. Problems unrelated to the article

**Substance**

- **Theory and capacity building contradicts our vocabulary.** Line 18 says whether a change amounts to learning "turns on whether they improved the learner". The [writing decision](../reference/vocabulary-collisions/learning.md) says learning is the retained change and improvement is a separate outcome. The article follows the decision.
- **Credit assignment overstates what gradients give us.** It says backpropagation computes "how each parameter contributed to a loss". A gradient gives the loss's sensitivity to small changes, as the article says. The note also never mentions textual gradients, although the [coevolution note](../theory/treat-continual-learning-as-representational-form-coevolution.md) lists them. They are the obvious objection to the article's "no equally general method".
- **Automated synthesis asserts more than it shows.**
  - "Experiments with this KB confirm" cites no experiment.
  - The title and description state flatly what the body calls a working diagnosis.
  - The MASS result, where a stronger optimizer helped more than a stronger evaluator, appears only in the footer. It bears against the main claim and belongs in the argument.
- **The write-brief pilot reports three item counts without connecting them:** 378 items in total, 350 realized by the commissioned versions, and 349 per replicate implied by the table. The 38 undelivered opportunities per arm (19 items, each tried twice) cover only part of the gap of 29. Check the records before explaining the rest.
- **The pilot's opening hides its main qualification.** The title, description and opening state the one-line and rebuilt-brief results without conditions. Only *Limits* says that both verdicts depend on excluding incomplete edits, a choice made after the results were seen. The article is more open about this than its evidence. Add the restriction to the opening and put the alternative verdicts beside the table.

**Form**

- **Theory revision runs to about 4,000 words with 31 footer entries.** Its test design alone takes about 690 words. Cut the footer to links that add something the body does not. Then consider moving the test design to its own page.
- **Store versus recompute has an outdated filename.** The title says "shifts" and the file says "inverts". Six links in five files still use the old title. Relocate the note in its own commit, then correct those links.
- **Sources we have ingested are cited by outside URL.** The Bitter Lesson note does this for Sutton's essay, Symbolic Learning, Memento-Skills, Co-Harness and AlphaDev. The known-target note does it for GIANTS.
- **Automated synthesis uses an old title** for [What gaps remain in our learning loop?](../theory/questions/what-gaps-remain-in-our-learning-loop.md) and relies on the unexplained term "boiling cauldron".
- **A handled message is still open.** The article already contains the bridge requested in [the raw-logs handoff](../messages/20261224T130508Z-memory-notes-research-program-reusing-intermediate-results.md), which also names the old path.

All 28 pages pass `commonplace-validate`. The only warning is on the Niklaus ingest, about a leftover "snapshot required" marker.

## Suggested order

1. **Small repairs:** the links in section 3, the learning and gradient sentences, the missing `source_notes` entry, and the article's extra links and stronger test.
2. **The pilot's opening,** because it affects what readers may conclude from the article's one completed study.
3. **The accounting for the reconstruction conjecture,** then the operator's decision on whether it gets its own note. Matching changes to the logs reply and the frame follow.
4. **Revisions:** automated synthesis, then theory revision, then the opening of competing causal theories.
5. **The rename,** alone in its commit.

## Astra's comment

Astra 6.3 read the first version, the article, its brief, the frame and supporting notes. It made seven points. I checked each against the cited pages and adopted them, with one difference:

- **Corrected errors:** the two build cases are not the same case, the Hatchery result has no direction for cost growth, and one replacement link pointed to the wrong section.
- **Added:** the accounting problem with cumulative ratios, the pilot's buried qualification and the caution note's coverage of both proposed studies.
- **Softened:** the claim that the frame and the article describe different programs, and the call for a complete list in the frame.
- **Where we still differ:** Astra would let a new page for the reconstruction conjecture wait. I would still write one once the accounting is settled, because three pages now state different versions of the claim.

Astra also ranks the filename change as able to wait. It was already last here. The full answer is in the local run record `38a4714f974b446c90ebe0e3c52f7042`, which is not tracked.

## What this review did not check

I judged support from the pages themselves. I did not verify external claims at their sources, rerun the Niklaus repository audit or test any conjecture. I read inbound passages from theory, notes, reference, articles, instructions, tags and types, not from workshops or analyses. For the most-cited notes I read a short excerpt around each body link rather than the whole citing page.
