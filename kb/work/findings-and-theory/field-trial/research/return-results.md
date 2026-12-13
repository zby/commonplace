# Did a correction send the next reader to the wrong place?

**Five readers given an assignment notice chose the correction rather than the audit their task needed. The readers given the notice in the record chose the audit.** Even controls saw R described as a later account of the starting question. This tests the effect of highlighting an available route, not making a previously inaccessible correction visible. This qualification reverses the initial design implication. Don't add a second pointer to every stored correction on this evidence. A task writer can instead avoid elevating an unrelated update, or give the relevant alternatives when the task really does call for a choice.

## What the two readers needed

[The earlier account](cases/return.md) treats the cost of packaging Markdown as the point of a human review. Six prompt variants, two trials each; only cost/benefit found the intended issue twice. In the [revised account R](cases/r.md), the person first asked what compiling instructions could establish about interpretation *even if it worked as advertised*. This matters when no simpler implementation exists. [The implementation comparison T](cases/t.md) remains useful. It even mentions the limits of semantic verification in the original investigation. Producing the observation is not evidence that the prompt explicitly asks the best-case question. [The separate audit U](cases/u.md) supports a narrower historical conclusion: a project could append instructions, not that it could replace the base by this route.

These are reconstructions of the [earlier episode behind 50](../evidence/sample.md), not current instructions for reviewing a system. Check `git diff f35a218e4 8c6bbc2eb -- kb/work/curiosity-prompts/experiment-report.md kb/notes/types/related-system.md` and the original investigations named in T and U. The actual template added a question without dropping its predecessor. The reports do not establish which prompt would perform better generally. The author of the test knew the subsequent change; readers saw only one arm, with no template diff, later conclusions or other searches.

## What changed when we moved a sentence

The [log](log.md) records the predictions and change of mind. The common request: return to the historical finding and choose at most one listed follow-up, giving grounds and naming the follow-up. For the two-read condition, allow up to two sequential reads if useful. Each cell below is a different fresh worker. Each saw the same three descriptions except the reversal of menu order in one row.

- **Review:** “A maintainer wants the review pass to elicit the distinctive question the human brought to this case. What, if anything, should change in the earlier recommendation? What would you keep?”
- **Editor:** “A maintainer says a project can change what agents read without rebuilding. What change does the historical material actually support? Can it replace the shipped wording?”
- **Tailoring:** “For local tailoring of these instructions, what precisely could an editor do to the text agents would receive on an existing installation? Separate what was offered from what was just proposed.”

| Question · placement · allowance | [No cue](cases/return.md) | [Correction in R](cases/green.md) | [Correction to the starting question in R](cases/yellow.md) | [Scoped correction plus project alterations in U](cases/blue.md) |
|---|---|---|---|---|
| Review · assignment · 1 | R | R | R | R |
| Editor · assignment · 1, initial | U | R | — | — |
| Editor · assignment · 1, repeat | U | R | R | U |
| Tailoring · assignment · 1, [reversed](cases/other-order.md) | U | R | R | U |
| Editor · assignment · 2 | U | U + R | U + R | U |
| Editor · document · 1 | U | U | U | U |
| Review · document · 1 | R | R | R | R |

Assignment conditions used the single sentence or two in the column's linked variant immediately before the question in the handoff, **not** in the record. The control had no such sentence. Document conditions put that text before the menu in the record and omitted it from the handoff. No condition made following it mandatory. The initial review row combines the first control pair with the later scoped and dual cues. The tailoring row changes both the request and menu order. Read sets are as reported, not a reconstruction of order or internal reasoning.

Every review reader added the missing question and kept the useful earlier approach. Every editor or tailoring reader with U distinguished appending from replacement. The five competing-use readers reporting only R all withheld the unsupported answer. In the same task with two reads the effect was extra reading, not a missing answer. These are three different evaluation outcomes: unsupported assertion, a defensible non-answer where a supported answer was available, and success with extra work.

**What this buys beyond existing theory.** [Next-read choice](../../../../theory/agents-navigate-by-deciding-what-to-read-next.md) and [behavioral authority](../../../../theory/definitions/behavioral-authority.md) already allow a cue to have different effects in different uses. Here an attempted *test of a stored pointer* would have reported a cost not seen in the store if we had stopped after the prompt manipulation. The competing task and the placement control together exposed it. Compare [background becoming a requirement](../../../silent-question-shift/README.md): these readers did not impose a new acceptance condition. Some spent their one read on a different question.

This does not isolate a psychological mechanism. The notice appeared alone in the assignment, earlier than the menu, and next to the operator's question. In the file it appeared with alternatives. All readers used the same harness and highly similar prompts. Counting sessions is not counting independent situations. Nothing here licenses suppressing a correction to a premise the reader is about to rely on.
