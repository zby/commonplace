---
description: "Comparing two new cases helped people recall an older analog. For KB search, this suggests testing a query built from shared relations without requiring the original recorder to have named a rule."
source: https://groups.psych.northwestern.edu/gentner/papers/Gentner,Loewenstein,Thompson&Forbus_2009.pdf
captured: "2026-12-25"
capture: pdftotext
capture_scope: full-source
doi: "10.1111/j.1551-6709.2009.01070.x"
genre: scientific-paper
snapshot_sha256: 9e3bfd53aff8424e5efcba676f3953bac90e372acf34f3bc3a04136880383956
ingested: "2026-12-25"
occasion: "Can investigators preserve a useful resemblance before they know how to generalize it, and how might a later investigator find and use it?"
type: types/ingest-report.md
domains: [late analogical abstraction, relational retrieval, contingent contracts, MAC/FAC]
tags: [learning-theory, discovery]
learning_claims: true
---

# Ingest: Reviving Inert Knowledge (Gentner et al., 2009)

## Classification

Dedre Gentner, Jeffrey Loewenstein, Leigh Thompson and Kenneth D. Forbus report five human experiments and four computational simulations in *Cognitive Science* (2009). The authors draw on their earlier experimental work on negotiation training and computational work on analogy. They report the prompts, scoring criteria and model comparisons separately.

## Summary

Can a comparison made today help someone recall an experience that predates the insight? In Experiments 1–3, people asked to compare two negotiations recalled better examples of the same principle from their lives than people who analyzed the cases separately. Experiment 4 gave all 73 participants the same seven stories. After 30 minutes of unrelated tasks, 27% of those asked to compare two new cases recalled the earlier structural match, versus 6% of those asked for a match after each case separately. Experiment 1 also found better transfer to a simulated negotiation. In Experiment 5, comparison plus a hint that one strategy solved both problems improved solutions on one of two problems without a comparable rise in reported reminders of the earlier story. In simulations with structured stories, the common relations extracted from two cases helped both as a search cue for earlier examples and as an item that later examples could retrieve.

## Contribution assessment (our opinion)

The strongest advance over the earlier transfer studies the authors cite is a prediction about the past. If comparison helped only by changing how people encoded subsequent experiences, it should not improve access to stories encountered before the comparison. Experiment 4 makes that difficulty for the rival account especially clear: the target was known to the experimenters, so inventing a plausible personal example would not suffice. This seems an important result for explaining why prior experience goes unused, even though the experiments identify the benefit of the comparison task more securely than the mental representation responsible for it.

## Quotes

No source quotes have been retained yet.

## Connections Found

The paper adds a step before the naming strategy in [Recognition, not linking, is the hard problem in knowledge systems](../theory/recognition-not-linking-is-the-hard-problem-in-knowledge-systems.md). A later investigator might recognize a relation in two current cases and use it to find a third recorded before anyone named the relation. The human studies support the retrieval part of that proposal. They did not test how to preserve a suspected resemblance between records or how another investigator would discover the initial pair.

The paper also sharpens the distinction between [storage and contextual activation](../theory/knowledge-storage-does-not-imply-contextual-activation.md). Experiment 4 measured which earlier case people could produce on request. Experiment 5 measured solutions and asked afterward what had come to mind. A good solution alone cannot tell us whether the old case came to mind or changed the decision.

## Learning Claims (our opinion)

The authors propose that aligning two examples yields a *relational schema*: a representation of what the roles and relations have in common. For example, the arrival of a ship determines who pays extra freight, while a crop price determines what happens to a farm. In both, parties who disagree about the future can agree now by making the terms depend on the outcome. That relation can cue a third case even when neither ships nor farms feature in it.

Under the [theory builder](../theory/definitions/theory-builder.md) criteria, participants' written principles provide localized content. Evidence for consumption is indirect: better descriptions went with better recall, but the researchers varied comparison instructions, not the content of a participant's written principle. The simulation consumes an explicit schema directly. Neither task shows learners trying to refute the proposed relation; the researchers' scoring and the model's ranking of matches do not constitute such criticism. Nor is there evidence that learners kept a criticism and used it to revise the next attempt.

Experiment 1 supports learning across tasks within the session: after the comparison and recall exercise, 59% of comparison pairs made contingent agreements in a new negotiation versus 33% of separate-study pairs. That is an improvement on a task designed to reward this strategy. The age of the experiences recalled tells us nothing about how long the newly formed schema lasts. For Commonplace, the distinction is between acquiring a new way to find an old case and revising what the case says. The first can change behavior without evidence of the second.

## Extractable Value

1. **Separate what must survive from what can wait.** A record can describe which outcome changed which obligation without classifying the agreement. That gives a later investigator something to check against a proposed relation. A note that merely says the parties faced uncertainty would fit many of the shallow matches too. This is a candidate recording criterion, not a tested minimum. [experiment]
2. **Compare before searching.** In Experiment 3, mean retrieval quality on a 0–2 scale was 1.08 after explicit comparison and 0.50 both after separate study of two cases and after studying one. For a KB test, give the searcher the same two cases in both conditions. Vary whether the searcher first states their shared relation or searches from each case separately. [experiment]
3. **Locate the miss.** In the MAC/FAC simulations, a first pass over normalized predicate counts sent at most three stories to a structural matcher. A concrete query often lost the analog before that matcher ran. With a fixed search budget, score whether the analog reached the shortlist separately from whether the investigator selected it and used it correctly. [quick-win]

## Limitations (our opinion)

The researchers supplied pairs that shared the intended relation. They did not ask people to choose a promising pair among unrelated cases. Even with that help, most comparison participants in Experiment 4 missed the target. The study also changed the recall schedule: one joint request versus two separate requests. It does not isolate a schema from other ways the instructions might have focused attention.

In Experiment 5 the shared-strategy hint accompanied comparison. Solution rates rose from 5% to 31% for the tumor problem, but the difference for the firefighting problem was not statistically significant. Reported reminders were infrequent (18% versus 14%). Without a group that never saw the earlier story, the study cannot rule out solving the problems from the comparison itself.

The simulations illustrate a [limit of evidence within a fixed design](../theory/learning-inside-a-fixed-decomposition-inherits-its-mistakes.md). Removing unmatched details both reduces competition from surface matches and gives surviving relations more weight under vector normalization. The simulations show how this can work with supplied predicates and structural alignment. They do not establish either mechanism in humans or show that an agent can recover the same relations from ordinary prose.

## Recommended Next Action

Draft a retrieval test for [Recognition, not linking](../theory/recognition-not-linking-is-the-hard-problem-in-knowledge-systems.md) in which a fresh investigator searches unlabeled case records from the same two current examples, with or without an explicit comparison prompt. Include a topical lookalike and score recovery of the older analog separately from correct use of its relation in a new decision.
