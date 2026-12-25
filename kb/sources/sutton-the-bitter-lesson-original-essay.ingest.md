---
description: "Sutton argues that scalable search and learning outlast hand-built domain knowledge; this is the primary anchor for three KB interpretations."
source: http://www.incompleteideas.net/IncIdeas/BitterLesson.html
captured: "2026-07-29"
capture: fetch
genre: conceptual-essay
snapshot_sha256: 9d7a5590d0a9f3061392807fd9591eee4e7489d1abe7fb78d8d7d19d26323e6d
ingested: "2026-08-24"
type: types/ingest-report.md
tags: [learning-theory]
domains: [artificial-intelligence, scaling, learning-theory]
---

# Ingest: The Bitter Lesson

## Classification

This is a conceptual essay that generalizes a historical pattern across chess, Go, speech recognition, and computer vision into advice about AI research methods. Author: Richard S. Sutton; the snapshot identifies him as the essay's author but supplies no further credential context.

## Summary

Sutton argues that AI methods built around general search and learning eventually outperform approaches that encode researchers' domain knowledge because increasing computation continues to improve the former while the latter plateau and can obstruct scaling. His historical examples motivate a design preference for meta-methods that discover useful structure over systems that directly contain human discoveries. Read the essay for its original argumentative boundary and examples, but use the KB's interpretation notes for claims about representational form, warranted structure, or reflective machinery that the essay itself does not establish.

## Quotes

> methods that continue to scale with increased computation
> --- `kb/sources/.snapshots/sutton-the-bitter-lesson-original-essay.md` @ `sha256:9d7a5590d0a9f3061392807fd9591eee4e7489d1abe7fb78d8d7d19d26323e6d` — Penultimate paragraph, beginning “One thing that should be learned”, description of general purpose methods.

> The two methods that seem to scale arbitrarily in this way are search and learning.
> --- `kb/sources/.snapshots/sutton-the-bitter-lesson-original-essay.md` @ `sha256:9d7a5590d0a9f3061392807fd9591eee4e7489d1abe7fb78d8d7d19d26323e6d` — Penultimate paragraph, final sentence; “this way” refers to continuing to scale with increased computation.

> Seeking an improvement that makes a difference in the shorter term, researchers seek to leverage their human knowledge of the domain, but the only thing that matters in the long run is the leveraging of computation. These two need not run counter to each other, but in practice they tend to. Time spent on one is time not spent on the other. There are psychological commitments to investment in one approach or the other.
> --- `kb/sources/.snapshots/sutton-the-bitter-lesson-original-essay.md` @ `sha256:9d7a5590d0a9f3061392807fd9591eee4e7489d1abe7fb78d8d7d19d26323e6d` — Opening paragraph, beginning “The biggest lesson”.

> breakthrough progress eventually arrives by an opposing approach based on scaling computation by search and learning.
> --- `kb/sources/.snapshots/sutton-the-bitter-lesson-original-essay.md` @ `sha256:9d7a5590d0a9f3061392807fd9591eee4e7489d1abe7fb78d8d7d19d26323e6d` — Paragraph beginning “This is a big lesson”, item 4 of the historical observations; item 1 is that researchers “have often tried to build knowledge into their agents”.

## Connections Found

The essay is the primary-source anchor for [The bitter lesson selects production methods, not representational forms](../theory/the-bitter-lesson-selects-production-methods-not-representational.md): Sutton contrasts hand-built domain knowledge with computation-intensive search and learning, not symbolic with learned representational form. It also supplies the historical phenomenon that [Unsupported proxy scope may explain a structured method's loss under scaling](../theory/bitter-lesson-selects-against-unearned-reach-not-against-structure.md) takes as its starting point, while the unsupported-scope diagnosis remains that note's own case-level conjecture rather than anything Sutton argues. Sutton's closing distinction between discoveries and discovering meta-methods is direct evidence for [Machinery persists by warrant, not position, in a reflective loop](../theory/machinery-persists-by-warrant-not-position-in-a-reflective-loop.md). Compared with the [Wikipedia Bitter Lesson ingest](wikipedia-bitter-lesson.ingest.md), this source owns the argument itself; Wikipedia is useful for reception and secondary context.

## Extractable Value

1. **Primary wording for the production-method boundary** -- The essay grounds the contrast between hand-built domain knowledge and scalable search or learning without supporting the stronger claim that one representational form must replace another. [quick-win]
2. **A historical pattern for scrutinizing fixed knowledge** -- The cross-domain examples support asking whether manually encoded structure keeps earning its place as compute grows, while leaving the KB's unsupported-scope diagnosis visibly a case-level conjecture. [just-a-reference]
3. **The discoveries-versus-meta-methods distinction** -- Sutton's closing prescription gives the reflective-machinery note a direct source basis for retaining discovery procedures without exempting their outputs from review. [quick-win]
4. **A primary/secondary source split** -- Keeping this original essay separate from the Wikipedia ingest lets readers use the former for Sutton's claims and the latter for reception and attribution context. [just-a-reference]

## Limitations (our opinion)

The essay argues from a small set of selected success stories rather than a systematic comparison, so the examples may reflect hindsight and selection bias. It does not define a test for separating harmful hand-built knowledge from warranted structure, quantify when short-term gains repay long-term scaling costs, or test whether search and learning scale arbitrarily. It also does not establish representational-form orthogonality or the KB's unsupported-scope diagnosis; treating those interpretations as Sutton's own conclusions would overstate the source.

## Recommended Next Action

Update [The bitter lesson selects production methods, not representational forms](../theory/the-bitter-lesson-selects-production-methods-not-representational.md) to cite this ingest as its primary evidence for Sutton's original contrast.
