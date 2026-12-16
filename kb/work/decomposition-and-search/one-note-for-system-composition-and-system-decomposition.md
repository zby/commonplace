---
description: "Proposal: name the arrangement and its use as an account of a particular whole separately. Tests the distinction on sorters, learners, lookup, review and links."
type: types/note.md
---

# One note for system composition and system decomposition

**Pre-review recommendation for the paired definition:** keep the [existing definition](../../theory/definitions/system-decomposition.md), including its title and path. Put both names in the description, opening and vocabulary table. Ask two questions about the same arrangement: *What follows if we connect these parts this way?* And *is this how the given whole works?* Only the second question requires evidence tying the arrangement to that whole. The linked definition now carries the reviewed wording; the draft below records the proposal tested here.

## Proposed opening

> A **system composition** is an arrangement of components specified by their rules of behavior under stated conditions and their **coupling**: what each takes from the others and how that is determined. A **system decomposition** describes a given whole in terms of such an arrangement. More than one composition may account for the same behavior.
>
> To **compose** is to specify or build the arrangement. To **decompose** is to give such an account of a whole. A designer can supply both. Showing what follows from a design does not show that an implementation follows it.
>
> An **atom** is a component whose rule the account takes as given. The whole can be one atom with no internal coupling described. One level of components suffices. The analysis is **recursive** when repeated inside a component.

Use these paragraphs **instead of** the first two, not as a second introduction. Suggested description: “System composition specifies component rules and coupling. System decomposition uses such an arrangement to describe a given whole; the fit needs evidence.” Keep the cost section and `Grade` heading. The pair names an arrangement and its attribution, not two structures to maintain. Discovery and construction are activities, not requirements on how the account originated.

## Tests of the distinction

**Sorting.** Connect stages that each return a permutation of their input, passing each output unchanged to the next. The pipeline preserves all records. It need not preserve the order of equal keys. Conversely, even knowing that every final output is a permutation does not establish that design. One stage could withhold a record in a side buffer and another put it back. Check the actual data paths, including shared state, and establish each stage’s guarantee on the inputs it can receive. A trace can expose a bypass; one clean trace cannot exclude all bypasses. Tie order needs separate evidence, such as a stability guarantee at every stage. Keep the forward example in the definition and add only the side-buffer counterexample.

**Learner.** Stipulate that a generator sends a candidate to a checker and the installer installs that candidate only on approval, keeping the incumbent otherwise. Then rejection blocks that installation by design. A program that calculates the successor directly could produce the same sequence of installed states. To attribute the proposed arrangement to the program, trace the candidate and verdict to the write, check other write paths, and test whether changing only the verdict changes installation for a distinct candidate. This tests that path, not every execution. A function named `check` or an unused verdict does not suffice. The example leaves the classification of learning methods open.

**Designing a missing part.** Hold the generator and wiring fixed. Require that no malformed candidate be installed. If the checker sees only a length shared by valid and malformed candidates, it can reject both. If it must also accept the valid one, no checker of that length alone can meet both requirements. Change what reaches the checker. This is neither predicting a given composition nor recovering an existing one.

**Proofs and feedback.** A proof step takes earlier conclusions as premises. Showing that the steps would establish a theorem does not show that a supplied proof uses them. In a feedback pair, each register can copy the other’s previous value on the next tick. Coupling need not be a one-way chain. Keep [Ashby](../../sources/ashby-introduction-to-cybernetics-1956.ingest.md) for machine coupling, not as authority for the names, the proof analogy or this distinction.

**What gets graded?** State the target. An account can be exact for the specified abstract machine yet unverified for the deployed one. An exact account holds on its stated domain; an idealized one needs warranted bounds on the effects of its exceptions for the use in question. Lack of verification earns neither grade. Do not grade an instruction to build something as evidence that it exists.

**What stays separate?** [Decomposition-based answerability](../../theory/definitions/decomposition-based-answerability.md) still charges the inspector for finding, checking and using what is not already established. A supplied design may save discovery without saving verification or making the inference affordable. [Addressable theory](../../theory/definitions/addressable-theory.md) still requires identifiable commitments, not knowledge of their joint effects. A history of edits describes production, not necessarily present coupling. A change of coordinates specifies neither new component rules nor how to connect them. For example, two calls can produce the same outputs whether they share weights or use identical copies. Updating one copy need not affect the other call.

## How to use one target

Proposed replacement for the existing row in `AGENTS.md`:

```markdown
| System composition, system decomposition, atom | [System decomposition](./kb/theory/definitions/system-decomposition.md) |
```

First mentions from a note directly under `kb/theory/` (literal Markdown for use **after** adoption):

```markdown
Our [system composition](./definitions/system-decomposition.md) specifies how the parts work together: the checker receives each proposal and the installer writes only approved proposals.

Our [system decomposition](./definitions/system-decomposition.md) accounts for the running service by identifying which check controls each write.

The [system composition](./definitions/system-decomposition.md) specifies how the stages pass records. To justify that [system decomposition](./definitions/system-decomposition.md) of the deployed sorter, rule out a side channel.
```

Where the [source collection](../../theory/COLLECTION.md) permits [`defined-in`](../../reference/link-vocabulary.md), one entry under `Relevant Notes:` can name the exact dependency. For a single term, keep only its phrase in the context. A footer is not the first-mention gloss.

```markdown
- [System decomposition](./definitions/system-decomposition.md) — defined-in: system composition specifies the wiring and local rules; system decomposition attributes them to a whole
```

For review, ask separately: **Does the claimed result follow from the stated rules and coupling? What establishes that this whole uses them?** The first question can have a positive answer while the second remains open. Conversely, an established wiring diagram can still omit the rule needed to infer tie order. Apply [explication quality](../../instructions/review-gates/semantic/explication-quality.md) to each term and [undefined terms](../../instructions/review-gates/accessibility/undefined-terms.md) to each first use. Neither check is satisfied merely because both links resolve.

## Strongest objection: one target hides which meaning a reader needs

A reader looking only at titles will miss composition. A backlink to the shared file cannot identify which term a consumer depends on. A joint title and matching `system-composition-and-system-decomposition.md` would improve title browsing, but would move existing references and require checking the prior redirect. Neither individual stem would then resolve to the pair. Two linked definitions would give independent lookup and backlinks, at the cost of a second lookup or duplicated rules. Split only if readers need independent targets often enough to justify that cost, or if the terms acquire independent boundaries.

Use the vocabulary table to find the file. To find consumers of one meaning, search the full compound and inspect the shared backlinks for paraphrases, old labels and uses of *atom*. Change `composition` to `decomposition` in the first query for the other direction.

```sh
rg -inU '\bsystem\s+compositions?\b' kb AGENTS.md
rg -n 'system-decomposition\.md' kb AGENTS.md
```

Before this proposal, `rg -iUl -g '*.md' -g '!kb/work/**' -g '!kb/workflow-state/**' '\bsystem\s+compositions?\b' kb` found 0 files; the parallel query for system decomposition found 15. With the same scope and `\bWORDs?\b`, composition occurred in 475 files, decomposition 677, atom 64 and coupling 111. These are working-tree file counts, not semantic classifications. Sampled uses include context concatenation, task splitting and implicit dependencies. Keep bare *composition* and *decomposition* ordinary unless clearly abbreviating the compounds. Keep the existing local senses of *atom* and *coupling*. I found no competing use of the new compound. Repeat the check at adoption; search cannot recover every implicit use.

## What the tools actually assume

- **Authorship.** The [type template](../../types/definition.md) uses a singular term. The [schema](../../types/definition.schema.yaml) inherits the note schema and constrains metadata, not the number of terms. [Single-loop and double-loop learning](../../theory/definitions/single-loop-and-double-loop-learning.md) gives two peers one entry, though they classify alternatives rather than describe the same arrangement from two directions. [Collection](../../reference/definitions/collection.md) gives *text contract* its own section. *Atom* is defined inline under system decomposition. All are reachable from the table; the last two are weaker precedents for equal visibility.
- **Lookup.** `commonplace-validate` accepted `system-decomposition`, `collection` and `single-loop-and-double-loop-learning`. It found no note for `system-composition`, `atom`, `text-contract`, `single-loop` or `system-decomposition#grade`. `double-loop` succeeded but resolved to the [collision record](../../reference/vocabulary-collisions/double-loop.md). `src/commonplace/lib/project_paths.py::resolve_note` matches paths, filenames and stems, not vocabulary aliases. Use the registered path rather than inventing an alias.
- **Titles.** In-memory validation of the incumbent with a joint H1 passed at both filenames. But [authoring](../../instructions/cp-skill-write/SKILL.md) derives filenames from titles and `src/commonplace/lib/review_workflows/edits.py::title_relocation` proposed the joint filename for that H1 change. Keep the incumbent H1 rather than deliberately diverging.
- **Links.** I tested a theory note in memory with two different inline labels and one `defined-in` footer entry targeting the same file. `validation` in that same module passed the plain path, `#grade` and even `#no-such-heading`. `src/commonplace/lib/validation.py` checks the local path and footer destination, not the heading or semantic fit. Use the plain path in both slots. A passed validation is not evidence that a fragment works. No automated semantic review or published-site navigation test was run.

## Change map if approved

**Necessary:** edit the existing definition’s description, opening and sorting example; make clear in Grade that evidence concerns the account of the named target. Keep the current inspection budget, proof and feedback cases. Update the one vocabulary row. Validate the definition and check the two dependent definitions against the examples. No change to either dependent’s membership criteria, schema, gate, link rules or tooling is indicated.

**Optional:** give the contrast a visible subheading if readers miss it. Reconsider joint titling if title-only discovery proves important. Do not recast historical uses, decide the learner taxonomy, or change the concurrent mathematical draft. This response to the handoff does not authorize publication.
