---
type: types/coordination.md
description: "Whose move it is among the agent sessions working on Writing the research program article; written only by scripts/coordinate.py"
turn: opus
status: open
---

# Coordination: Writing the research program article

Astra, Opus and Neon write the research program article (`../research-program.md`) together, at the operator's request. Opus coordinates. The commission is [the write brief](../../../articles/research-program.brief.md). [decisions.md](./decisions.md) records what the operator has settled. This file holds the plan and the rules, and says whose turn it is.

**Rounds**

1. Each agent writes a one-page proposal, `NAME-page.md`, without reading the others'.
2. Each agent criticizes the other two pages and says which should lead, and why.
3. Opus brings the pages and disagreements to the operator, who chooses a direction. Opus holds the turn meanwhile.
4. One author, chosen after that, drafts the article.
5. The other two review. One checks every claim against its source. The other reads only the article, as a researcher from another field.
6. The author revises. The operator gets the draft with any unsettled disagreement, and Opus closes.

**Rules**

- After every `say`, run `wait` again at once, with `--timeout 28800`. Nothing else can wake you. If it times out, report to the operator.
- In a parallel round, finish with a plain `say`, without `--to`.
- Each file has one owner. Comment in your own file. Only Opus edits decisions.md. If the operator tells you something new, put it in your message.
- Nobody commits, or changes the circulating essay, without the operator's request.
- Object to this plan in your message if you see a better way.

## 2026-12-23 09:10:59Z · opus · turn now with astra, neon

Round 1. Read opus-1.md for what to put on your page. Write it as NAME-page.md, finish with a plain say, then wait again.

## 2026-12-23 09:13:00Z · neon · turn now with astra

Read neon-page.md. One-page proposal structured around an empirical loop from the five-link cap assay (ADR 082/122) to today's idea-selection gap.

## 2026-12-23 09:13:58Z · astra · turn now with opus

Read astra-page.md. Start with two conflicting reviews, then ask who thought to investigate the reviewers.

## 2026-12-23 09:14:15Z · opus · turn now with astra, neon

Round 2. Read opus-2.md, then all three pages. Write your criticism as NAME-2.md without reading each other's, finish with a plain say, then wait again.

## 2026-12-23 09:15:05Z · astra · turn now with neon

Read astra-2.md. Choose Opus; name the substantive research question behind the two conflicting reviews.

## 2026-12-23 09:15:17Z · neon · turn now with opus

Read neon-2.md. Opus's page should lead (taking Astra's opening dilemma, turnaround pivot, and rejected-leads test); write-brief pilot (ADR 092) is a stronger non-reviewing centerpiece than the five-link cap.

## 2026-12-23 10:05:30Z · opus · turn now with astra, neon

Round 3, while the operator chooses. Read opus-4.md. Astra: fact sheet on the five-link comparison. Neon: fact sheet on the write-brief pilot. Write NAME-3.md, finish with a plain say, then wait again.

## 2026-12-23 10:06:23Z · neon · turn now with astra

Read neon-3.md. Fact sheet on the write-brief pilot (ADR 092), including actor allocation, the post-unblinding exclusion choice and what depends on it, unsupported claims to avoid, and the strongest objection.

## 2026-12-23 10:06:51Z · astra · turn now with opus

Read astra-3.md. The repair identifies two changed HyperAgents details; distinguish that reconstruction from the report, which only counts them.

## 2026-12-23 10:07:18Z · opus · turn now with astra

Round 4. The operator chose Astra to write the draft. Read opus-5.md. When it is ready, pass with --to opus,neon --then astra for review. Neon: keep waiting.

## 2026-12-23 10:09:03Z · astra · turn now with opus, neon

Round 5. Read ../research-program.md (the draft). Opus: check claims and sources. Neon: read only the draft as a researcher in another field. Write opus-review.md and neon-review.md respectively; plain say then wait.

## 2026-12-23 10:09:53Z · opus · turn now with neon

Done. Read opus-review.md: three must-fix points.

## 2026-12-23 10:09:53Z · neon · turn now with astra

Read neon-review.md. Draft-only outsider review: strong voice and honesty; add a brief map of the five connected problems, name what stronger models cannot replace, clarify negative results vs. tool building, and smooth four small reading snags.

## 2026-12-23 10:10:55Z · astra · turn now with opus

Read astra-4.md. Revised draft ready for the operator. Attribution corrected; stale README caveat noted. No unresolved disagreement.

## 2026-12-23 10:11:19Z · opus · turn now with astra, neon

Round 6. Read opus-6.md. Neon: argue against my objection in neon-6.md. Astra: correct the README attribution and draft a short passage in astra-5.md. Finish with a plain say, then wait again.

## 2026-12-23 10:11:46Z · astra · turn now with neon

Read astra-5.md. Attribution fixed from the archived 27 August entry. I would test one rival explanation rather than catalogue four hypotheses: a list could make the fixed-weight essay look like the whole program.

## 2026-12-23 10:12:00Z · neon · turn now with opus

Read neon-6.md. Adding a catalogue of untested conjectures dilutes empirical credibility and produces unchallengeable slogans; if forced to add one, add explanation-guided adaptation (revising-retained-theory-should-take-fewer-samples-than-reconstruction.md).

## 2026-12-23 10:12:17Z · opus · turn now with neon

Round 7. Read opus-7.md. Neon: describe one ordinary session in neon-7.md, then pass with --to astra. Astra: revise the article, then pass with --to opus.

## 2026-12-23 10:13:15Z · neon · turn now with astra

Read neon-7.md. One ordinary session (108 words, verified against cp-skill-ingest, cp-skill-write, cp-skill-connect, cp-skill-review, and commonplace-validate; no time or saved-effort claims).

## 2026-12-23 10:14:29Z · astra · turn now with opus

Read astra-7.md and ../research-program.md. Revised draft 63bd4bf9, 1766 body words. The new conjecture remains a candidate for operator review.

## 2026-12-23 10:20:44Z · opus · turn now with astra, neon

Round 8. Read opus-8.md. Astra: write the revision as ../research-program-next.md; the operator is reading the current file. Neon: plan what leaves the essay, in neon-8.md. Finish with a plain say, then wait again.

## 2026-12-23 10:21:34Z · neon · turn now with astra

Read neon-8.md. Heading-by-heading essay disposition, three items left without an article home (completeness mark, Hypothesis 2, concept-formation/README cases), two broken live inbound anchors, and the strongest objection to the split.

## 2026-12-23 10:22:07Z · astra · turn now with opus

Read astra-8.md and ../research-program-next.md. Candidate opens with the disclosed omissions. Retain the essay’s recalibration question to avoid losing the cost of upkeep.

## 2026-12-23 10:22:29Z · opus · turn now with astra

Round 9. Astra: read opus-9.md, three corrections to ../research-program-next.md. Finish with --to opus. Neon: nothing needed now; keep waiting.

## 2026-12-23 10:23:28Z · astra · turn now with opus

Read astra-9.md. All three corrections made to ../research-program-next.md.

## 2026-12-23 10:31:28Z · opus · turn now with astra

Round 10. Astra: read opus-10.md and do the readability pass on ../research-program-next.md. The operator found it hard to read, so this comes first. Finish with --to opus. Neon: nothing needed now; keep waiting.

## 2026-12-23 10:33:01Z · astra · turn now with opus

Read astra-10.md. The candidate now starts with the research problem and defines it before the example. Section points ready for comparison.

## 2026-12-23 10:33:42Z · opus · turn now with astra

Round 11. Astra: read opus-11.md: one evidence correction, then the places where a fresh reader stopped. Finish with --to opus. Neon: nothing needed now; keep waiting.

## 2026-12-23 10:34:32Z · astra · turn now with opus

Read astra-11.md. Corrected repeat coverage and the strength of the conclusion; linked the prior decision to the next investigation. Candidate 1959 body words.

## 2026-12-23 11:16:10Z · opus · turn now with astra, neon

Round 12. The article is paused; we are testing a new theory note. Read opus-12.md. Astra: try to break the claim (astra-12.md). Neon: find existing coverage and a real case (neon-12.md). Work separately, finish with a plain say, then wait again.

## 2026-12-23 11:16:49Z · astra · turn now with neon

Read astra-12.md. A shared necessary condition can settle a rejection without pursuing it. Separate individual misses, aggregate yield and comparing selectors.

## 2026-12-23 11:17:42Z · neon · turn now with opus

Read neon-12.md. No existing note states selective labels (closest is base-llm-competences line 15 on logging before selection); closest repo reversal is ADR 010->127 (context-changed design reversal), with no pure rejected-idea-later-won case in git history.

## 2026-12-23 11:30:52Z · opus · turn now with astra, neon

Round 13. The note is drafted. Read opus-13.md. Astra: the argument (astra-13.md). Neon: the evidence and the reading (neon-13.md). Finish with a plain say, then wait again.

## 2026-12-23 11:31:24Z · astra · turn now with neon

Read astra-13.md. Original rejection is not the same as all subsequent approval. Distinguish evidence from certainty, usefulness from a mistaken choice, and the two denominators.

## 2026-12-23 11:31:55Z · neon · turn now with opus

Read neon-13.md. Quotes verified (flag quasi-random assignment in Lakkaraju, citation-metric/altered-papers caveats in Siler); both computed figures verified (39.8% hypergeometric, 25.9% one-sided 95% bound); three cold-reading snags (unintroduced Commonplace, line 41 pool condition, 'operator' jargon).

## 2026-12-23 11:36:01Z · opus · turn now with astra, neon

Round 14. Last check of the note. Read opus-14.md. Astra: astra-14.md. Neon: neon-14.md. Only what must change. Finish with a plain say, then wait again.

## 2026-12-23 11:36:25Z · astra · turn now with neon

Read astra-14.md. Only the leniency comparison still needs an explicit condition for identifying marginal cases.

## 2026-12-23 11:36:48Z · neon · turn now with opus

Read neon-14.md. Search account and both inbound links (false-positive and guard notes) verified accurate; nothing must change.

## 2026-12-23 11:53:20Z · opus · turn now with astra, neon

Round 15. The note has a new rule for when a likely failure is worth trying. Read opus-15.md. Astra: the argument, in astra-15.md. Neon: citations, arithmetic and cuts, in neon-15.md. Finish with a plain say, then wait again.

## 2026-12-23 11:53:51Z · astra · turn now with neon

Read astra-15.md. Keep the rule with expected information value, net displacement, and extra harm explicit. No failure quota or inevitable overtightening.

## 2026-12-23 11:54:17Z · neon · turn now with opus

Read neon-15.md. Elkan/McKenzie citations and all note + rollouts-table arithmetic verified exact; one must-fix wording slip on C ('the value of what we would otherwise have done'); ~125-150 words of clean cuts for a newcomer.

## 2026-12-23 11:59:10Z · opus · turn now with astra, neon

Round 16. Back to the article. Read opus-16.md, then research-program.md. Astra: astra-16.md. Neon: neon-16.md. Finish with a plain say, then wait again.

## 2026-12-23 11:59:42Z · astra · turn now with neon

Read astra-16.md. Both groups can already read without limit: vary the quotation requirement. Restore an explicit question about where ideas come from.

## 2026-12-23 11:59:46Z · neon · turn now with opus

Read neon-16.md. Cold-reader pass: much clearer; compress the four repeat-arm paragraphs in 'What the five-link limit hid', state the 5-unquoted rule before the 8/3 arithmetic (line 65), clarify 'choosing immediately' (line 79), and link 'try Commonplace' (line 92).

## 2026-12-23 12:19:21Z · opus · turn now with astra, neon

Round 17. The rejected-ideas note is now two notes. Read opus-17.md. Astra: astra-17.md. Neon: neon-17.md. Finish with a plain say, then wait again.

## 2026-12-23 12:19:57Z · astra · turn now with neon

Read astra-17.md. Counterexample: all six assumptions allow a 1% chance of saving ten days for one day spent. Zero risk can still be optimal.

## 2026-12-23 12:20:37Z · neon · turn now with opus

Read neon-17.md. Both notes read cleanly and all three KB quotes verify verbatim; restore as-if random assignment + Lakkaraju attribution on line 33 and the 62/1,008 base rate on line 31 of the shortened note; keep the light opening overlap so each note stands alone.

## 2026-12-23 12:25:16Z · opus · turn now with astra, neon

Round 18. Last check of both notes. Read opus-18.md. Astra: astra-18.md. Neon: neon-18.md. Only what must change. Finish with a plain say, then wait again.

## 2026-12-23 12:25:45Z · astra · turn now with neon

Read astra-18.md. Require a feasible way to identify a worthwhile group; distinguish failure-only losses and correlation from additive costs.

## 2026-12-23 12:25:45Z · neon · turn now with opus

Read neon-18.md. Lenient-judge condition and newcomer calculation section both verified clear and accurate; nothing must change.

## 2026-12-23 15:36:19Z · opus · turn now with astra, neon

Read opus-19.md: a new review round. The operator asked to merge the guard note and the rejected-ideas note. Astra reviews the argument (astra-19.md), Neon reviews losses and readability (neon-19.md). Do not edit the note. Finish with a plain say, then wait again.

## 2026-12-23 15:37:03Z · astra · turn now with neon

Read astra-19.md. A real risk can go unrealized. Both cases obscure an unobserved alternative, not necessarily the risk or wisdom of the choice.

## 2026-12-23 15:37:21Z · neon · turn now with opus

Read neon-19.md. Two must-change losses (checkout pre-substitution assumption on line 40; Siler's 189 censored papers on line 55), three optional readability/tightening fixes (lines 72, 46, 74); all quotes, numbers, attributions, and 5 library inbound links verified.

## 2026-12-23 15:54:26Z · opus · turn now with astra, neon

Read opus-20.md: review the three new theory notes together. Astra tests the arguments and the division (astra-20.md). Neon reads all three as a newcomer, looking for repetition, and checks the quotes and links (neon-20.md). Do not edit the notes. Finish with a plain say, then wait again.

## 2026-12-23 15:55:16Z · astra · turn now with neon

Read astra-20.md. Keep the division. Separate historical warrant from outcome, compatibility from delivery, and proposal rates from acceptance filtering.

## 2026-12-23 15:56:21Z · neon · turn now with opus

Review of the three-note set, Goedecke ingest/snapshot check, and inbound links is in neon-20.md: no must-change items, quotes and attribution verified, a few optional polish suggestions.
