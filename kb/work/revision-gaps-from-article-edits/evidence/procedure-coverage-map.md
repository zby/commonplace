# Procedure coverage map

What the existing writing, review and revision procedures check, and what kinds of change each can make. Read on 2026-12-31 at commit `3d0e901a8`. Sections 1–4 report what the files say. Section 5 holds proposals. Sentences marked **Inference** are the mapper's reading, not text in a file. No procedure was run for this map.

**Path prefixes.** `I/` = `kb/instructions/`, `P/` = `kb/instructions/simplification-passes/`, `G/` = `kb/instructions/review-gates/`, `C/` = `kb/instructions/compression-bundle/`, `L/` = `src/commonplace/lib/review_workflows/`. Numbers after a colon are line numbers.

## Main result

- The procedures can make an existing point easier to find. They move it forward, state it before its example, define its terms, or remove what surrounds it.
- None asks, for each section, whether the reader has been told why to read it or what to watch for. The nearest is the gate `prose/riddle-and-suspense`, which checks this for examples, comparisons, calculations and teasers only.
- Nothing forbids adding a sentence of motivation outright. The edit contract forbids new claims, not new sentences (`P/execute-a-revision-pass.md:59`). But no pass is told to add one, and three criteria can count against one ([section 3](#3-structural-limits)).
- A whole-text reading that reports where the reader lost the thread exists only as manual prompts.

## 1. Coverage table

Column meanings. **Edits**: cuts, rewords, restructures, adds, changes claims. **Collection-aware**: whether its text or inputs make it behave differently for `kb/articles/` than for a theory note. **Reader/purpose**: whether it is given the write brief or a stated purpose.

### Automated revision (`commonplace-revise`)

| Step or pass | Reader need addressed | Edits | Collection-aware | Reader/purpose |
|---|---|---|---|---|
| Purpose assessment, `I/assess-purpose.md` | Names the reader, their task, and "the least the artifact must establish" (12–13) | None; frames the plan. Asks what can be shortened (13), not what is missing for a first reading | No | Yes, it produces the purpose |
| Assessor, `P/revise-an-article-or-note.md` | Ranks changes against the purpose (28–33) | None; chooses passes, stops, or commissions a rewrite | Indirectly. Its supplied inputs are the text, this instruction, the purpose assessment, brief, pass list, findings, reports and earlier decisions (`L/revise.py:685-711`). `COLLECTION.md` is not among them. It sees collection findings when a stored collection review warned or failed | Yes: brief, `--purpose`, `--must-keep` |
| `narrow-overclaims` | Claims match evidence | Rewords, narrows claims. Skipped unless must-keep is non-empty (`L/revise.py:1002`) | No | Yes |
| `abstractions` | One name per thing | Rewords, per-item | No | Yes |
| `readability-and-flow` | Point before example, comparison basis, scannable lists, connectives between merged paragraphs, first-reading parse (26–56) | Restructures, rewords, cuts. Adds only a connective (48) or a comparison basis (37–38) | No | Yes |
| `plain-wording` | Common words, literal statements | Rewords, cuts, per-item | No | Yes |
| `opening-and-title` | A TL;DR readable alone; states "the alternative the artifact denies … so the reader knows what is at stake" (23–24); definitions at first use (28) | Rewords. Adds a definition and a one-sentence stake, in the TL;DR only. Title is proposed, not applied | No | Yes |
| `place-external-systems` | Locating known systems against the criteria | Adds sourced placements. Needs evidence inputs (19–24) | No | Yes |
| `audit-a-prior-pass` | Restores unjustified cuts | Restores earlier material only | No | Yes |
| `repair-claim-title` | Informative claim title | Rewords the H1 and description | Only through the gate `frontmatter/claim-strength`, which needs `title-as-claim` | Yes |
| `split-out-a-treatment` | Short passage, long argument elsewhere | Cuts and moves; never run by the workflow (`L/revise.py:245`) | No | n/a |
| Fix a finding, `I/fix-warnings/fix-strategy-taxonomy.md` | Source residue, calibration, grounding, completeness | Lightest change to the named passage (41–42). Can add framing (73), a qualifier (111), a short acknowledgement (133) | No | Yes |
| Rewrite writer, `I/rewrite-a-note/write-a-rewrite-candidate.md` | The commissioned contribution | Any, including claims within authorized sources. Told to write "the shortest note that makes the commissioned contribution clear" (8) | **Yes**: gets the collection and type contracts (`L/rewrite.py:237-244`) | Yes: commission and brief |
| Rewrite reviewer, `I/rewrite-a-note/review-a-rewrite-candidate.md` | "Start with the reader's task. Does each substantive passage help with it?" (10) | None. The question finds surplus passages; it does not ask what is absent | **Yes**, same inputs | Yes |

"Yes" for a pass means the runner supplies `purpose` and the brief as inputs (`L/revise.py:1009`). With `--pass` or `--finding` and no `--purpose`, the purpose text says the operator named none (`L/revise.py:237`).

### Review criteria (`commonplace-review`, no edits)

A catalog reviewer gets the note and the gate text. The prompt names no reader, purpose or brief (`L/gates.py:331-363`). A gate can be narrowed only by type or trait, not by collection (`L/criteria.py:190-196`). There are 43 catalog gates. `research-program.md` declares no traits, so the eight trait-bound gates and the definition gate do not apply to it. The other 34 judge an article by the same text as a theory note.

| Gate or criterion | What it fails | Can ask for added material? |
|---|---|---|
| **Accessibility** | | |
| `undefined-terms` | Term with no gloss | **Yes**: inline definition |
| `unidentified-references` | Named system not identified | **Yes**: short identification |
| `jargon-persistence` | KB term reused without context | Partly: refresh the context or use plain language |
| `notation-opacity` | Notation from another note | Prefers replacement to glossing |
| **Prose** | | |
| `riddle-and-suspense` | Reader must puzzle out what an example, comparison or calculation shows (14–25) | **Yes**: "the shortest lead-in that gives the point before the details" (36–38). A buried thesis or section order alone does not qualify (33) |
| `orphan-references` | Figure or study without source or context | **Yes**: source or context |
| `unbridged-cross-domain` | Evidence transferred without a stated bridge | **Yes**: the bridge |
| `proportion-mismatch` | Main idea thinner than secondary material | Implied; the only remedy named is splitting (20) |
| `redundant-restatement` | Section opening restates, or closing previews the next section (14–22) | No; cuts. Allows a one-sentence transition (24) |
| `source-residue` | Narrow framing leaked into a general note | Framing as an example |
| `mannered-prose`, `anthropomorphic-framing` | Ornament; mental attribution | No; rewords |
| **Structural** | | |
| `general-before-specific` | Section with an instance precedes its general rule | No; reorders |
| `compound-bullet`, `bullet-capitalization` | List form | No |
| **Complexity** | | |
| `could-be-a-paragraph`, `claim-to-section-ratio`, `framework-decoration`, `connection-inflation` | Too much structure for the content | No; cuts or merges |
| **Sentence** | | |
| `local-redundancy` | Deletable unit, including "a lead-in that only announces that something matters" (22) | No; cuts |
| `stock-phrases` | Filler patterns | No; cuts |
| `clause-packing`, `parsing-ambiguity`, `framing-mismatch`, `misleading-link-text`, `concept-attribution` | Sentence-level misreading | No; rewords |
| **Semantic** | | |
| `underspecified-assertions` | A choice left open that changes truth or implication | Names the missing choice; does not supply it (35) |
| `grounding-alignment` | Citation overstates support; advice without its basis | **Yes**, for recommendations and citations |
| `completeness-boundary-cases` | Taxonomy misses cases | Yes, or narrower scope |
| `conceptual-role-conflation`, `epistemic-status-blur`, `internal-consistency` | Mixed roles, statuses, contradictions | Status markers at most |
| `explication-quality` (definitions only) | Term not sharpened, no operational payoff | Yes |
| `explanatory-reach` (title trait) | No mechanism for why the claim holds | Yes. Does not apply to an article without a title trait |
| `load-bearing-qualifiers`, `unearned-generality`, `unwarranted-scope` (title traits) | Qualifier or scope errors | No; claim wording |
| **Frontmatter** | | |
| Six title and description gates (four need a title trait) | Claim, linking, retrieval | Description content only |
| **Lenses and reports** | | |
| `collection` | Breach of the note's `COLLECTION.md`, using its `## Review` list (`L/gates.py:386-394`) | Whatever that contract asks. **The one collection-aware criterion** |
| `type` | Breach of the type spec | For an article, almost nothing: the spec is "deliberately nearly empty" (`kb/articles/types/article.md:10`) |
| `critique` | Strongest objection to the central commitment | Constructive findings about content, not reading |
| `friction`, `I/composition-friction-gate.md` | Weak inferential joints (25–29) | Names the joint and what its reason fails to establish |
| `premises` | Weak premises | Missing boundary conditions (57) |
| `role` | What other KB notes need from this one | Reports unmet needs of dependents, not of readers |
| `compression/core-claim-obscured` | Main claim hard to find | No; moves, restates or cuts |
| `compression/branch-bloat`, `detail-overhang`, `marginal-value-redundancy` | Material that does not earn its space | No. `marginal-value-redundancy:28` protects exposition "required by a non-specialist audience (such as external-facing articles in `kb/articles/`)". **The only check whose text names articles** |
| Compression synthesis | Up to three high-impact simplifications | Can suggest "making the role of a load-bearing paragraph explicit" (11) |

### Session procedures

| Procedure | Reader need addressed | Edits | Collection-aware | Reader/purpose |
|---|---|---|---|---|
| `cp-skill-edit` | None named. "Settle the intended change from the request, incumbent and brief" (19) | Any the operator asks for | Yes, reads `COLLECTION.md` (18) | Brief yes; does not ask who the reader is |
| `cp-skill-write` | Audience, question, reader update (63–66) | New document | Yes (41) | Yes. No later check that the draft delivers the update |
| `cp-skill-write-multistage` | Contribution and audience in the brief (273) | New document or rewrite | Yes | Yes. Reviewer checks "intent and omissions … specificity, relevance, and prose" (352–354) |
| `cp-skill-develop` | Applies `assess-purpose` (21). Reviewer blocks when "sentences need a second reading, points repeat, or unneeded terms obscure the argument" (46) | Any; up to three notes | Yes (30) | Yes. The block list names no missing motivation or lost thread |
| `cp-skill-autoreason-revision` | Flow, unsupported transitions, places "harder to follow than necessary" | Rewords, restructures. Critic may not ask for new claims, evidence or sections | No | Judges see only the candidates |
| `cp-skill-review` | Runs the criteria above | None | Through `collection` | No |
| `I/revise-note.md` | Logical gaps, flow breaks between sections, "'therefore' … without the intermediate step" (25–31) | Rewords, restructures, cuts and **adds bridging sentences** (37) | No | No. Among instructions and reference docs, linked only from `P/README.md:18`; no skill routes to it |
| `I/simplify-prose-sentence-by-sentence.md` | States the relation between sentences (27) and what an example establishes (29) | Rewords, adds connectives; defers structure | No | No |
| `I/simplify-prose-with-established-style-advice.md` | First-reading clarity | Rewords; will not redesign the argument (12) | No | No |
| `I/edit-with-churchill-and-zinsser.md` | Brevity and directness | Cuts, rewords | No | No |
| `I/asd-ste100-inspired-rewrite.md` | Short sentences, explicit connections (20) | Rewords | Reads the contract (12) | No |
| `I/critique-note.md` | Same method as the `critique` report | None | No | No |
| `I/publish-an-article.md` | Contract compliance, onward path (15) | None to the body | Articles only | No. Requires no reading by an outside reader |
| `I/stage-an-article-package.md` | Terms and sources available without links | Adds appendices, not body text | Articles only | No |
| `I/deepen-the-task.md`, `I/orient-before-writing.md` | None; task method and KB constraints | None | Second takes the collection | Partly |
| `I/continue-a-revise-pass.md`, `I/decide-items.md`, `I/approve-a-text.md` | The operator's attention, not the reader's | Apply decided changes | No | Pass on the plan's purpose |

### What the article contract itself asks

`kb/articles/COLLECTION.md` is the strongest statement of reader needs:

- technical readers with no KB context (10)
- say what each example establishes; state "transitions instead of leaving the reader to infer them" (12)
- each paragraph explains, supports, qualifies or advances the argument (46)

It does not ask that the reader be told why a section matters, what to watch for, or what the piece will do. Three lines lean the other way: no hooks in the explanatory pass (18), delete a qualification that does no new work (47), and do not request hooks until the explanatory tests pass (50). **Inference:** a reviewer could mistake a plain statement of why a section matters for a hook, because the contract does not separate the two.

The brief `kb/articles/research-program.brief.md` lists content to keep and exclude. It names no reader. The write-brief type asks for "the intended effect on the reader first" (`kb/types/write-brief.md:18`) but has no field for who the reader is.

## 2. Reader needs tested

| Need | Coverage | Basis |
|---|---|---|
| **Motivation before detail** (why this matters, what to watch for) | **Partly, by `riddle-and-suspense`**, limited because it covers only teasers, question sequences, analogies, worked examples and comparisons (`:21-25`). It asks what point is withheld, not why the reader should care. A clear section with no stated reason to read it passes | No other gate or pass asks for it. `readability-and-flow:29-34` covers the same ground as an edit |
| **An argument step the reader must supply** | **Partly, by `friction`** (`:25-29`), limited because it is a depth 1 report that lists the weakest three to five joints by support, not by difficulty. `underspecified-assertions` covers ambiguity; `explanatory-reach` covers a missing mechanism but not in an article without a title trait | Only `I/revise-note.md:30,37` both looks for it and adds the bridge. The workflow does not run that file |
| **Connection between sections** | **Not covered by any gate. Partly by one pass**: `readability-and-flow:46-48,58` adds a connective when it merges paragraphs and reads the seams after a move, so it does not look for a missing link between sections nobody moved | `revise-note.md:28` names it. `articles/COLLECTION.md:12` asks for transitions, but the `## Review` list (42–52), which the collection reviewer treats as the operative test, omits them |
| **Worked example where an abstraction is hard** | **Not covered** | Checks judge examples that exist: `detail-overhang` protects them (`:45`), `articles/COLLECTION.md:45` asks what they establish. `COLLECTION.md:12` prefers a case first, but nothing reports a missing one. Edit operations may not remove examples and are not told to add them |
| **Stakes for an outside reader** | **Partly, by `opening-and-title:23-24`**, limited to the TL;DR and to the alternative the artifact denies. `cp-skill-write:63-66` and `assess-purpose:12` settle the reader and use before editing | No later step checks that the text states them |
| **Orientation at the start** (what the piece will do) | **Not covered as a preview. The neighbouring need, the main claim early, is covered** by `core-claim-obscured`, `readability-and-flow:26-28` and `opening-and-title` | For a multi-part article the claim and the route through it are different things. Nothing asks for the route |
| **Skimmability** | **Partly, by `readability-and-flow:39-43`**, limited to lists and tables. `compound-bullet` covers long bullets | Nothing checks whether headings, first sentences or emphasis carry the argument, or whether a reader may skip a section |

Two edits in scope show the gap concretely. Commit `e168235f9` added a passage before the stool case. It says what the case shows, how much attention it asks for, where it returns later and what to read if skipping. `riddle-and-suspense` could prompt the first of these. No criterion asks for the other three. Commit `50c6eabac` made the article easier to skim, which matches only the list-and-table coverage above. This map does not trace who prompted either edit; the change ledger should.

## 3. Structural limits

1. **Edit passes may add sentences but not claims, and no pass has adding orientation as its job.** "Do not add claims or remove evidence" (`P/execute-a-revision-pass.md:59`). "It does not widen the write scope, add claims" (`P/revise-an-article-or-note.md:285-286`). A sentence saying what a section will show restates the text, so it is allowed. Whether "this matters because …" is a new claim is not settled anywhere.
2. **The assessor chooses only among fixed passes.** "Choose only from them, by name" (`L/revise.py:616-617`); an unknown name fails validation (`L/revise.py:459-461`). A need that fits no pass can only become a claim question, a stop, or an item not acted on. A request to cover more is an "extension", recommended only when the purpose or brief asks for it (`P/revise-an-article-or-note.md:181-185, 214-217`). **Inference:** an assessor could file a request for motivation or an example under that kind.
3. **The passes are defined as simplification.** They "simplify one article or note whose claims are settled" (`P/README.md:3-4`). In the order of concerns, depth 3 is "terms and what a reader needs to know", but its only edit is `abstractions` (`kb/reference/README-REVIEW-SYSTEM.md:53`). So findings such as `undefined-terms`, which need an addition, have no dedicated edit at their own depth. The assessor may still attach them to another pass through `findings`.
4. **Collection findings have the same mismatch.** The runner assigns the collection review depth 2 (`L/revise.py:310-317`). The depth 2 pass is `narrow-overclaims`, which cannot fix a readability finding. By default a finding points to the pass at its depth (`P/revise-an-article-or-note.md:120-121`). The assessor can override this.
5. **Three criteria can count against orientation.** `redundant-restatement:22` reports a closing preview of the next section. `local-redundancy:22` reports a lead-in that only announces importance. `marginal-value-redundancy:23` is told to "bias this gate toward compression". Each has an exception that a careful reviewer could apply, but none names motivation or signposting as legitimate work. In the stored reviews of the 25 December article text, `redundant-restatement` passed and treated short look-back openings as transitions, so this is a risk, not an observed failure.
6. **One rule conflicts with the article contract.** `articles/COLLECTION.md:12` prefers "a concrete case before a new abstraction". `readability-and-flow:29-34` and `core-claim-obscured:14` say to state the point before the example. `general-before-specific` asks the same of sections. The assessor and pass workers are not given the contract that would show them the exception.
7. **No automated step is a fresh reading for the thread.** Catalog reviewers are fresh workers, but each asks for one named failure. `critique` attacks the claim. After edits, only criteria whose findings were addressed run again (`P/revise-an-article-or-note.md:327`), so nobody rereads the edited whole. The operator-led workshop found that such edits leave duplicated statements and orphaned referents (its README, 73–76).
8. **The fresh reading is written down only as manual procedure:**
   - `kb/reference/coordinating-agent-sessions.md:57-60`: give a fresh reader the draft without the discussion and ask, "What does each section say? Where did you have to read ahead to find out?" This is optional advice for coordinated sessions.
   - `kb/work/research-program/reader-perspective-pass.md:11-17`: read once in order and predict what question each heading raises. A workshop prompt that also edits.
   - `kb/work/conversation-as-research/develop-the-conversation-notes.md:34-41`: a fresh reader tries to use a frozen draft on a real case.
   - `kb/work/operator-led-article-clarification/README.md:44-83`: whole read, then operator-flagged passages, then a sweep.

## 4. What earlier workshops concluded

| Workshop or record | Concluded or proposed | Adopted | Open |
|---|---|---|---|
| Operator-led article clarification (Sept 2026) | Ten kinds of reader difficulty, named by what the reader is missing (95–106). "Unsignposted roles" and "verdict without its why" were the most common, and neither prose instruction checked covers them (168–173). Several fixes made passages longer. Do not supply a why the text does not state; flag it (239–242) | No file under `kb/instructions/` cites the workshop or its taxonomy | A report-only pass listing candidates by kind (181–186). Closing needs two more articles through both phases. `kb/log.md:40` says later runs do not meet that condition. Whether an agent can sweep without the operator's first phase |
| Reader-perspective pass (Dec 2026) | A revision prompt aimed at passages where each sentence makes sense "but the reader cannot tell why the author is saying this now" (7). Prefer moving a sentence to adding one (21). Remove a bridge that only announces the next sentence (36) | Not adopted; linked only from its workshop README, which calls it "a revision prompt, not a reader study" (40) | Not evaluated in that file. **The closest existing text to the operator's premise** |
| Three agents writing the research program (Dec 2026) | Agents improved an account around an example without testing whether it helped a new reader (10). The operator stopped reading at an unclear opening (8, 20) | The fresh-reader question in `coordinating-agent-sessions.md:50-70`; the riddle gate, from the same workshop (`cbaa22d7b`) | Show a fresh reader two openings before choosing (38) |
| Collection-aware full improvement pass | A theory-shaped pass imposes one central claim on artifacts with other jobs. For exposition, test "the reader's explanatory path" (`claim-instructions-and-collection-dependencies.md:205`) | The full pass it criticised is retired (ADR 135). `marginal-value-redundancy` now names articles; this map did not trace whether this workshop caused that | Routing by artifact function is an unadopted proposal (`kb/reference/proposals/artifact-function-as-a-routing-field.md`). A composite article was named as a next test case (226) |
| Order of concerns in revision | Settle choices before polishing text that depends on them | A theory note and the depth order | Two source acquisitions blocked. **Bearing here:** decide what a section is for before editing its wording |
| Higher-order check evaluation | A cheap check for "should this note be something else" missed most known cases: at best 6 of 16 positives in one run | Nothing placed in the catalog | Calibration continues on theory notes only. **Lesson for a new check:** test on known cases, hold some back, and do not tune on the test set |

Relevant theory already in the library:

- `kb/theory/position-and-proportion-set-what-a-reader-retains.md:11-19`: an early claim helps human readers identify the theme. The evidence does not establish the same effect for LLM readers. This supports orientation for articles and leaves the "agents need it too" half of the premise untested.
- `kb/theory/warranted-reader-update-is-the-objective-of-substantive-writing.md:20`: facts "impose selection work on the reader when the document does not explain their role in its governing question". This is a reason for motivation that covers notes and articles alike.
- `kb/theory/design-for-the-first-time-human-except-on-access-cost.md:10-15`: orientation cues can serve both humans and agents, as a heuristic to transfer one property at a time.
- `kb/theory/frontloading-spares-execution-context.md` concerns moving computation out of execution context. Despite the word, it does not support signposting for readers.

I searched `kb/theory/`, `kb/reference/`, `kb/notes/`, `kb/articles/`, `kb/types/` and `kb/instructions/` for "signpost", "motivation", "road map" and "worked example". No theory note turned up whose subject is telling a reader why to attend to what follows.

## 5. Candidate insertion points (proposals)

These are the mapper's proposals, ordered from least to most machinery. None has been tested.

1. **Trial a draft gate without shipping anything.** `commonplace-review NOTE --criterion-file PATH` runs an uncatalogued criterion and writes no catalog result (`I/cp-skill-review/SKILL.md:41`). Use the article before and after `e168235f9` as one known case, plus passages that need no motivation. This is how to test the wording of any item below.
2. **Add questions to the `## Review` list in `kb/articles/COLLECTION.md`.** For example: "Before a passage that asks for sustained attention, does the text say what the reader will get from it?" and "Can the reader tell why each section follows the last?" The collection review, the rewrite workflow and the writing and editing skills already read this file. State that a plain reason to read on is not a hook. Limits: articles only, and see limit 4 above on routing the finding.
3. **Add one step to `I/assess-purpose.md`.** After naming the least the artifact must establish, ask where this reader must be told why something matters, or supply a step, before they can use it. Develop and both revise assessments already apply the file, for every collection. Limit: it finds needs, and a pass must still be able to act on them.
4. **Add one move to `readability-and-flow`, with a boundary in the edit contract.** The move: say what a demanding passage is for, or how a section follows from the last, using only what the text already states. The boundary: such a sentence is not a new claim; if the reason is not in the text, report the gap. This gives items 2 and 3 a pass that can act.
5. **Name the exception in the three criteria of limit 5.** A sentence that tells the reader what to look for, or what they may skip, is doing work.
6. **Add a reader question to `cp-skill-edit`.** For article edits, name the reader and reread the changed section's neighbours. Most ordinary edits go through this skill, and it has no such step.
7. **A separate edit operation.** Any file in `P/` that declares `effort` is offered to the assessor automatically (`L/revise.py:283-296`), so this needs no code. Prefer it to item 4 if additions should be proposed for the operator's decision, since `readability-and-flow` applies its changes directly.
8. **A new catalog gate**, such as `prose/unmotivated-passage`. It would run on every default sweep of every collection, because gates cannot be limited to a collection. Add it only after item 1 shows few false alarms on theory notes.
9. **A fresh-reader report.** One worker reads the whole text once and reports, by section, what it says, why it is there and where the thread was lost. The question exists in `coordinating-agent-sessions.md:59`, and the taxonomy gives the kinds. A report criterion needs a code entry in `L/criteria.py:66-70`. It is the only item that would also catch problems created by the revision itself, if run on the edited text.

**Recommended first step:** item 1, testing the wording of item 2. If it finds the known cases, adopt items 2 and 4 together, since a finding without a pass that can act on it stays with the operator.

## Limits of this map

- It reads what the instructions say. Workers may do more or less than their instructions ask.
- "Not supplied" means not among the inputs the code passes. A worker's harness may also load `CLAUDE.md`, and a worker could open repository files.
- The stored review results consulted are from 25 December 2026, on an article text that predates the commits in scope.
