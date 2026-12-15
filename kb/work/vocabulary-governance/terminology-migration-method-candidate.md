# Terminology migration method candidate

This is a provisional method candidate extracted from the completed `prose` → `natural-language` migration. It is not yet an instruction. The first migration exercised it end to end. A second tested which steps mattered when a familiar word had competing meanings.

## Candidate shape

A terminology migration should probably:

1. anchor its scope and searches to a starting revision;
2. classify occurrences before replacing them, distinguishing the successor category, a more precise noun, a visibly lossy prototype shorthand, and deliberate preservation;
3. change the vocabulary-defining spine before dependent uses;
4. keep implementation decisions in a ledger that an independent session can reconcile against both the baseline and the result;
5. audit and explain residual uses instead of treating a zero search count as the completion criterion;
6. validate semantic, structural, and executable consumers separately from independent verification of the migration record.

The migration record must be large enough to make completeness and judgment inspectable, but its format and granularity remain open. The `prose` migration needed a full occurrence table and split batches because it crossed a large corpus and executable controlled-vocabulary surfaces. A smaller change may not.

## Evidence from the first full case

The natural-language terminology workshop classified and independently verified 1,903 occurrence rows. The method exposed problems that bulk replacement and changed-file validation alone would not have found:

- precise artifact nouns were sometimes better than either the old or new category name;
- `prompt` was exact for only a consumption-path case, not as a general alias for natural-language form;
- editorial uses of **prose** and historical terminology had to survive;
- a controlled vocabulary also lived in parser code, tests, fixtures, and generated data, where the first migration pass silently dropped recognized components;
- deterministic validation caught a title-length failure caused by wording expansion;
- independent verification found semantic and executable-surface leftovers, and a later whole-table pass found four further wording defects;
- the final broad search remained nonzero, but its survivors were classified and explainable.

The durable semantic claims have already moved into [representational form](../../theory/definitions/representational-form.md) and [load-bearing vocabulary collisions should be prevented or visibly scoped at write time](../../theory/vocabulary-collisions-prevented-at-write-time-not-read-time.md). This candidate retains only the procedural hypothesis that has not yet earned a prescriptive home.

## Second case: learning and improvement

The sweep distinguished retained changes to later behavior from improved capacity. The final inventory is in Git at `f85585ffa:kb/work/learning-and-improvement/` (baseline `f2155d84d`). It records 96 rewrites, 107 deliberate preservations and two decisions left to the operator. The operator retained the analysis field and delegated the tag wording to the theory-building workshop.

- **Scope and evidence.** Pinning the revision separated 180 tracked ingest assessments from seven concurrent additions. A section checklist and a ledger of candidate passages were enough to replay the edits. Recording every ordinary use or compound would have added work without helping that check.
- **Classification and residual search.** The same report can contain a source's terminology and Commonplace's judgment. A section-only search missed a judgment in Connections Found and another in a description. Check outside the expected section and revisit already matched lines for additional uses.
- **Independent review.** Replaying replacements and validating files did not catch two overbroad negatives: MemoryLACE and RuleMem changed later answers without revising their own policies or rules from errors. A fresh reader also found a missed contrast between mistakes and learning in a report without the expected section. A retained mistake can change behavior too. The review preceded the final corrections and did not verify every judgment.
- **Limits.** Changing the ingest instruction first removed a source of new conflicts, but the sweep did not test whether edit order mattered. No executable contract changed. This case cannot test whether the initial search found every generated or executable consumer.

Keep the method provisional. Classification, residual checks and independent review caught distinct problems. The cases do not establish a universal ledger size or verification procedure.

## Test on the next vocabulary shift

When another load-bearing vocabulary change is proposed—a future refinement of **symbolic** would qualify—read this candidate before planning the migration. Use it as a hypothesis, not a mandatory template, and record:

- which candidate steps prevented or exposed a real error;
- which steps added cost without changing the result;
- whether a full occurrence ledger was necessary, and what lighter evidence would have been sufficient;
- whether the initial scope found every executable or generated consumer before implementation;
- what the independent verifier found that execution-time validation did not.

After that comparison, decide whether the recurring core is robust enough for an instruction. Divergence should revise or reject the candidate rather than being forced into the first migration's format.

## Open questions

- What migration size or semantic risk justifies recording every occurrence?
- What is the minimum stable locator and evidence needed for independent verification?
- When should executable and generated consumers be in the initial scope rather than discovered by remediation?
- Which checks belong to execution-time validation, and which must remain independent verification?
- Is a second successful migration enough for promotion, or should promotion depend on recurrence of particular failure-prevention mechanisms?
