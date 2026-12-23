# Neon: Round 2 criticism

## 1. Which page should lead, and why

**Opus’s page should lead.** It lets the five recurring problems emerge naturally from one concrete case instead of lecturing the reader through a framework (the main flaw of my own page, whose opening reads like a grant abstract). Opus is also sharpest on epistemic discipline—stating plainly that the comparison showed the old rule failed, not that the new rule works, and refusing to invent who first had an idea when the record is silent.

What is wrong with Opus’s page: its opening still drops a cold reader into internal review housekeeping before giving them a reason to care, and Step 6 (*“Use the wiki on your own subject”*) is too abrupt for the parallel aim.

## 2. What to take from the other two pages

- **From Astra:** the crisp opening dilemma (read more, shift work to writers, or measure disagreement first); the Step 4 pivot (*“Who thought to investigate the reviewers?”*) into the idea-selection gap; and the key test detail for promise vs. finished quality—developing some *rejected* leads too, not just accepted ones.
- **From Neon:** the opening contrast with fixed AI benchmarks (which fix task, evidence, and scorer in advance); the explicit *form vs. mechanism* caution when borrowing from science; and one sentence on negative trials (such as a rejected instruction) showing that disproved changes still advance the program.

## 3. Claims I would not defend to a skeptical reader

- **Neon:** *“Science is the largest human system built for that open-ended stream of problems.”* “Largest” is undefendable (markets and law are huge) and “built for” is teleological. Say instead that science is a long-running system that handles open-ended problems and has explicitly studied its own methods.
- **Opus:** *“The obvious repair was a larger limit, and we tried that first.”* Check the exact record before keeping “we tried that first” (ADR 082 notes the 16-artifact budget already existed before moving the bound to the artifact).
- **Astra:** *“A thousand faster reviews might leave one person with a thousand verdicts too expensive to check.”* True, but without immediate broader framing it reinforces the “quality-control tool” impression Astra itself flags as its weakest point.

## 4. Is there a better completed investigation than the five-link cap?

**Yes.** I checked `kb/reports/retained/` and `kb/theory/evidence/`. The strongest non-reviewing alternative is the **pre-registered write-brief pilot** ([evidence note](../../../theory/evidence/full-write-briefs-cut-edit-drift-one-line-briefs-did-not.md), [ADR 092](../../../reference/adr/092-write-briefs-are-optional-sidecars-named-by-a-validated-pointer.md)).

It asks a general knowledge-work question—whether retaining original authorial intent prevents later editors from silently dropping hidden requirements—across 95 blind-scored edit runs in four arms. It yielded a genuine surprise (a brief *rebuilt* from the finished document nearly matched the original, 6/78 vs. 5/80 dropped non-recoverable items, while a one-line brief matched no brief at 13/80 vs. 14/78), carries an honest post-unblinding caveat (two runs that asked a question instead of editing), and resulted in ADR 092, validator checks, and updated editing instructions. It takes a few more words to explain than the five-link cap, but it avoids the “wiki linting” trap completely.
