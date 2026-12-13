# L4 · Was anything lost, and would that pick a repair?

**Inference:** Keep [46 and 47](../rounds/first.md) as separate questions, not a shared category. In the tag case we can prefer a change without knowing why readers searched. In the review case we can locate a restriction without knowing which limit to choose. Neither answer is a prerequisite for the other.

## Tag lookup · a search can be correct use

**Record.** [ADR 140, Context and alternatives](../../../../reference/adr/140-tag-heads-are-selective.md) reports the operator saw agents checking membership anyway. A previous check had caught an omission. But what exactly did the shortcut deliver? At `86a676035^`, under `kb/`:

- `instructions/cp-skill-connect/SKILL.md:63` required searching sources even with a complete head. `types/tag-readme.md:53` counted membership in a linked tag, not a visible link to the member.
- `tags/learning-theory-README.md:4,23` was marked complete and linked the selective `tags/agent-memory-README.md:8,20`. The latter pointed to `theory/agent-memory-requirements/README.md:16`, which finally linked `create-memory-directly.md`. That note carried both tags (line 4); no tag head linked the file directly.

**Inference, 46.** Don't strengthen the skip instruction on this evidence. A reader could understand the mark perfectly and still need to enumerate members. The mark certified coverage through another tag, not enumeration on the pages read. This is a concrete rival to ignoring the mark, not a reconstruction of any observed reader's motive. We'd need the destination and requested result of the actual lookup to distinguish them.

**Inference, 47.** Retiring the promise needn't wait for that diagnosis: the collector already answered exact lookup, and retirement avoided maintaining coverage while preserving the picks (`86a676035`, commit message). The old check's success matters if detecting editorial omissions remains a goal; the collector alone doesn't enforce that. Retirement did not itself justify widening membership to sources ([ADR 141, Context](../../../../reference/adr/141-list-tag-members-by-collection.md)).

## Grounding reviews · the same comparison can do two jobs

**Record.** In the [paired assay, outcome and repeat tables](../../../../reports/retained/a-five-link-cap-missed-four-grounding-findings-in-twelve-reviews.md), jobs 8207, 8225 and 8234 opened all three artifacts and returned PASS, WARN and WARN. The last used the original cap. Four other differences appeared with 6–16 artifacts opened. On one of those notes even the repeat opening six passed; the fourteen-artifact read failed (8233 vs 8223).

**Inference, 46.** Don't charge all five differences to blocked reading. Even identical counts with full coverage leave interpretation or reviewer variation live. Conversely, fourteen opens don't tell us which passage mattered or that fourteen were necessary. Opening a file isn't observing the distinction.

**Inference, 47.** The same observations challenge five and favor sixteen over five for *permitting* the observed reads. No second dataset is logically necessary for that comparison. They don't show that imposing sixteen reproduces the findings or beats no cap. [ADR 079, Decision and alternatives](../../../../reference/adr/superseded/079-grounding-reviews-budget-sixteen-distinct-linked-artifacts.md) added a population percentile and attention cost to choose an interim limit. [ADR 082, Decision 5](../../../../reference/adr/082-grounding-is-bounded-on-the-artifact-by-unquoted-sources.md) instead priced ease of rechecking and used an eight-note conformance trial. Its five counts unquoted sources, not reader openings. The missed findings alone wouldn't select that change.

## Prototype catalogue · no demonstrated failure to repair

**Record.** [Replay, arguments and counts](../../../../reports/retained/collection-prototype-catalogue-replay.md): all six explicitly prompted about substitution named the directory yet recommended keeping the catalogue. Reviewers argued it could distinguish experimental from ordinary templates. Nobody compared authors' choices with and without it.

**Inference.** For those six, 46 rules out failure to find the alternative, then runs out: interpreting the directory may be worth upkeep. Under 47, scoring agreement with retirement tests reproduction of the operator's choice, not author benefit. Don't restore the guide on unanimity or label disagreement a retrieval defect. Fewer mistaken template choices at acceptable upkeep would favor restoration; the replay didn't measure either.

## Proposed edits only

- **46:** Prepend “What would correct use look like here? Could it produce the apparent miss?” Then keep the diagnostic prompts. [End-to-end access](../../../../theory/knowledge-access-architecture-must-be-evaluated-end-to-end.md#access-is-not-the-requested-result) already separates exposure, use and benefit.
- **47:** Replace “need different evidence” in the heading with “ask different questions.” Add “Can the same observation also favor this option over a named rival, for the result we care about?” [Candidacy versus verdict](../../../../theory/candidacy-evidence-licenses-escalation-not-acceptance.md) already excludes acceptance on mere nomination. Keep the evaluator example as a practical test, not a demand for a second study.
