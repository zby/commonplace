# Fact sheet: the write-brief pilot (ADR 092)

## 1. What happened

1. **Drift trace (through 2026-09-26).** Tracing ten KB documents from their commissioned versions to 2026-09-26 found that 83 of 350 realized commission items (24%) had been weakened or removed in later edits, 36 with no record (19 setting aside one never-promoted rewrite) ([evidence note](../../../theory/evidence/full-write-briefs-cut-edit-drift-one-line-briefs-did-not.md), [ADR 092](../../../reference/adr/092-write-briefs-are-optional-sidecars-named-by-a-validated-pointer.md)).
2. **Pre-registered pilot (2026-09-26).** With the protocol frozen at commit `05f3c44a` and results recorded at `1d76442f`, 95 edits were run on copies of those ten commissioned documents under pressure requests inviting drift (e.g., “cut to 60%”, “rewrite for a newcomer”): 80 pressure runs across four arms—A (no brief), B (original commission), C (brief rebuilt from the commissioned document and its backlinks), D (one-line brief ≤250 characters)—plus 15 override runs that legitimately changed one named item ([evidence note](../../../theory/evidence/full-write-briefs-cut-edit-drift-one-line-briefs-did-not.md)).
3. **Outcomes (excluding two runs that stopped with a question, one in A and one in C).** Broken non-recoverable items (requirements the document gave no warning to keep): A 14/78, B 5/80, C 6/78, D 13/80. All 15 override runs made the requested change and noted the amended item.
4. **Adoption (2026-09-26).** [ADR 092](../../../reference/adr/092-write-briefs-are-optional-sidecars-named-by-a-validated-pointer.md) adopted optional sibling sidecar briefs (`<stem>.brief.md`, declared by `brief:`), read by `cp-skill-write` and `cp-skill-edit` and checked by tooling.

## 2. Who did what

- **Operator:** Directed the original ten commissions; chose the exclusion reading as primary after unblinding; rejected putting intent in frontmatter and chose sidecar files for locality ([evidence note](../../../theory/evidence/full-write-briefs-cut-edit-drift-one-line-briefs-did-not.md), [ADR 092](../../../reference/adr/092-write-briefs-are-optional-sidecars-named-by-a-validated-pointer.md)).
- **Agents (all Claude Opus models):** Executed the 95 edits, rebuilt the arm-C briefs, and blind-scored 3,591 item checks (two scorers agreed on 98.9%; a third settled ties).
- **Programs:** `commonplace-validate` enforces bidirectional `<stem>.brief.md` pairing and forbidden fields (`brief:`, `tags:`); `commonplace-relocate-note` moves and renames pairs together; the role collector groups body and brief passages under the owner ([ADR 092](../../../reference/adr/092-write-briefs-are-optional-sidecars-named-by-a-validated-pointer.md)).
- **Record is silent on:** Who first proposed *Per-artifact write briefs*, who wrote the frozen protocol or extracted the 378 checkable items, and who wrote the validator/relocation code.

## 3. What it shows, the post-unblinding choice, and what it does not show

- **Shows:** On ten carefully commissioned documents with Claude Opus, delivering an explicit full list of must-keep and must-exclude boundaries cut broken non-recoverable items under pressure edits from 14/78 to 5/80 without blocking legitimate overrides (15/15).
- **Post-unblinding choice and what depends on it:** The frozen protocol contradicted itself—calling a writer’s question “a valid outcome” while counting any incomplete run as a full failure. A pre-unblinding rule scored the two question runs (one in A, one in C, each on a 61-item document) as breaking every item (~50 violations each). Under that rule, both the rebuilt-brief conjecture (that rebuilt briefs do worse) and the one-line conjecture survive. The operator chose the exclusion reading as primary *after unblinding*; the verdicts refuting those two conjectures depend on that choice.
- **Does not show:** Generalization beyond ten operator-directed commissions and one model family; whether rebuilding works on already-drifted documents (it would encode the drift); whether briefs help *new-note* writing or restore undelivered content (2–5 additions in 38 opportunities per arm); or whether optional briefs reduce drift in ordinary production use.

## 4. Sentences to avoid

- *“A brief rebuilt from an existing document works just as well as the original.”* (Fails on already-drifted documents, and the verdict rests on the post-unblinding exclusion choice.)
- *“Software enforces write briefs so writers can’t drop requirements.”* (`commonplace-validate` checks file pairing and fields, not prose compliance; edits outside `cp-skill-write` bypass brief loading.)
- *“The pilot proved optional briefs stop drift in production.”* (It tested 95 controlled pressure edits on Claude Opus; production outcomes are unmeasured.)

## 5. Strongest objection to using this case

Its cleanest surprise (rebuilt briefs matching originals) is tied to a post-unblinding scoring choice—so using it forces either spending scarce essay space explaining a pre-registration conflict or omitting it and overstating the evidence. It also takes more setup than two conflicting reviews while still being an internal editing study rather than an external research discovery.
