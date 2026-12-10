---
gate_id: sentence/local-redundancy
name: Local redundancy and filler
description: 'A sentence, clause, or parenthetical adds no new information: throat-clearing truisms, defensive parentheticals, intra-paragraph restatements, duplicated caveats, or vague trailing filler.'
type: types/review-gate.md
lens: sentence
watches: [body]
staleness: changed
depth: 5
reading-scope: linked-files
---

## Failure mode

Individual sentences, clauses, or parentheticals repeat what the surrounding text already establishes or add generic filler that does not advance the argument. Because these units are short and locally true, section-boundary gates (`prose/redundant-restatement`) and chunk-level gates (`compression/marginal-value-redundancy`) routinely pass them, and `sentence/stock-phrases` checks only a few literal templates.

## Test

Scan the note **sentence by sentence** and check every parenthetical and semicolon/em-dash aside. Apply the deletion test: if removing the sentence, clause, or parenthetical leaves every claim, condition, and distinction intact, flag it as **WARN**.

Check specifically for five patterns:

1. **Throat-clearing lead-ins and generic truisms/clichés.** Opening or transition sentences that state an obvious maxim before the real point.
2. **Defensive parentheticals and redundant exclusions.** Asides that deny something the positive clause or another section already rules out.
3. **Intra-paragraph restatements.** A closing sentence that rephrases the paragraph's own opening sentence without adding a new consequence or decision rule.
4. **Duplicated caveats.** A parenthetical or inline disclaimer that repeats a limitation already given its own bullet or section (for example, in `## Scope` or `## Limits`). Keep the caveat where it belongs and flag the duplicate.
5. **Vague trailing filler.** Unconstrained softeners tacked onto a concrete statement.

Do **not** flag:
- Verbatim quotations from sources.
- Genuine boundary conditions or qualifiers that narrow a claim (e.g., *"under the stated semantics"*, *"within the stated tolerance"*).
- A contrast or negative clause that blocks a specific misreading the positive clause leaves open.

Report every instance as **WARN** with the exact quote and a one-line recommendation (delete, or fold into a specific sentence). Report **PASS** only when no removable local redundancy remains.
