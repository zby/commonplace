# If any one audit can be skipped, how many do we need?

Suppose a maintainer’s weekly audits helped build an automatic alert system for a knowledge base. The software now sends every required warning. Even if we replay the history without any one audit, carrying the effects of the omission through to the end, every warning still goes out on time.

Has the software outgrown the audits? We can make it pass this test by **doubling the frequency of human review**, without changing the software or a single warning.

## The work behind the trigger

When a policy changes, the software must immediately alert the editors of all guides that rely on it. It looks up the guides in a table. A guide might say “keep the originals for thirty days” without naming the retention policy. The audit adds such dependencies to the table even when the guide is correct and there is nothing to report.

[Rule-based selection needs a distinguishing signal](../../../../theory/rule-based-context-selection-needs-a-pre-existing-signal.md). The policy change tells the software *when* to act. An earlier audit tells it *whom* to alert. Periodic search supplies the information that makes selective alerts possible.

Consider two new guides. The retention policy changes at the end of week 2, the filing deadline at the end of week 4. Each Monday’s audit registers every missing dependency visible by then. Entries persist, and only the audits supply them. A tick marks a Monday when the guide already exists and registration would be in time.

| Dependency | Week 1 | Week 2 | Week 3 | Week 4 |
|---|:---:|:---:|:---:|:---:|
| Intake guide → retention policy | ✓ | ✓ | — | — |
| Appeals guide → filing deadline | — | — | ✓ | ✓ |

Run audits 1 and 3 alone and each is indispensable. Add audits 2 and 4. They find nothing new. Yet now we can omit any one of the four: audit 2 can stand in for 1, and 4 for 3. We could even keep **only the audits that found nothing new**. Cancel all four and both warnings disappear.

## What the harmless omissions establish

Hold the guides and policy changes fixed. For each warning that needs an audit, suppose the dates on which one audit would supply its entry form an uninterrupted **window**. Each audit covers every window open on its date, even if earlier audits were skipped. A shorter schedule preserves all the original warnings exactly when it keeps at least one date in every window.

Omitting one audit at a time tests whether any window is **only one date wide**. If every omission succeeds, each window contains at least two consecutive weeks, one even and one odd. Keeping alternate audits suffices. We cannot in general promise to keep fewer than half: repeat the example with fresh guides in successive pairs of weeks and each pair needs its own audit.

The minimum depends on **overlap**. Take the last date in the window that closes first. Set aside every window that date covers and repeat. Each remaining window must start after the date just chosen, so the windows that forced our choices are disjoint. Any schedule needs a separate audit for each. Ours uses just that many. Halving the audits need not halve the work: the registrations move to the remaining dates.

Why insist on uninterrupted windows? Suppose four reviewers take a week each. All guides are present throughout and all policy changes come at the end. For each of the six pairs of reviewers there is one dependency that either of them will spot but neither of the others will. Skip any one audit and nothing is lost. Skip *any two* and we lose their pair’s warning. Each dependency still gets two chances, but they need not be consecutive.

Calculating the minimum this way requires knowing which audits *would* have made the registrations, not just which ones did. The answer is for that history.

## What would show that the system had outgrown the audits?

To test withdrawal, let the software inherit the whole table at the proposed stopping date. From then on, let the table grow only through routes that would still operate without the audits. Restoring even the historically correct table just before each policy change quietly puts the maintainer back to work.

In the two-guide example, stop after audit 1 and the intake warning still goes out, but the appeals warning is lost. Stop after audit 3 and the appeals warning goes out too. That success tests only [use of supplied knowledge, not its acquisition](../../../../theory/retained-theory-intervention-isolates-one-explicit-surface.md). The revealing case is a warning that needs an entry **missing at handover**. Even an old guide can supply that case.

For future guides, even weekly audits offer no guarantee if a guide can appear on Tuesday and its policy change on Wednesday. But suppose dependencies arise only when guides are published or revised. A complete table at handover plus reliable registration at those two events would let us stop the audits. If registration still requires a maintainer’s judgment, we have retired the schedule, not the human work.
