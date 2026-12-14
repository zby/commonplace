---
description: "Dessalles explains why one conversational topic can make the next more tellable, offering a contrast between surprise in context and warranted change in what a KB reader believes."
source: https://www.dessalles.fr/papers/Dessalles_16122001.pdf
captured: "2026-12-14"
capture: pdftotext
capture_scope: full-source
genre: scientific-paper
snapshot_sha256: d50215ea768d31dbd5889f3b37a6cafff4ef9735edbdba2c7602cc448a93a47d
ingested: "2026-12-14"
type: types/ingest-report.md
domains: [conversational topic shifts, Simplicity Theory, narrative tellability]
---

# Ingest: Conversational topic connectedness predicted by Simplicity Theory

## Classification

A 2017 Cognitive Science Society conference paper that proposes a formal account and illustrates it with coded excerpts from spontaneous conversation.
Author: Jean-Louis Dessalles, a researcher at LTCI, Telecom ParisTech, Université Paris-Saclay, and the author of earlier work on Simplicity Theory and argument generation.

## Summary

Dessalles asks why people seldom change topics abruptly. He distinguishes stories about unexpected events from argumentative discussions about incompatible beliefs or desires. Simplicity Theory defines unexpectedness as the gap between the complexity of what would have to happen to produce an event and the length of its shortest description. If the preceding topic makes parts of that description available at no cost and leaves the event's causal complexity unchanged, the same event can become more unexpected and thus more worth telling. The paper illustrates this account with story and argumentation rounds. Under its coding of 113 usable excerpts sampled from family gatherings, only four entries had no coded link. Those counts describe the pattern; they do not test whether descriptive savings caused it.

## Contribution assessment (our opinion)

The paper makes a longstanding question about conversational coherence more testable: holding the candidate event fixed, a precursor that supplies reusable descriptive elements should make it more tellable. The apparent advance over Hobbs's transition patterns is an explanation for why those patterns might arise, not the discovery of the patterns themselves. The corpus illustrates what needs explaining but does not independently measure the proposed savings or discriminate them from social convention. The paper's likely contribution is therefore a testable conjecture rather than an established explanation.

## Quotes

> Topic connectedness offers an opportunity for conversational narrators to save on the description side under the following hypothesis: Hypothesis: Elements of the previous context are available for free for further descriptions.
> --- `kb/sources/.snapshots/dessalles-conversational-topic-connectedness.md` @ `sha256:d50215ea768d31dbd5889f3b37a6cafff4ef9735edbdba2c7602cc448a93a47d` — Topic connectedness explained

> For instance, if T–1 represents the preceding context and if f and c1 are part of it, then C(f|T–1) = 0 and C(c1|f, T–1) = 0. They disappear from (3). Since T–1 has no reason to have a causal effect on s, Cw(s|T–1) = Cw(s), and (2) becomes: U(s | T–1) = Cw(s) – C(s | f, c1, T–1).
> --- `kb/sources/.snapshots/dessalles-conversational-topic-connectedness.md` @ `sha256:d50215ea768d31dbd5889f3b37a6cafff4ef9735edbdba2c7602cc448a93a47d` — Topic connectedness explained, equation (4)

## Connections Found

The paper is a contrast for [Warranted reader update is the objective of substantive writing](../theory/warranted-reader-update-is-the-objective-of-substantive-writing.md). Dessalles's unexpectedness is the gap between causal and descriptive complexity, not a measure of how much a reader can reasonably change their mind. A preceding topic can make a surprising claim easier to introduce without supplying any reason to believe it. The comparison separates what makes a contribution easy to introduce from what makes it worth retaining in a knowledge base.

## Extractable Value

1. **A testable conjecture about sequencing** — The paper proposes that a preceding topic can make the same event more tellable by making parts of its description cheaper, provided the event's causal complexity stays fixed. A KB writing comparison could hold the claim and evidence fixed while varying whether the preceding passage introduces the terms needed to state it. Ease of following the transition and strength of warrant would be separate outcomes. [experiment]

## Limitations (our opinion)

The observed comparison is between link categories under the paper's coding of narratives, problems, solutions, and signals of immediate events. It does not compare the same candidate topic after different precursors, vary the coding scheme, or estimate causal and descriptive complexity independently. In particular, the assumption that prior elements cost nothing and change only the description is not tested. With mostly the same participants across family gatherings and 18 sampled excerpts excluded as unintelligible, the reported counts cannot establish how common the pattern is in other settings. They also cannot establish that social expectations play little role, or that the proposed mechanism applies to KB writing or agent navigation.

## Recommended Next Action

File this as a source-only contrast for [Warranted reader update is the objective of substantive writing](../theory/warranted-reader-update-is-the-objective-of-substantive-writing.md).
