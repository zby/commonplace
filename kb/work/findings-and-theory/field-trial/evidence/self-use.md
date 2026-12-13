# L1 · Let a reader holding 02 find its worked repair

**Decision for the next guide:** replace just the First round lead `48 independent check vs different writer` with **`48 worked repair for 02: independent check vs different writer`**. Keep the existing batch link and leave the old map and bodies alone. Don’t backfill an index of every mention.

## Why test an old address?

I needed to decide whether putting a development in the newest batch was enough for someone returning to an earlier question. The unlikely lead was [Quotes C6](intake-zero.md#c6-test-upgrades-with-existing-content), listed as “upgrades,” not search. In `22b74fbdd:kb/reports/retained/quote-verification-migration/install-probe.json` the existing ingest survived installation but failed the quote check (lines 3–10, 106–107); after conversion it passed with the same warning count (126–132). That’s evidence about one installation, not this store. I borrowed the check: start with something the previous user already has and try the **next use**, not just opening it. [05](../bank/05-second-use.md) suggested checking maintenance cost but didn’t pick the old input.

## Walk in both directions

I actually found [48](../rounds/first.md) from the batch first. It sent me to [D1](development.md), whose last sentence explicitly says to keep the case with 02. So this was a reverse check with the destination known, **not** a blind retrieval failure.

- [02](../bank/02-repair.md) opens and asks what favors one repair over doing nothing. Its only link goes to the [original discussion](../../findings.md#reflection-under-weak-feedback), which poses that problem, not the later worked answer. I missed no file; what I couldn’t get from that path was the next question D1 supplies: which objection changes while the diagnosis and alternatives stay fixed?
- Searching `02` in [the guide](guide-three.md) and [map](map-two.md) returned only the original Repair row. Searching inside the first batch does recover 48, but also 47. **47 is the counterexample to indexing mentions:** it groups 02 with several others to distinguish reopening from endorsement. It doesn’t tell me whether a transcription check replaces a separate writer. I ignored the other numbers in that group because I needed that specific comparison.
- The nearest existing answer is 44’s advice to try labels before splitting. Here both headings already work. The missing label is *which previous question this case develops*. Someone already thinking about separate writers can use the current guide unchanged; that was my route.

## What the extra words buy

With the proposed line, `02` in the guide leads into First round → 48 → D1. I checked the payoff against [ADR 076](../../../../reference/adr/076-source-claim-grounding-is-a-promoted-skill.md): the decision credits code with independent verification; the rejected append alternative mentions an independent mutation owner. I would **not** treat a passing check as evidence that a different actor wrote the text. Nor would I add a second writer just because the two descriptions differ. The missing fact is whether separate authorship itself was required. That is more useful for choosing a repair than rereading the original question.

The cost is four extra words in one existing lead, no duplicate explanation. Drop the addition if returning readers use the case wording rather than the old number and already reach 48, or if the new wording diverts general repair questions to 48 when 47 would answer them. I established a missing lookup by number, not time saved or demand for such lookups.