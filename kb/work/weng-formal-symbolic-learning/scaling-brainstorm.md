# What could make an apparent scaling advantage disappear?

On 2027-01-01 three independent readers considered the [scaling plan](./scaling-plan.md) before the first-comparison section was added. These are conjectures and proposed tests, not empirical findings. All three questioned whether the form of the retained program deserves credit for any advantage.

## Where to start

**Fable and Neon** would first ask how an investigator knows a new component cannot bypass an old rule. If every writer must go through a checked service, adding clients need not reopen the argument about what the service permits. But showing that every writer still goes through that service may require inspecting the whole system. Even when the check is cheap, the design of the service might deserve the credit, not the learning process.

**Astra** would first ask what a change preserves. A checked relation between two schedulers might carry an answer about some workloads from one version to the next without explaining either scheduler in full. Over many changes, the intersection of covered workloads could shrink to irrelevance.

**Decision:** compare these routes on the same sequence of revisions. Include a case where an old guarantee still answers a question about behaviour that now depends on a new capability. That case distinguishes a useful preserved answer from an easy answer about a part nobody changes.

## Rival explanations and probes

| Lead | What would distinguish it? |
|---|---|
| **The guard does the work** (Fable, Neon). A program and a fitted model behind the same mask may exclude identical outcomes. | Hold the mask fixed. Ask both what is impossible and why one permitted outcome rather than another occurs. Track how much of the growing question set requires reasoning about fitted decisions. |
| **History does the work** (Fable, Astra). A retained change may be easier to identify than a responsibility in the finished program. | Compare the same program with and without its development history. Give a fitted system comparable records of separately applied updates. Distinguish attribution of a past choice from proof that its effects persist. |
| **The learner protects inspectability by refusing useful changes** (Fable, Neon). | Compare accepted and rejected candidates. A second round of candidate selection could improve performance while invalidating a bound established for one round. Record the lost improvement and the cost of replacing the bound. |
| **The questions move** (Neon). A repair history can answer which edit addressed a known failure but not whether two repairs interact badly under noise. | Have maintainers and independent users specify questions separately. Follow both sets when adding capabilities. Track new questions as well as old ones. |
| **Readable patches come to behave like a fitted table** (all three). | Compare overlapping overrides with an equivalent consolidation into disjoint cases. Include the cost of proving equivalence. Add a misleading helper summary to test whether a clean-looking dependency graph actually warrants local reasoning. |
| **Exceptions overlap or accumulate** (Astra). | For 100 stages on the same records, each with a 1% exception set, the share satisfying every rule can be 99% or zero. Check which records reach each stage and the joint exception set before extrapolating from local rates. |
| **Growth changes access to knowledge** (Astra, Neon). A new note can displace an old exception from retrieval without contradicting it. | Compare supplying the same passages directly, using current retrieval and requiring inclusion of exceptions. Then vary surrounding instructions. Separate retrieval failure, interpretation failure and disagreement in the text itself. |

## Provenance

Same brief: offer new mechanisms, examples, comparisons, a reason learned code could become as opaque as weights, and a first note with its strongest objection. No external research. Both Workjig calls returned `answered`; IDs below are local references, not published evidence.

- Fable (`claude-fable-5-2`), Workjig sub-worker `1837b6007a83442c907f43b369061b4a`.
- Neon (`gemini-4-neon-high`), Workjig sub-worker `59759dea1fcb4a36b5f4af5d7ecb37bd`.
- Astra (`openai/gpt-6.3-astra`), fresh project worker session `01a2d164-eb9f-7700-8d54-99bf3171245d`.
