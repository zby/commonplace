---
gate_id: frontmatter/title-as-recommendation
name: Title as recommendation
description: 'A recommendation title leaves the reader unable to identify a concrete, contestable choice.'
type: types/review-gate.md
lens: frontmatter
watches: [title]
staleness: changed
depth: 6
requires_trait: title-as-recommendation
---

## Failure mode

The title names a topic, reports an observation or urges a result everyone wants without saying what to do.

## Test

Read the title as advice quoted in another note. What practice or perspective does it ask the reader to adopt? What plausible alternative would an informed reader consider? Judge the meaning regardless of grammatical mood.

PASS when the title communicates a distinct choice that a reader could follow or dispute. WARN when the reviewer has to supply the choice or rewrite the title to express advice. Leave the reasoning, conditions and evidence to semantic review.

## Example (fail)

- Improve the quality of generated rules
- Shorter checklists omit some requirements

## Example (pass)

- Test each required check by changing one fact at a time
- Reviewers should compare the two rules on the same cases
