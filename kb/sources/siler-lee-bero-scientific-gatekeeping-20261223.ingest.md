---
description: "Full text on 1,008 medical-journal submissions: desk rejection tracked citations on average, yet stopped the most-cited papers at about the base rate; what tracing rejects can show"
source: https://pmc.ncbi.nlm.nih.gov/articles/PMC4299220/
captured: "2026-12-23"
capture: trafilatura-from-supplied-html
capture_scope: full-source
doi: "10.1073/pnas.1418218112"
genre: scientific-paper
snapshot_sha256: 68158aec343125b604d185b976c7dd89316834da5d9f536b9158540906c8095f
ingested: "2026-12-23"
type: types/ingest-report.md
tags: [evaluation]
domains: [peer-review, scientific-gatekeeping, desk-rejection, citation-outcomes]
---

# Ingest: Measuring the effectiveness of scientific gatekeeping

## Classification

An observational study that links editorial decisions to later citation counts, published in PNAS (online December 2014; issue of January 2015).
Author: Kyle Siler, Kirby Lee and Lisa Bero. Their credibility rests mainly on rare access to confidential journal records, including rejected manuscripts. The data are not public, so others cannot readily check the analysis.

## Summary

The study follows 1,008 manuscripts submitted in 2003 and 2004 to *Annals of Internal Medicine*, *British Medical Journal* and *The Lancet*, and counts their Google Scholar citations as of April 2014. The journals accepted 62 and rejected 946, of which 757 were found published elsewhere. Among those, papers rejected by an editor without peer review (desk-rejected) averaged 69.80 citations, against 94.65 for papers rejected after review. Reviewer scores correlated weakly with citations among rejected papers with at least two reviewers (0.28), and not significantly among accepted ones (0.21). Yet the journals rejected all 14 of the most-cited papers. One was rejected twice, which makes 15 cases; 12 of the 15 were desk rejections. The desk-rejection rate among the other 993 cases was 76.5%, so future top papers were stopped at the desk about as often as any submission. The authors conclude that gatekeeping sorted well overall but did not identify the most highly cited work. They suggest, without testing it, that pursuing a high average may cost exceptional papers.

## Contribution assessment (our opinion)

The problem is important: journal decisions shape careers and what gets read, and journals seldom learn what became of the work they turned away. The main contribution is the outcome data on rejected manuscripts, which exposes the claim that gatekeepers sort well to cases that could count against it. The results tell against two simple views: that decisions are unrelated to later citations, and that they reliably catch the most-cited work. Reporting the desk-rejection base rate strengthens the second criticism, because it shows desk rejection failing to favor the top papers rather than merely missing some. The proposed explanation, that risk-averse gatekeepers resist unconventional work, is weaker: originality was not measured and chance was not ruled out. Citations as the outcome and three elite journals in one field narrow the finding without undermining it. We guess that the dataset matters more than the explanation. The authors say systematic evidence was scant; we have not checked that.

## Quotes

> Systematic evidence regarding the effectiveness—or lack thereof—of scientific gatekeeping is scant, largely because access to rejected manuscripts from journals is rarely available.
> --- `kb/sources/.snapshots/siler-lee-bero-scientific-gatekeeping-20261223.md` @ `sha256:68158aec343125b604d185b976c7dd89316834da5d9f536b9158540906c8095f` — Abstract

> Based on a dataset of 1,008 manuscripts submitted to three leading medical journals
> --- `kb/sources/.snapshots/siler-lee-bero-scientific-gatekeeping-20261223.md` @ `sha256:68158aec343125b604d185b976c7dd89316834da5d9f536b9158540906c8095f` — Introduction

> In our dataset, 946 submissions were rejected and 62 were accepted. Among the rejections, we identified 757 manuscripts eventually published in another venue.
> --- `kb/sources/.snapshots/siler-lee-bero-scientific-gatekeeping-20261223.md` @ `sha256:68158aec343125b604d185b976c7dd89316834da5d9f536b9158540906c8095f` — Introduction

> The remaining 189 rejected manuscripts (18.8%) were either altered beyond recognition when published or “file-drawered” by their authors.
> --- `kb/sources/.snapshots/siler-lee-bero-scientific-gatekeeping-20261223.md` @ `sha256:68158aec343125b604d185b976c7dd89316834da5d9f536b9158540906c8095f` — Materials and Methods

> When examining the entire population of 808 eventually published manuscripts, our three focal journals rejected the 14 most highly cited articles.
> --- `kb/sources/.snapshots/siler-lee-bero-scientific-gatekeeping-20261223.md` @ `sha256:68158aec343125b604d185b976c7dd89316834da5d9f536b9158540906c8095f` — Results, Fates of Rejected vs. Accepted Articles

> Of those 14 articles, 12 were desk-rejected.
> --- `kb/sources/.snapshots/siler-lee-bero-scientific-gatekeeping-20261223.md` @ `sha256:68158aec343125b604d185b976c7dd89316834da5d9f536b9158540906c8095f` — Abstract

> This finding suggests that in our case study, articles that would eventually become highly cited were roughly equally likely to be desk-rejected as a random submission.
> --- `kb/sources/.snapshots/siler-lee-bero-scientific-gatekeeping-20261223.md` @ `sha256:68158aec343125b604d185b976c7dd89316834da5d9f536b9158540906c8095f` — Results, Rejected Manuscripts

> Desk-rejected articles eventually published in other journals received fewer citations than those that went through at least one round of peer review before rejection.
> --- `kb/sources/.snapshots/siler-lee-bero-scientific-gatekeeping-20261223.md` @ `sha256:68158aec343125b604d185b976c7dd89316834da5d9f536b9158540906c8095f` — Results, Rejected Manuscripts

> Despite the 15 glaring omissions at the top, on the whole gatekeepers appeared to make good decisions.
> --- `kb/sources/.snapshots/siler-lee-bero-scientific-gatekeeping-20261223.md` @ `sha256:68158aec343125b604d185b976c7dd89316834da5d9f536b9158540906c8095f` — Results, Fates of Rejected vs. Accepted Articles

> Of course, it is impossible to observe counterfactuals for meritorious rejected articles that were scooped, severely revised, never published, or consigned to an obscure publication outlet.
> --- `kb/sources/.snapshots/siler-lee-bero-scientific-gatekeeping-20261223.md` @ `sha256:68158aec343125b604d185b976c7dd89316834da5d9f536b9158540906c8095f` — Results, Time to Publication and Received Citations

> It is also important to consider that citations are not necessarily a perfect indicator of scientific merit.
> --- `kb/sources/.snapshots/siler-lee-bero-scientific-gatekeeping-20261223.md` @ `sha256:68158aec343125b604d185b976c7dd89316834da5d9f536b9158540906c8095f` — Discussion

## Connections Found

The source is an empirical comparison case for judging a screening stage. It concerns human editors and reviewers, so every application to KB gates is our inference.

It **compares with** [A search controller is tested by what it brings to stronger evaluation](../theory/a-search-controller-is-tested-by-what-it-brings-to-stronger-evaluation.md) on judging a routing step by the consequences of its routing. Desk rejection decides which manuscripts receive review. Its group averages point in the right direction, while its treatment of the top 15 cases looks no better than its general rate. The note's "distribution of consequences" can therefore give different answers at the mean and at the top. The parallel is limited: citations are not the stronger evaluation the note describes, and no alternative screen was compared.

It **compares with** [False-positive generation is filtered; false-positive acceptance becomes operative](../theory/false-positive-generation-is-filtered-before-retention.md) on which errors can later be seen. The note covers wrongful acceptances and candidates never generated, but not an evaluator's wrongful rejections. Here possible wrongful rejections became partly visible because most rejected papers could be published elsewhere.

[The Selective Labels Problem](./selective-labels-problem-unobservables.ingest.md) supplies the contrast. Refusing bail prevents the outcome needed to judge the refusal. A journal rejection often leaves an outcome, but after possible revision and at a different venue. The later citations therefore mix the paper's merits with the effects of the route it took.

The study also **compares with** [A World Without Referees](./world-without-referees.ingest.md) on what journal screening contributes. It measures both the misses that motivate Wasserman's complaint and the average sorting that a defender would cite. It observes no arrangement without refereeing, so it does not settle the proposal.

An [earlier ingest of the abstract alone](./siler-lee-bero-scientific-gatekeeping.ingest.md) is a separate observation of the same study, not independent evidence. This report supplies the base rates, methods and caveats that the earlier one lists as unknown.

## Extractable Value

1. **A rejection can be checked only if the rejected item can still reach an outcome** -- the study could examine rejections because 757 of 946 rejected papers appeared elsewhere. This qualifies the selective-labels account: a refusal hides its errors when it closes every route to an outcome. An outcome reached by another route is evidence only as far as that route's own effect can be separated. The reach is high because the point follows from the structure of the decision. For a KB gate, it suggests keeping rejected candidates available for later trial. [quick-win]
2. **Good average sorting does not show that a screen finds the best items** -- desk rejection separated group averages but stopped 12 of the 15 most-cited cases, close to its 76.5% rate elsewhere. A screen meant to find rare, valuable candidates needs a separate check at the top of the outcome range. The distinction transfers; the size of the gap belongs to these journals and to citations. [quick-win]
3. **A count of misses needs a base rate** -- "rejected the 14 most-cited papers" sounds decisive, but the journals accepted only about 6% of submissions. By our calculation, picking the 51 tracked acceptances at random from the 808 published papers would miss all 14 about 40% of the time. The result shows no detected ability to pick the top papers; it does not show a bias against them. The same check applies to any count of a strict gate's misses. [just-a-reference]
4. **Conditioning on later success can reverse the comparison** -- among papers published in journals with an impact factor of at least 8, rejected papers averaged 212.77 citations and accepted ones 143.22. The authors warn that this restriction tends to select gatekeeping mistakes and leave out papers rightly sent to lesser journals. A KB that reviews only the rejects that later proved useful would make its gate look worse in the same way. [just-a-reference]

## Limitations (our opinion)

**Citations are a proxy.** The authors treat them as a reasonable measure of quality, but also say that they reflect status, contagion and broad appeal. The study does not show that a highly cited reject was correct, that the submitted version deserved acceptance, or that the rejection was a mistake for that journal's mission.

**The top-paper result rests on few cases.** With 14 papers and a 6% acceptance rate, chance is a serious rival to the authors' account of risk-averse gatekeepers. Even a screen that doubled a top paper's chance of acceptance would miss all 14 about 15% of the time, by our rough calculation. The study therefore cannot distinguish no skill at the top from modest skill. "Lacking novelty" was the most common stated reason for rejecting the top cases (7 mentions), but the study has no independent measure of novelty.

**Venue is only partly handled.** Comparing rejected papers with each other removes the prestige of the three focal journals, but not that of the journals that later published them. Impact factor correlated 0.54 with citations among rejected papers, and the authors say that they cannot fully separate quality from visibility. Papers sent to review may also have gained from the feedback. The regressions controlling for impact factor are in the supplement, which was not captured, so we could not check them.

**Some outcomes are missing.** The other 189 rejected manuscripts were unpublished or altered beyond recognition, and 11 accepted ones had incomplete data. The finding that top papers appeared within about 500 days describes only work that was eventually published and found. It cannot show that the wider system recovers most wrongly rejected work; the authors acknowledge that scooped, unpublished and heavily revised papers are out of view.

**One arrangement was observed.** Editors screened first and reviewers scored what remained. The study describes how those decisions relate to citations. It does not compare another arrangement, and reviewer scores come only from papers that passed the desk. "Value added in peer review" is therefore not a tested causal effect, and the suggested trade-off between a high average and exceptional papers was not tested by varying the strategy.

**The counts use different units.** The results report 12 desk rejections among 15 cases; the abstract and discussion report 12 among 14 articles. Both can be true, but the 76.5% base rate is stated for cases, so the 15-case figure is the one to compare with it.

## Recommended Next Action

Update [False-positive generation is filtered; false-positive acceptance becomes operative](../theory/false-positive-generation-is-filtered-before-retention.md): in "What the claim covers, and what it does not", add the evaluator's wrongful rejections as a separate error that stays hidden unless the rejected item can reach an outcome by another route, citing this ingest for the visible case and the selective-labels ingest for the hidden one.
