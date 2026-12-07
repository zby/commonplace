# Terminology practice comparison

This file retains three candidate changes that institutional terminology practice suggests for Commonplace vocabulary governance. All three are an agent's proposals awaiting adoption. Nothing here changes a ledger, gate or instruction.

Posed 2026-12-06. An external commenter claimed that the translation industry had already solved vocabulary governance through termbases. The operator asked for one terminology source to be ingested and read against three questions: synonyms, term status and importing external vocabulary. The source is the [Pavel Terminology Tutorial ingest](../../sources/pavel-terminology-tutorial.ingest.md), a training course from Canada's Translation Bureau. The ingest holds the source's claims and their limits; this file holds only what the workshop might do with them.

## What the source changes in the framing

Terminology practice separates two directions of work. A word-indexed record starts from one spelling and lists its meanings. A concept-indexed record starts from one defined concept and lists every term that names it.

Commonplace already has one instrument for each direction:

- The [vocabulary collision ledger](../../reference/vocabulary-collision-ledger.md) is word-indexed. It handles one spelling with several meanings.
- The [vocabulary unification ledger](../../reference/vocabulary-unification-ledger.md) is concept-indexed. It handles several terms that may name one concept.

A word-indexed ledger cannot detect synonyms, because two different spellings never appear in the same record. Synonym detection therefore belongs to the unification side. The [vocabulary-reconciliation gate draft](./vocabulary-reconciliation.md) already says this: it retains unification candidates only incidentally and defers systematic coverage to "a separate comparative pass over a bounded, related set". The course describes that pass as routine work. It bounds a subject area, defines the concepts in it by their characteristics, and attaches every observed term to its concept.

## Candidate 1: name the unification ledger's outcomes

The course sorts terms that appear to share a concept into three classes:

| Class | Meaning | Unification ledger outcome |
|---|---|---|
| True synonym | Same concept, interchangeable everywhere | Adopt the common account; keep one term |
| Quasi-synonym | Same concept, but each term fits only some situations | Adopt the common account; record when each term is used |
| Pseudo-synonym | Related but different concepts | Reject the candidate; record the distinction |

The ledger's maintenance section describes adopting and rejecting a candidate without naming the middle case. Naming all three would give each resolved candidate a recorded outcome.

Test: resolve the ledger's one pending record, addressability and block-and-interface decomposition, and check whether one of the three classes fits without strain. One record is a weak test.

## Candidate 2: status plus usage condition, for one concept with several terms

The operator's question was whether an "admitted" middle status would simplify the collision ledger's writing decisions. The source suggests it would not, for two reasons.

- Statuses such as preferred, admitted and deprecated rank the several terms of one concept. A collision record distinguishes the several meanings of one spelling. The status has nothing to attach to there.
- In the course, a tolerated variant is a quasi-synonym, and it always carries a note saying in which situation it is used. A bare status would restate the ambiguity under a new label.

A narrower version may still be useful. Some existing records do cover one concept with several terms. The [deliberative](../../reference/vocabulary-collisions/deliberative.md) record states that "deliberative learning" is the retired name for selection-based learning. In terminology practice that is a deprecated term on the concept's own record, not a collision. The `AGENTS.md` vocabulary table makes similar statements in prose, such as the note that bare "refinement" is ordinary English.

Test: recast the retired-name part of the `deliberative` record as a status and usage condition attached to the selection-based learning definition. Check whether the remaining collision record becomes shorter and whether a writer could still find the decision. The test fails if the decision becomes harder to find from the spelling.

The term "admitted" comes from ISO terminology standards, which this workshop has not read. The course itself uses open usage labels and an obligatory, acceptable and forbidden triad.

## Candidate 3: a separate procedure for importing external vocabulary

The workshop README asks how a KB imports vocabulary, and the gate draft forbids acquiring external sources. Neither covers adopting an external concept system. Today an external meaning enters one spelling at a time, as a gloss in a collision record.

The course's method for comparing two concept systems is:

1. Analyse each system's concepts separately, on its own terms.
2. Match concepts by shared defining characteristics, never by a shared label.
3. Record a partial match as partial.
4. Mark a term coined to fill a gap as a proposal.

This would be a new procedure beside the collision gate, not an extension of it. The ingest instructions already ask informally for step 2 in their terminology clause.

Test: none is available until a consuming KB or this one imports an external vocabulary as a set. Under YAGNI this candidate stays recorded and unbuilt.

## Limits

- The course is institutional instruction. It reports no tests and compares no rival methods, so each candidate rests on analogy.
- Its main cost is matching terms across languages and many human writers. Commonplace's main cost is one spelling misread when notes load together in one language. Synonymy may matter less here than the course's emphasis suggests.
- The course's committees, ballots and periodic reviews assume many stakeholders. Only its record structure is considered here.
- The ingest read the chapters on tools, exercises and standardization bodies and the glossary by heading only. The import method in candidate 3 is assembled from several sections, because the course gives harmonization about one page.
- The ingest retains no source quotes yet. Ground a claim with `cp-skill-ground` before a library artifact relies on it.

## Not taken up

The course's rules for writing definitions could inform the [definition type](../../types/definition.md). They are outside the three questions. The ingest lists them.
