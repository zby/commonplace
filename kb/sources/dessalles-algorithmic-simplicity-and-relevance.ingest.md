---
description: "Dessalles models conversational relevance as a gap between generation and description complexity, a contrast for Commonplace's warranted reader update."
source: https://www.dessalles.fr/papers/Dessalles_11061001.pdf
captured: "2026-12-14"
capture: pdftotext
capture_scope: partial-source
genre: scientific-paper
snapshot_sha256: 12f5ca07c41964a404422b0333d673b86735491b98b3cbcca4c45962d0a90eb0
ingested: "2026-12-14"
type: types/ingest-report.md
domains: [simplicity-theory, conversational-relevance, algorithmic-complexity, unexpectedness]
---

# Ingest: Algorithmic Simplicity and Relevance

## Classification

This 2013 theoretical paper in an edited volume on algorithmic probability proposes formal criteria and works through conversational examples rather than reporting a controlled evaluation. Author: Jean-Louis Dessalles, affiliated with Telecom ParisTech and author of earlier work on the same model of interestingness.

## Summary

Dessalles proposes that a situation is worth reporting when it is harder to generate under the observer's causal expectations than it is for that observer to describe. The difference between the shortest generation program and the shortest available description is *unexpectedness*. A patterned lottery draw can be as hard to generate as any other draw yet easier to describe, while a white-noise outcome is both hard to generate and hard to describe under the paper's model. First-order relevance is a positive gap for a situation or a feature. Second-order relevance is a reduction in a previously surprising situation's gap given new information, as when an explanation makes the situation easier to account for. Analyses of a chance encounter and a dispute about rally eligibility illustrate the proposal; the paper leaves the role of emotion and the detailed specification of both machines open.

## Contribution assessment (our opinion)

Predicting what speakers select and why a reply fits is a substantive problem for theories of conversation. The paper's likely contribution is to extend its earlier account of interestingness into explicit criteria for details worth reporting and replies that make a surprising event less so. The contrast with unpredictability alone yields a testable distinction between recognizable coincidence and noise, and the paper specifies computations that Sperber and Wilson's broader account leaves open. The examples show how to derive predictions, not that those predictions beat a rival. The lack of independently specified machines limits that comparison at its core, though the distinction itself gives later tests a clear target.

## Quotes

> Relevant situations are thus simpler to describe than to generate.
> --- `kb/sources/.snapshots/dessalles-algorithmic-simplicity-and-relevance.md` @ `sha256:12f5ca07c41964a404422b0333d673b86735491b98b3cbcca4c45962d0a90eb0` — following equation (2)

> The description complexity C(s) of a situation s is the length of the shortest description of s that the observer may achieve. This notion coincides with Kolmogorov complexity, but the choice of the machine is not free. The description machine is bound to be the observer, with her previous knowledge and computing abilities. Generation complexity Cw(s) measures expectations about s, in complexity terms. It is defined as the length of the minimal program that must be given to the “world” for it to generate s. Again, this corresponds to the standard definition of Kolmogorov complexity, except that the machine is bound to function according to what the observer knows about the world’s constraints (note that the “world” has no objective character here). In particular, s is supposed to be generated according to some causal process. This constraint affects Cw(s), which may therefore depart from C(s).
> --- `kb/sources/.snapshots/dessalles-algorithmic-simplicity-and-relevance.md` @ `sha256:12f5ca07c41964a404422b0333d673b86735491b98b3cbcca4c45962d0a90eb0` — Section 3, Simplicity Theory

> The central notion of ST is unexpectedness U(s). It is defined as: U(s) = Cw(s) – C(s) (1) In a Lottery game, all draws are supposed to have the same generation complexity Cw(s)  6×log(49) (supposing that 6 numbers are drawn between 1 and 49). When a remarkable combination such as 1–2–3–4–5–6 comes out, description complexity C(s) is much smaller, and U(s) reaches significant value.
> --- `kb/sources/.snapshots/dessalles-algorithmic-simplicity-and-relevance.md` @ `sha256:12f5ca07c41964a404422b0333d673b86735491b98b3cbcca4c45962d0a90eb0` — Section 3, equation (1)

> Relevance cannot be equated with failure to anticipate [16]: white noise is ‘boring’, although it impossible to predict and is thus always ‘surprising’, even for an optimal learner. Our definition of unexpectedness, given by (1), correctly declares white noise uninteresting, as its value s at a given time is hard to describe but also equally hard to generate (since a white noise amounts to a uniform lottery), and therefore U(s) = 0.
> --- `kb/sources/.snapshots/dessalles-algorithmic-simplicity-and-relevance.md` @ `sha256:12f5ca07c41964a404422b0333d673b86735491b98b3cbcca4c45962d0a90eb0` — Section 4.1, First-order Relevance

> An admissible reaction to relevant topics consists in attempting to diminish their unexpectedness. The following definition concerns a piece of information t that may alter unexpectedness. if U(s | t) < U(s), then t is 2-relevant w.r.t. s In the previous example, t may be the fact that Ryan lost faith. More generally, any move that diminishes U(s) is 2-relevant w.r.t. s. This definition covers not only the phenomenon of trivialization [7] (“The same happened to me…”), but also any attempt to diminish Cw(s) by simplifying the generation scenario (i.e. by providing an explanation).
> --- `kb/sources/.snapshots/dessalles-algorithmic-simplicity-and-relevance.md` @ `sha256:12f5ca07c41964a404422b0333d673b86735491b98b3cbcca4c45962d0a90eb0` — Section 4.2, Second-order relevance

## Connections Found

This paper is a contrast for [Warranted reader update is the objective of substantive writing](../theory/warranted-reader-update-is-the-objective-of-substantive-writing.md). Dessalles offers a reason a recognizable surprise might be worth telling. The Commonplace note instead asks what a reader can reasonably come to understand, believe, infer, or do. A positive gap neither supplies warrant nor establishes that a detail serves the reader's question. The paper also gives [Information value is observer-relative](../theory/information-value-is-observer-relative.md) a narrower comparator: the same event can be more or less unexpected as the observer's descriptions or causal expectations change, without saying whether the information has value for that observer's goals.

## Extractable Value

1. **Separate what makes a detail worth noticing from what makes it worth retaining.** The two-complexity account explains why mere improbability need not make a detail interesting: it must also have a description the observer can readily use. That is a candidate explanation of salience, not a KB selection rule. [quick-win]
2. **Distinguish a surprising claim from an explanation that answers it.** A reply can matter because it makes an already-noticed fact easier to explain, not because it adds a fresh surprise. This is a useful contrast when reviewing a draft: a warranted explanation may be the contribution even if it leaves the reader less surprised. [quick-win]

## Limitations (our opinion)

The encounter and rally examples are interpretations, not held-out tests. The author chooses descriptions and causal assumptions with the exchange already in view. Unless those choices are set independently, a different assumption about what the listener knows or expects can change the predicted ranking. The retained paper does not show that the gap predicts judgments better than a model based on cognitive effect and processing cost, or that web search rank measures the descriptions a given speaker can use. The paper acknowledges that unexpectedness alone cannot explain why events with different emotional stakes receive different attention. None of these examples tests how a KB reader judges warrant or what an agent should retrieve. The capture retains PDF text and captions but not graphics, so it cannot establish visual details beyond the author's descriptions and captions.

## Recommended Next Action

Review [Warranted reader update is the objective of substantive writing](../theory/warranted-reader-update-is-the-objective-of-substantive-writing.md) for whether it should distinguish what draws a reader's attention from what warrants a change in their understanding.
