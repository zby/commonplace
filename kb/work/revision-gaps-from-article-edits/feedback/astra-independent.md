# Independent assessment: Astra (gpt-6.3-astra, fresh Workjig worker)

Brief: [brief.md](./brief.md). Assessed `gaps.md` draft 1. Run: `kb/workflow-state/data/current/sub-worker/e061eae6056f4a078a811b8047a33a67`. Status `checkout-changed`: see the workshop log for the changed paths.

1. **G1 — Keep the narrower diagnosis.** `evidence/procedure-coverage-map.md` §§1–3 shows no routine check of what the reader knows on entering each section. The article contract already requires transitions, and friction found two weak transitions at 11:42 (`evidence/operator-requests-from-traces.md`, Automated and independent reviews). Distinguish incomplete coverage from absent detection. Test the added questions against those existing checks.

2. **G2 — Prioritize checking replacements.** `kb/instructions/cp-skill-edit/SKILL.md`, Save and validate, lacks a reader check. The traces document four validated edits in six minutes, but later coherence checks missed defects too (`f7563c9bb`). Replace “nothing rereads” with the specific procedural omission. Count the failure-case sequence as one episode when estimating benefit. Catching its first error might prevent two subsequent repairs.

3. **G3 — Preserve the purpose of an edit.** I checked both Git diffs. `6a946d65d` removed the skip instructions, while the gains remained (change ledger §2). `88d01292a` amended the brief and article together. The latter illustrates successful handoff. Ask about recording durable needs such as informed skipping when future edits could erase them. Leave the wording open under edit skill step 2.

4. **G4 — Separate two decisions.** The traces, What the operator said about the process, support repeated requests. The declined caveats show some restraint already. Ask what mistaken inference a qualification prevents before adding it. After heavy restructuring, read the whole argument in order. G2’s neighboring paragraphs cannot establish overall pacing.

5. **G5 — Change “cannot act” to “has no assigned pass.”** Coverage map §§1–3 allows additions and reassignment of collection findings. Test whether a collection warning reaches `readability-and-flow` despite its default routing to `narrow-overclaims`. A question can precede a concrete case while the abstraction follows it. Test that sequence before declaring a rule conflict.

6. **G6 — Keep only the formatting observation.** Change ledger §13 confirms four headings were removed while the table survived. Context-dependent quotes lack information. They provide no second case of excessive intervention. Try marking just the skippable passage first.

7. **G7 — Narrow to calibration.** Traces at 08:49 document one genre mistake. At 13:14 the editor correctly recognized an open research question. Editors receive the collection and brief. Catalog reviewers lack explicit purpose. Test whether naming the genre helps distinguish a conjecture from an unsupported assertion about current results.

8. **G8 — Separate spotting a gap from supplying an idea.** Change ledger §20 identifies a visible unexplained action in `7115d37df`. The outside reader supplied the retrieval framing. The five “no” judgments include the wholesale replacement of unknown origin and concern main changes. Ask fresh readers to distinguish missing explanations from optional extensions.

9. **Missing check — Compare distant statements of the same claim.** Change ledger §5 shows that the closing test already distinguished stalled inquiry from human help. G2’s local window misses that evidence. Compare a rewritten bet with its failure test even when both passages read smoothly.

10. **Strongest objection — Selection limits the inference.** `gaps.md`, What the evidence shows, counts accepted commits. The traces record no automatic revision run and one unknown origin. A reader check could plausibly catch the unexplained Sutton objection and the rebuttal to deleted wording. I would still expect substantial operator input on scope, new ideas and emphasis. Whether most needs required prompting remains unknown. Replay each relevant parent draft blind, including the December 30 version before the signpost. Compare generic rereading with the proposed checks on the same passages, including sound controls. Count useful findings, false alarms and fixes requiring author input separately.

11. **Priority by likely benefit per effort — `gaps.md`, G1–G8.** Rank G2 first, then G4’s whole reread and caveat test, G1’s trial, G3’s selective brief prompt, G5’s conditional editing move, G6’s small formatting trial, G7’s genre experiment and G8’s separate report. Defer redundancy changes until a gate actually cuts useful guidance. Drop routine Git archaeology under G3. It taxes every cut and cannot establish continuing intent.

12. **Proposed insertion in `kb/instructions/cp-skill-edit/SKILL.md`, Save and validate, before saving**

    Read the changed passage and its neighbors as someone who has never seen the conversation. What would that reader conclude? Check that references resolve, suppositions remain conditional, and each reply answers a question the current text raises. When rewording a claim, compare it with its examples and stated failure conditions elsewhere. Repair unintended differences within the agreed scope. If the repair requires a new premise or a choice between competing claims, flag that choice for the author.

13. **Premise — Test reader outcomes.** The traces at 11:50 on December 30 and 08:31 on December 31 support informed skipping in the article and attention guidance in the recombination note. They document human preferences across both formats. Neither comprehension gains nor agent performance was measured. Compare whether readers can identify what to retain after skipping and whether agents apply the note correctly with and without the cue.

