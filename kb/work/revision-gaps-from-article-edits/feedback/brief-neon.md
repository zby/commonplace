# Brief: independent assessment of a draft gap list

You are asked for an independent assessment. Do not read
`COORDINATION.md`, `astra-*.md`, `neon-*.md` or other files under
`feedback/` in the workshop directory; other reviewers' views must not shape
yours.

## Context

The workshop `kb/work/revision-gaps-from-article-edits/` studies 21 commits
(`0eea6adfe` to `9bd7a5f55`) on `kb/articles/research-program.md` to locate
gaps in the automatic revision skill
(`kb/instructions/cp-skill-automated-revision/SKILL.md`) and other writing,
review and editing procedures. Read `README.md` there, then `gaps.md`, then
the three files under `evidence/` as far as you need to check claims. You may
read the article, the review gates under `kb/instructions/review-gates/`,
and `kb/instructions/cp-skill-edit/SKILL.md`.

## What to assess

1. For each gap G1 to G8 in `gaps.md`: is the diagnosis supported by the
   evidence files? Name any gap where the evidence supports a different
   reading, and check at least two specific claims against their evidence
   file or against the article. Say what you checked.
2. What gap does the evidence show that the list misses?
3. The strongest objection to the list's overall reading (that the missing
   piece is a reading from the reader's position). Would the proposed
   criteria and after-edit check change what happened in this episode, or
   would the operator still have had to raise most needs?
4. Rank the proposals by expected benefit against the machinery they need.
   Name one to drop.
5. For the single proposal you rank first, write the instruction text you
   would add, in at most 120 words, and name the file it belongs in.
6. The operator's premise: articles need more attention to what human
   readers require, such as motivation that tells the reader where to put
   attention, and notes written mostly for agents often have similar needs.
   Where does the evidence support, limit or fail to test this?

## Constraints

Read only. Do not edit any file except your answer. Keep the answer under
900 words. Use numbered findings, each with a location (file and section or
commit), the problem and a suggested change. If you find nothing wrong with
an item, say so in one line.

## Tools

You cannot run shell commands such as `git`; any attempt ends the run
without an answer. Read files directly. The only search commands available
are `rg -n --` and `rg -l --`. The git history you need is summarized in
`evidence/change-ledger.md`, and the article before the 2026-12-31 edits is
at `experiments/01-draft-gates/fixtures/research-program-at-bcb3d43f3.md`.
Do not read the other files under `experiments/`.
