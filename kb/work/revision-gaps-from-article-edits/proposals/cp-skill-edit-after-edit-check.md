# Proposal: after-edit reader check in `cp-skill-edit` (revised after Experiment 2)

> **Pointer added 2027-01-02:** not supported, and experiment 4 is now complete; see gap 3 in [gaps.md](../gaps.md).

**Status:** **Weakened by Experiment 2 — full 97-word checklist withdrawn; hold single-clause option pending Experiment 4.**  
**Target file:** `kb/instructions/cp-skill-edit/SKILL.md` (`## Save and validate`)  
**Experiment 2 verdict:** **Do not advance** for both A (Astra) and B (Neon). Each scored 1/5 core hits (case 04 only) against 0/5 for baseline check 0—a net gain of +1, below the pre-registered threshold of +2.

## What Experiment 2 ruled out

- **Full multi-clause checklist (withdrawn):** Naming defect classes (`false parallel`, `unclear referents`, `problem-before-solution`, `suppositions stay conditional`, `compare with failure conditions elsewhere`) did not catch cases 03, 07, 08, 10, or 12 beyond the baseline. On unrelated defects, baseline check 0 already produced 25 valid findings vs. 25 (A) and 23 (B).
- **Distant-statement comparison clause (withdrawn):** Showed no gain on case 12 (all three checks made the same comparison unprompted) and likely caused A's sole false alarm on case 04.

## What remains open for Experiment 4

The only clause with a directional signal was **conversation residue** ("no sentence answers the operator or rebuts an earlier draft instead of the reader"), which produced the single gain on case 04 in both A and B. That is evidence from **one case**, tested on a fresh reader rather than the editing agent who holds the conversation.

**Disposition:** Withdraw the 97-word insertion. Do **not** adopt the single conversation-residue clause yet; wait for Experiment 4 (`intent` and `conversation` arms) to test whether conversation context changes detection. If the operator wants a minimal stopgap in `cp-skill-edit` before Experiment 4, restrict it to one provisional sentence:

> Before saving, reread the changed passage as a reader who has not seen this conversation and remove any sentence that answers the request or an earlier draft instead of the reader.

*(For heavy-edit flow rereads and caveat limits, see [`proposals/standing-instructions.md`](./standing-instructions.md).)*

## Strongest reason not to adopt (even the one-sentence stopgap)

A single hit on case 04 (where B's first item almost literally described the defect) could be run-to-run variation, and Experiment 2 did not test an editing agent whose context already contains the conversation that created the residue. Adding even one standing sentence to `cp-skill-edit` taxes every minor edit without replicated evidence that the editing agent will catch what it just wrote.
