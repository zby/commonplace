---
description: "Citation outcomes for 1,008 medical-journal submissions: editors and reviewers sorted well on average, yet rejected the 14 most cited papers; evidence on what screening averages hide"
source: https://pmc.ncbi.nlm.nih.gov/articles/PMC4299220/
captured: "2026-12-23"
capture: ncbi-efetch-xml
capture_scope: abstract
doi: "10.1073/pnas.1418218112"
genre: scientific-paper
snapshot_sha256: 5a612eb2eb851576bb46ce64bb702849d51e27875d6726fbf2e5fe6ee3cf0aca
ingested: "2026-12-23"
type: types/ingest-report.md
tags: [evaluation]
domains: [peer-review, scientific-gatekeeping, desk-rejection, citation-outcomes]
---

# Ingest: Measuring the effectiveness of scientific gatekeeping

## Classification

An observational study of editorial decisions and later citations, published in PNAS (online December 2014; issue of January 2015).
Author: Kyle Siler, Kirby Lee and Lisa Bero. The capture gives no affiliations. The main credibility signal is their dataset, which includes manuscripts the journals rejected; the authors say such access is rare.

## Summary

The study follows 1,008 manuscripts submitted to three elite medical journals and compares the later citations of papers that editors and reviewers had judged differently. Among rejected papers, those rejected by editors without peer review (desk-rejected) were cited less than those sent to reviewers. Among both accepted and rejected papers, lower reviewer scores went with fewer citations. Yet of the 808 manuscripts that were eventually published, the three journals had rejected the 14 most cited, 12 of them at the desk. The authors conclude that gatekeeping added value on the whole. They also suggest that strategies which raise the average quality of published work may increase the risk of rejecting unconventional or outstanding work. Only the significance statement, abstract and keywords were captured, so this report covers the headline findings and not the methods or effect sizes.

## Contribution assessment (our opinion)

The problem looks important: journal decisions affect careers and what gets read, and a journal rarely sees what became of the work it turned away. The likely contribution is the outcome data on rejected manuscripts, which lets the claim that gatekeepers sort well face cases that could count against it. The abstract reports results on both sides: average differences that favor the gatekeepers and conspicuous misses among the most cited papers. This tells against two simple views, that decisions are unrelated to later citations and that they reliably catch the most cited work. The explanation offered for the misses, that peer review may be ill-suited to recognize the most impactful ideas, appears more tentative; the abstract reports no measure of originality and no test against rival explanations. Relying on citations and three elite journals in one field narrows the result without removing its interest. We guess that the study is a significant empirical contribution, but we have not checked its originality beyond the authors' remark that systematic evidence is scant.

## Quotes

No source quotes have been retained yet.

## Connections Found

The source serves as an empirical comparison case for how to judge a screening stage. [A search controller is tested by what it brings to stronger evaluation](../theory/a-search-controller-is-tested-by-what-it-brings-to-stronger-evaluation.md) says to assess a controller by the consequences of its routing. Desk rejection is a similar routing step, and here outcomes are also known for many items it held back. The group averages favor the screen, while 12 of the 14 most cited papers were stopped there. The parallel is limited: citations are not the stronger evaluation the note has in mind, and the abstract reports no alternative screen under matched conditions.

The source also supplies partial measurements for a dispute raised in [A World Without Referees](./world-without-referees.ingest.md), where Wasserman argues from experience for ending journal refereeing. The abstract supports both the complaint that journals reject work that later proves influential and the reply that their decisions carry information on average. It does not settle the policy question, because it reports no comparison with a world without refereeing. High citations also do not show that a rejection was unfair.

## Extractable Value

1. **Good average sorting can coexist with losing the top items.** A screen can separate groups in the right direction and still reject the most successful candidates. An evaluation that reports only group averages or overall agreement would miss this, so a screen meant to find rare, valuable candidates also needs a check of its rejects at the top of the outcome range. The arithmetic point applies to any screen; the size of the loss here is specific to three medical journals and to citations as the outcome. [quick-win]
2. **Judging a filter requires following what it rejects.** The study could find these misses because it traced rejected manuscripts to later publication. A KB that discards rejected candidates without a record cannot make the same check on its own review gates. Keeping a sample of rejects and examining them later is a possible method, but the source does not test it for KBs. [experiment]
3. **What later citations establish about a decision is limited.** They show whether a decision agreed with later attention. They do not show whether the paper was correct, whether the rejection was reasonable on the submitted version, or whether the venue itself affected the count. The same caution applies when a KB uses later links or loads to judge an earlier acceptance. [just-a-reference]

## Limitations (our opinion)

The outcome is citation count, which the significance statement calls popularity. It does not directly measure validity, originality or clinical value. The suggestion about "unconventional" work is therefore the authors' interpretation, not a reported measurement.

Simpler accounts could explain part of both findings. Accepted papers appeared in elite journals, which may itself have raised their citations. Rejected papers may have been revised before they appeared elsewhere. And if citations are highly uneven and hard to predict, even a competent screen that rejects most submissions would miss some of the most cited papers. The abstract does not say how it handled these possibilities.

The figure of 12 desk rejections among the top 14 needs a base rate. The abstract does not give the overall shares of desk-rejected and accepted manuscripts, so the figure alone does not show that desk rejection missed top papers more often than chance or more often than peer review did. The citation comparison covers the 808 manuscripts that were eventually published; the abstract does not say what became of the other 200.

The comparisons sit within one arrangement: editors screen first, then reviewers score what remains. They describe how decisions within it relate to citations. They do not compare it with another arrangement or isolate what peer review itself contributes, so "value added" should not be read as a tested causal effect. Transfer to LLM reviewers or KB review gates is by analogy only.

Because the capture is limited to the abstract, this ingest cannot establish effect sizes, statistical uncertainty, controls, how manuscripts were matched to publications, or any caveats the authors give in the body.

## Recommended Next Action

Capture the full article under a new snapshot basename and ingest it, checking the desk-rejection and acceptance base rates, the controls for publication venue and the handling of the 200 manuscripts not counted as published, before any theory note relies on the finding that average sorting coexists with rejection of the most cited work.
