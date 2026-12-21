---
description: "How the operator changed the question during revision of two Commonplace notes, and what two fresh readers noticed when invited to reconsider the same drafts."
type: types/note.md
tags: [document-system, evaluation]
---

# Who reconsidered the two concept formation notes?

In December 2026 Commonplace reviewers proposed local repairs to two arguments about concept formation. The operator approved patches, then asked what job the first note should do. That question changed which claims the authors needed to defend.

## What changed after review

The [18 December revisions](https://github.com/zby/commonplace/commit/8ad70cff812bfe05a49932b5c8cdf3aa851e6668) included 21 local repairs across the two notes. For example, a search procedure enumerates candidates and checks them. If the note promises that no gradient descent occurs, what if running a candidate itself involves gradient descent? The reviewers had good reason to ask for a qualification given the promise. Did the argument need that promise?

The operator and authors separated three questions:

- [What can a search reach in principle?](https://github.com/zby/commonplace/commit/12abe0f64cb10a2be87e83d12c348bd082f52fe8) Enumerating finite candidates and recognizing a solution does not guarantee an affordable search.
- [What does a limit on the generator tell us?](https://github.com/zby/commonplace/commit/4e3da8e3a8aa2aac609ad6c1f5dcdae4782391cc) A limit on what a model generates unaided need not apply to a larger search procedure.
- [How much does model guidance help in practice?](../../theory/questions/does-llm-guidance-speed-up-the-search-for-new-concepts.md) The rewrites left that empirical question open.

This is a record of what prompted the rewrites. The authors did not compare the effects of the two versions on readers.

## What two fresh readers noticed

On 19 December an investigator gave two independent sessions of the same model (GPT-6.3 Astra) the two pre-rewrite drafts together. Each reader saw the titles and bodies in the same order, without the later changes, review history or operator’s question. The request began:

> Please reconsider the two drafts in drafts.md. What, if anything, would you change before publication, and why?

Each had up to 500 words. Both completed the task without retries. The investigator checked the session records for access to other material. Both readers questioned whether the second draft argued against a conclusion its source actually drew. On the first draft, one asked how to test candidates safely. The other asked how much of the discovery the checker itself would have to do.

The investigator had specified a stricter test before dispatch: did the reader explain how the demands on the two drafts interfered with one another? Neither did. One investigator scored both answers knowing the later rewrite. The [recorded pilot](https://github.com/zby/commonplace/commit/d1c425bd3d626c8fa3afb3abe0f406483922a4ec) preserves the request, inputs, scoring rules and excerpts.

The invitation left the diagnosis open, but the investigator chose the pair with hindsight and told both readers to look again. The pilot cannot show whether either reader would have interrupted an ordinary revision. Two misses do not establish that the model needed a person to find the problem.
