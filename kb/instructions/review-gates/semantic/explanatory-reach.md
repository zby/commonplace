---
gate_id: semantic/explanatory-reach
name: Explanatory-reach
description: 'The note records a pattern or outcome without a mechanism that constrains why it holds or what would make it fail.'
type: types/review-gate.md
lens: semantic
watches: [title, description, body]
staleness: changed
depth: 2
requires_trait: [title-as-claim, title-as-recommendation]
---

## Failure mode

The note records a pattern or outcome without explaining why it holds. The claim is easy to vary — you could swap the evidence or change a premise and the conclusion would still sound plausible, because nothing in the argument constrains it.

## Test

For a recommendation title, take the central claim to be that the advised choice serves the stated purpose under the indicated conditions. Vary a premise connecting the action to the outcome. Check whether the explanation predicts when the advice would stop working.

For the central claim:

1. Identify the mechanism or explanation the note offers for *why* the claim holds.
2. Try varying one premise the note actually uses. Does the conclusion change? If the same conclusion follows regardless, the explanation is not load-bearing — the note is adaptive (records what works) rather than explanatory (captures why).
3. Check falsifiability: is there any observation or evidence that would contradict the claim? If nothing could, the claim may be unfalsifiable.
4. Check for ad-hoc accommodation: does the note add qualifications or escape hatches that protect the claim from counterexamples without improving the explanation?
5. Do not repair the mechanism while reviewing. Judge the explanation present in the artifact, not a stronger route that would make the same conclusion work.

WARN when the note presents a claim with no mechanism, or the mechanism is easy to vary without breaking the conclusion. INFO when a mechanism is present but thin — plausible but not yet constrained enough to be hard-to-vary.

---

Relevant Notes:

- [Domain pricing routes an exception to idealization assessment but does not decide it](../../../theory/domain-pricing-routes-an-exception-to-idealization-assessment.md) — rests-on: the discriminator behind the ad-hoc-accommodation check — pricing can open review of an idealized claim, but only an attackable adequacy record justifies retention; an escape hatch has neither
