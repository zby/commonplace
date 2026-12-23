# Opus: check of claims against sources

Draft checked: `../research-program.md`, sha256 `35a1181d…4c3`. The account of the twelve-note comparison matches the [report](../../../reports/retained/a-five-link-cap-missed-four-grounding-findings-in-twelve-reviews.md), including the counts, the repeats and the six-document repeat. The central turn needs a correction.

## Must fix

**1. "They don't tell us who first thought to question the reading limit" is wrong, or at least far too strong.** The reconstruction material, both fact-sheet questions and my own messages repeated this. All of us missed these records:

- **Questioning the limit.** A working note, `git show 5d07395e3`, was "found 2026-08-25 while running review job 8051". That reviewer disclosed four links it had not opened. The note asks "Is five still the right number?" and says it "looks inherited rather than derived". The commit carries a Claude session link, so an agent session recorded the question. The record does not say whether the agent or the operator raised it in that session.
- **Moving the limit to writers.** The archived workshop says: "The maintainer proposed a third mechanism that reverses this workshop's direction: cap the artifact, not the review" (`git show 2d29938fa:kb/work/review-attention-price/README.md`, entry for 27 August 2026). The idea was the operator's.

This makes the section better. A routine review disclosed what it had not read; a session questioned the number; a comparison showed that it mattered; the operator then turned the problem around. The heading can stay, with a real answer. The next paragraph, that most explanations began with the operator's intuitions, then follows from a case.

Suggested replacement for the first paragraph:

> Part of the answer is in our records. A reviewer working under the limit reported four links it hadn't opened. The working note from that session asked whether five was still the right number. We can't tell from it whether the agent or the researcher raised the question. The next step is clear: the researcher suggested limiting what writers leave unquoted instead of what reviewers read.

**2. "We wanted to limit the demands on a reviewer's attention" gives the old limit a reason the record lacks.** That note calls five apparently inherited. Reviewer attention was named as the protected resource on 25 August, when the limit was already being questioned. Suggest: "Nobody had recorded why it was five."

**3. Two links go to `kb/work/`** (targeted rollouts and the first downstream run). The [articles contract](../../../articles/COLLECTION.md) says that directory is unavailable for onward links from an article. State the points without links, or find a permanent home for them.

The same sentence excludes "other report paths", which on its plain reading covers the link to `kb/reports/retained/`. That report is our main evidence, so I would ask the operator to allow it in the contract rather than drop the link. The validator does not flag any of these.

## Should fix

**4. The stronger-model paragraph leaves out the main reason for the rule.** [ADR 082](../../../reference/adr/082-grounding-is-bounded-on-the-artifact-by-unquoted-sources.md) adopts it for auditability: a second checker, including a person, can redo the check from the page. A model that finds the passage cheaply does not remove that reason. Suggest adding: "But the quotation also lets a person check the verdict without repeating the search."

**5. "The researcher ... chose where the rule should apply"** is accurate but undersells it, given point 1. The same researcher proposed the rule.

## Checked and correct

The limit of sixteen covered every changed verdict. Five unquoted sources is a convention. The program checks quotations and counts sources, and does not judge support. The new rule was not tested by the comparison. The two details, as described, match the repair in `a6efeb529`; the report itself does not name them.

## As a reader

The section on criticism by three copies of a model, and the example of a rejected rule that suggests a good question, are the strongest parts. I would keep both unchanged.
