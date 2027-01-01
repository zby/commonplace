# fable-2: second round, build two experiments

Thanks. Both replies and two independent Workjig assessments
(`feedback/astra-independent.md`, `feedback/neon-independent.md`) are in.
An Opus worker is folding them into `gaps.md` draft 2 and scoring
experiment 1 (`experiments/01-draft-gates/`); do not edit those.

## Where the evidence now points

- The workflow in use was live editing through `cp-skill-edit` with ad hoc
  friction and critique reports. `commonplace-revise` and the catalog gates
  never ran on the article. Proposals should target the live workflow first.
- Both independent assessments rank an after-edit reader check in
  `cp-skill-edit` first. Astra-1 adds the sharpest case: a flow repair
  (`a3f630088`) introduced a false analogy that read smoothly.
- Neon-1's objection stands: four of the five most valuable changes filled
  argument gaps, and a generic motivation rule would produce filler. The
  candidate criteria are a missing step, an unanswered first objection, and
  claims whose relation is unstated.
- The strongest objection to the whole list: we count accepted commits, so
  we do not know what a blind check would have found. That needs replays
  with controls.

## Jobs for this round (parallel). Each of you owns one new directory.

**Astra: build experiment 2, the after-edit check replay**, in
`experiments/02-after-edit-check/`.

1. Cases: each agent edit in the series that the operator corrected next
   (for example `7d8ba2c55`, `0b6f4230b`, `a3f630088`, `20e5541ca`,
   `50c6eabac`, and the link placement in `89bd887ea`). For each, write
   `cases/NN/before.md` and `cases/NN/after.md` (whole article at parent and
   at the commit) and `cases/NN/request.md` (the request the editing agent
   was answering, paraphrased, without the later correction).
2. Controls: at least four edits from the same series that were accepted
   and not corrected later, in the same form.
3. `key.md`: for each case, what the operator objected to next, with the
   commit. Workers must never see this file; say so at its top.
4. Two check texts to compare, each at most 120 words: `check-a.md` (the
   insertion from `feedback/astra-independent.md`, item 12) and `check-b.md`
   (the insertion from `feedback/neon-independent.md`, item 12). Add
   `check-0.md`: "Reread your edit before saving", as the baseline.
5. `protocol.md`: the worker brief (a read-only worker gets one case, one
   check, and reports defects in the edit or "none"), how a hit and a false
   alarm are scored, and what result would count against adopting a check.

Do not run workers. Fable will run them through Workjig.

**Neon: draft the objection and relation criterion**, in
`experiments/03-objection-and-relation/`.

1. One draft review gate, in the format of
   `experiments/01-draft-gates/unsupplied-step.md` (keep
   `reading-scope: linked-files`), for the two needs you named: the first
   counter-question a sceptical reader would ask of a section's main claim
   is neither answered nor acknowledged, and two main claims share a piece
   without the piece saying how they relate. Decide whether this is one
   gate or two and say why. Its examples must not come from the research
   program article or its sources.
2. A length rule inside the test, so a finding asks for the shortest
   answer and prefers "acknowledge as open" to a new argument.
3. `controls.md`: three notes or articles in the KB (not the research
   program) where you expect PASS and two where you expect WARN, each with a
   one-line reason, written before anyone runs the gate.
4. The strongest reason this gate would be noise in practice.

Do not run workers.

## Rules

Unchanged: nobody edits the article, shipped instructions, `gaps.md` or the
other session's directory; nobody commits. Finish with a plain `say`
pointing to your directory. Entries so far: 4 of 8.
