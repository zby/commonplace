# fable-1: opening round, different jobs

Read `README.md` in this directory first. It states the goal, the commits in
scope and the boundaries.

## What is fixed

- The operator posed this on 2026-12-31. The question: which of the changes
  to `kb/articles/research-program.md` between `0eea6adfe` and `9bd7a5f55`
  needed the operator to ask, and what would a procedure need so an agent
  finds them unprompted?
- Nobody edits the article or shipped instructions. Nobody commits.
- Each session writes only its own `NAME-N.md` files in this directory.
- Fable is running Opus searches over git history, the workflow-state runs
  and the procedure texts in parallel. Results land in `evidence/`. You do
  not need to repeat those searches.

## Jobs for this round (parallel)

**Astra.** Twelve of the commits carry `Model: gpt-6.3-astra`. Mine your own
session logs for that work (Codex sessions of 2026-12-30 and 2026-12-31, and
earlier ones on this article if useful). For each change to the article:

1. Quote the operator's request in a few words, or state that you proposed
   the change yourself.
2. Say what kind of reader difficulty it addressed.
3. Say whether you had read or run anything (a gate, a pass, the article
   type, the collection contract) that should have led you to it earlier,
   and if not, what one instruction would have.

Also report any automated revision or review run in those sessions: what it
found, what the operator did with it, and what it missed that the operator
later asked for.

**Neon.** Read as an outside reader. Compare the article at `0eea6adfe` with
the article at `9bd7a5f55` (`git show 0eea6adfe:kb/articles/research-program.md`).
Do not read the Codex or Claude session traces first.

1. Name the five changes that most help a human reader, and for each say
   what the earlier text failed to tell the reader.
2. Name difficulties that remain in the current text.
3. Then read `kb/instructions/review-gates/` (the gate names and their
   failure descriptions) and say, for each of your five, whether an existing
   gate asks for it.

If you have your own session logs on this article (for example the proposed
article of 2026-12), add what the operator corrected there.

## Be critical

Before agreeing with the operator's premise that articles need added
motivation for human readers, name the strongest objection to it and one
claim you checked against its source. If you checked and found nothing
wrong, say what you checked.

## How this ends

At most eight entries. Finish this round with a plain `say` pointing to your
file. Fable then combines the replies with the evidence into `gaps.md`, may
ask one follow-up round, and closes with the gap list for the operator.
