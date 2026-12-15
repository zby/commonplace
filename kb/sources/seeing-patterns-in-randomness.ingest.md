---
description: "Models unexpected structure as a cue to question an assumed cause and tests a fixed compression heuristic in human lottery judgments, not in later explanation or learning."
source: https://mural.maynoothuniversity.ie/id/eprint/13585/1/PM_seeing.pdf
captured: "2026-12-15"
capture: pdftotext
capture_scope: partial-source
doi: "10.1111/tops.12345"
genre: scientific-paper
snapshot_sha256: b89f41eb87419b69a0db05e53d6cf87c0689c3af3f143b214f6f37ffe5f8a99a
ingested: "2026-12-15"
occasion: "How might a learner recognize opportunities to improve its understanding before it knows the explanation?"
type: types/ingest-report.md
domains: [randomness deficiency, algorithmic information theory, surprise detection, lottery judgments]
tags: [discovery, learning-theory]
learning_claims: true
---

# Ingest: Seeing Patterns in Randomness: A Computational Model of Surprise

## Classification

This [2019 *Topics in Cognitive Science* article](https://mural.maynoothuniversity.ie/id/eprint/13585/1/PM_seeing.pdf) gives a formal account of surprise and reports a human ranking experiment with a stated procedure and statistical tests.
Author: Phil Maguire, Philippe Moser, Rebecca Maguire, and Mark T. Keane, affiliated with computer science and psychology departments at Maynooth University and University College Dublin.

## Summary

Maguire and colleagues propose that surprise can flag an inadequate account of how an observation arose before the observer has a rival explanation. They call the gap between the encoding cost assigned by the current probability model and the shortest description given that model *randomness deficiency*. Equally probable lottery outcomes can therefore differ in surprise. In two five-way ranking tasks, 130 undergraduates picked the genuine quickpick first 64% and 66% of the time, versus 20% for blind guessing. In each set, the genuine ticket had the longest code under a fixed heuristic that encoded gaps between sorted numbers, and the four distractors were selected from shorter code-length bands. Rankings tended to favor longer codes in that setup. The study measured source judgments, not whether surprise led to a better explanation.

## Contribution assessment (our opinion)

The paper makes a useful distinction: noticing that an account may fail is a different problem from measuring how far beliefs move among specified rivals. Its formalization has a testable consequence that raw outcome probability lacks: equally probable outcomes can elicit different judgments. The lottery task supports sensitivity to structure under its chosen coding and stimulus design, but it does not distinguish the proposed computation from simpler judgments about clustering or familiar number patterns. That narrows the empirical contribution without undoing the conceptual distinction. The paper relates its account to earlier algorithmic and explanation-based work; its evident contribution is to formulate the distinction as randomness deficiency and give it a behavioral test, not to establish priority for the underlying idea.

## Quotes

> In sum, given a black box with probability distribution PrB, we propose that the surprisingness of string x is expressed by the randomness deficiency of x, that is, the difference between the length of the probability based encoding of x and the length of the shortest description of x on the universal computer given PrB.
> --- `kb/sources/.snapshots/seeing-patterns-in-randomness.md` @ `sha256:b89f41eb87419b69a0db05e53d6cf87c0689c3af3f143b214f6f37ffe5f8a99a`

> While probability theory assumes that all lottery sequences are equally likely, people realize that there is an element of uncertainty involved in how those sequences have been generated.
> --- `kb/sources/.snapshots/seeing-patterns-in-randomness.md` @ `sha256:b89f41eb87419b69a0db05e53d6cf87c0689c3af3f143b214f6f37ffe5f8a99a`

> Our model demonstrates how an event can be perceived as anomalous even in the absence of any salient hypotheses (e.g., repeated numbers in the Bulgarian lottery). Because randomness deficiency acts as a context-neutral indicator of suboptimal representation, it provides a valuable heuristic for homing in on potentially informative stimuli.
> --- `kb/sources/.snapshots/seeing-patterns-in-randomness.md` @ `sha256:b89f41eb87419b69a0db05e53d6cf87c0689c3af3f143b214f6f37ffe5f8a99a`

> In sum, people’s attention naturally gravitates toward subject matter which offers the potential for the identification of unexpected patterns, setting up a close link between surprise, randomness deficiency, curiosity, and interestingness. Schmidhuber (2009), for instance, argues that the experience of randomness deficiency, with subsequent resolution through representational updating (i.e., data compression), is what makes subjects interesting, films entertaining, and jokes funny.
> --- `kb/sources/.snapshots/seeing-patterns-in-randomness.md` @ `sha256:b89f41eb87419b69a0db05e53d6cf87c0689c3af3f143b214f6f37ffe5f8a99a`

> Schmidhuber (2009) argues that the creativity of painters, dancers, musicians, pure mathematicians, and physicists can all be viewed as the by-product of a human drive toward enhanced compression progress.
> --- `kb/sources/.snapshots/seeing-patterns-in-randomness.md` @ `sha256:b89f41eb87419b69a0db05e53d6cf87c0689c3af3f143b214f6f37ffe5f8a99a`

## Connections Found

This paper compares with [Conversational interest favors cases likelier to shorten explanations](../theory/conversational-interest-favors-cases-likelier-to-shorten-explanations.md) on what a striking lottery outcome warrants. Both treat unexpected simplicity as a reason to check the assumed cause, not as proof that a better account exists. In the paper's five-way task, participants favored tickets with longer codes under a fixed gap-based heuristic, with distractors selected to have shorter codes. That is a bounded example of people using structure to judge a source. The Commonplace note makes a different, untested prediction: that reports people find worth pursuing more often yield shorter joint explanations after equal investigation. The experiment neither offered that investigation nor measured its yield.

## Learning Claims (our opinion)

The proposed signal is a short description the current probability model does not make cheap. The observer need not name a rival cause to notice the gap. This is separate from the paper's account of Bayesian surprise as a retrospective measure of belief change among specified hypotheses. For Commonplace, the gap is a cue for a [theory builder](../theory/definitions/theory-builder.md) to take up a problem. It does not say which assumption to challenge. A short description of one observation is not the same as a revised account that explains the original cases and survives tests on new ones.

For participants as observers, **localized content** was not shown: the experimenters stated the draw model and compressor, but the report does not show participants stating their own theories. **Consumption** is partly supported: rankings tracked the experimenters' gap code in the selected sets, but this does not establish that participants used that code or acted on a stated theory. **Content-directed criticism** is suggested by the account of questioning a generator, but the task elicited rankings, not explicit criticism or tests of named assumptions. **Iteration** was not assessed: the two sets do not show criticism from one judgment shaping the next. Persistence of any revision, even within the session, was not measured. Nor was learning as improved capacity for future action: above-chance identification is evidence of performance on this task, not of gain from feedback or revision. The fixed gap encoding and response format bound the tested comparison; they need not bound what participants could represent mentally.

## Extractable Value

1. **Notice before explaining.** Record the assumption under which an observation should lack the pattern, and the short description that makes the pattern stand out. This gives an inquiry a starting point even when no replacement account is ready. Test any proposed cause against another observation rather than accepting it for fitting the event that prompted it. [quick-win]
2. **Keep the judgment result separate from the inquiry result.** With five candidates per set and distractors selected by a fixed gap code, participants could use apparent regularity to rank candidate sources. This motivates testing whether such cues help prioritize KB investigations, but that test must measure the value of what follow-up finds, not agreement with the detector. [experiment]

## Limitations (our opinion)

The 20% baseline is blind guessing, not a probability model of how the distractors were selected. The experiment changes gap-code length along with visible properties such as small gaps and clustering. It does not compare codecs or independently vary these properties, so the rankings do not identify which cue people used. Some distractors also cost more than the fair draw's 23-bit encoding under the heuristic; a ranking by that heuristic across the whole range is not evidence that every shorter-ranked item had positive randomness deficiency. The ideal shortest-description measure is uncomputable, and a practical detector can flag chance patterns or miss structure outside its representation. The extracted text covers all pages and reports numerical results, but it omits Figure 1's plotted marks, so the plot cannot be checked directly from this capture.

## Recommended Next Action

Update [Conversational interest favors cases likelier to shorten explanations](../theory/conversational-interest-favors-cases-likelier-to-shorten-explanations.md) with the lottery study as a bounded comparison for the initial cue, not as evidence that pursuing it yields a better explanation.
