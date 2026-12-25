# Prompt changes for the deletion trials

Historical excerpts for [the experiments](../deletion-experiments.md), not active instructions. The two comparison conditions reversed A and B across trials. Examples below show the first order.

## Replay: inventory

For pattern 2, inventory every explicit “not” contrast in the note. For each, test deleting only the negative clause, keeping the positive wording. In the review body, identify each contrast by its paragraph number or opening words and state what information would be lost, if any. Report findings in frontmatter as usual.

## Replay: counterexample

For pattern 2, inventory every explicit “not” contrast in the note. For each, test deleting only the negative clause, keeping the positive wording. In the review body, identify each contrast by its paragraph number or opening words. Give a concrete case in which the remaining positive wording is true but the deleted denial is false, or say no such case exists. Report findings in frontmatter as usual.

## INFO: replacement for the gate’s verdict paragraph

Separate observation from editorial judgment. In addition to clear defects, record INFO for local overlaps even when both phrasings may help readers. For contrasts, caveats, denials, explanations and reminders, check the surrounding text for what already expresses, implies or illustrates the same point, including what comes after. Record the shared point and what, if anything, the second formulation adds. A useful emphasis or a plausible misreading is not a reason to suppress an overlap. Cite both spans (or one span containing both). Do not recommend edits for INFO. Do not flag a qualification just because it is a qualification. Omit purely topical similarities. Leave the value of the repetition in context to the assessor. No quota. Use WARN for clear defects as before, with a specific repair. PASS if there are no WARN findings, including when there are INFO observations.

## Assessment: INFO baseline

Consider the article’s qualifications and repetitions together. Decide whether their combined effect hinders understanding and which, if any, are worth changing for the intended reader. Preserve distinctions that help the reader. Any supplemental INFO observations are descriptive leads, not defects or instructions. You need not discuss or resolve them individually. If you select a change, identify the passage and action in the scope of an ordinary pass; do not cite INFO as a finding to fix.

The `cue` arm used the same instruction without observations. The later assessor trials replaced “You need not discuss or resolve them individually.” with the following text. Each variant stands alone.

### decide

```text
For each INFO observation, give a separate editorial decision in the assessment: keep, cut or fold, with one sentence on the effect for the intended reader. There is no quota for changes.
```

### imagine

```text
For each INFO observation, give a separate editorial decision in the assessment: keep, cut or fold, with one sentence on the effect for the intended reader. There is no quota for changes. For each overlap, compare the passage as written with how it would read if you removed one of the overlapping statements. Consider both possible removals. Judge what the reader gains or loses from each version, not just whether the shared point matters.
```

### compare

```text
For each INFO observation, give a separate editorial decision in the assessment: keep, cut or fold, with one sentence on the effect for the intended reader. There is no quota for changes. For each overlap compare the following versions in the context of the article. Which would you publish? Judge what the reader gains or loses from each version, not just whether the shared point matters. You can also propose a better formulation.

Passage 1
A: Our first conjecture is that **revising the knowledge, instructions and programs we share can keep improving our work over many investigations, even with the model’s weights fixed**.
B: Our first conjecture is that **revising the knowledge, instructions and programs we share can keep improving our work over many investigations, even with the model’s weights fixed**. We mean successive gains, not just one improvement that lasts.

Passage 2
A: We now [keep a brief alongside some documents](../../reference/adr/092-write-briefs-are-optional-sidecars-named-by-a-validated-pointer.md), including this article. Software checks that the two files are paired. The agent doing the editing reads the brief and judges how to apply it. The pilot gave us a reason to try this arrangement. It didn’t establish that the requirements were wise. An editing tool can help us preserve a mistake just as faithfully as a discovery.
B: We now [keep a brief alongside some documents](../../reference/adr/092-write-briefs-are-optional-sidecars-named-by-a-validated-pointer.md), including this article. Software checks that the two files are paired. The agent doing the editing reads the brief and judges how to apply it. The pilot gave us a reason to try this arrangement. An editing tool can help us preserve a mistake just as faithfully as a discovery.
```

### named

```text
For each INFO observation, give a separate editorial decision in the assessment: keep, cut or fold, with one sentence on the effect for the intended reader. There is no quota for changes. For each overlap compare the following versions in the context of the article. Which would you publish? Judge what the reader gains or loses from each version, not just whether the shared point matters. You can also propose a better formulation.

Passage 1
A: The same paragraph with only this sentence omitted: “We mean successive gains, not just one improvement that lasts.”
B: The full paragraph as written.

Passage 2
A: The full paragraph as written.
B: The same paragraph with only this sentence omitted: “It didn’t establish that the requirements were wise.”
```

## Pass: shared scope

Only the three paragraphs beginning “Our first conjecture”, “We’d count the work” and “We now [keep a brief”. Consider only the overlaps identified in finding-1. You may shorten or remove qualifications and contrasts if the meaning is preserved in context. INFO observations are not defects or requirements to edit. Report what you keep and why.

### B and D: observations with alternatives

A and C omitted the `Alternative:` sentences. Even trials reversed the order of findings.

```yaml
type: types/review-result.md
findings:
- scope: passage
  quotes:
  - Our first conjecture is that **revising the knowledge, instructions and programs
    we share can keep improving our work over many investigations, even with the model’s
    weights fixed**. We mean successive gains, not just one improvement that lasts.
  reason: 'Both sentences address improvement over multiple investigations. The second
    clarifies that the conjecture concerns successive gains rather than a single lasting
    gain. Alternative: omit only the sentence “We mean successive gains, not just
    one improvement that lasts.” and leave the rest of the paragraph unchanged.'
  level: info
- scope: passage
  quotes:
  - It didn’t establish that the requirements were wise. An editing tool can help
    us preserve a mistake just as faithfully as a discovery.
  reason: 'Both sentences express the limitation that preserving requirements does
    not ensure their correctness. The second illustrates the practical consequence
    for the editing tool. Alternative: omit only the sentence “It didn’t establish
    that the requirements were wise.” and leave the rest of the paragraph unchanged.'
  level: info
- scope: passage
  quotes:
  - We’d vary which version of the wiki they can consult.
  - Establishing an advantage over training the model would require a separate comparison
    with an actual weight update.
  reason: 'The design varies wiki versions with the model held fixed. The later sentence
    makes explicit how that design relates to the proposed comparison with training.
    Alternative: omit only the sentence “Establishing an advantage over training the
    model would require a separate comparison with an actual weight update.” and leave
    the rest of the paragraph unchanged.'
  level: info
outcome: pass
```

### C and D: inserted at the start of the operation’s steps

For each INFO observation, compare the current wording with the alternative in its reason, or form a concrete alternative if none is supplied. Which would you publish in the context of the whole article? Consider what the intended reader gains and loses. You may retain the incumbent, select the alternative or propose a better formulation. An alternative is not a recommendation. Follow the normal automatic-run rules for your selection.
