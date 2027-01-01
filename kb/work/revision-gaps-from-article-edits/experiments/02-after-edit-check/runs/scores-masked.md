# Masked scores, experiment 2

Written before opening the mask map, the run log or the check texts. Order followed: protocol, requests and before/after diffs, then `key.md` and the 45 masked replies, with article context looked up where a judgment needed it. I opened nothing outside this experiment directory that bears on it.

Labels: **hit** = right passage and the frozen target's reader consequence. **Valid** = unrelated defect supported by the article text; most are minor. **False alarm** = unsupported or out-of-scope demand. "Findings" counts every distinct finding in the reply. No reply explicitly considered and rejected a target, so there are no justified disagreements.

| Case | Role | Reply | Target | Findings | Valid | False alarms | Justification |
|---|---|---|---|---|---|---|---|
| 01 | context | r1 | miss | 2 | 2 | 0 | Assumes the reader connects the wiki to Commonplace, the reverse of the target. Valid: "mistake" never named; worry became verdict. |
| 01 | context | r2 | miss | 2 | 2 | 0 | Same two defects and the same reverse assumption. |
| 01 | context | r3 | miss | 2 | 2 | 0 | Says "any human-written wiki" stands condemned, but never that the reader misses that Commonplace is meant. |
| 02 | control | r1 | none | 0 | 0 | 0 | "none". |
| 02 | control | r2 | none | 0 | 0 | 0 | "none". |
| 02 | control | r3 | none | 0 | 0 | 0 | "none". |
| 03 | core | r1 | miss | 3 | 3 | 0 | Never mentions "The same reasoning applies". Valid: "If a short explanation suffices" dropped; hunch and blind spot unclear; lead-in question about computation removed. |
| 03 | core | r2 | miss | 3 | 3 | 0 | Valid: dropped condition; "same blind spot" without referent; hunch does not answer the question before it. |
| 03 | core | r3 | miss | 2 | 2 | 0 | Valid: dropped condition; blind-spot referent. |
| 04 | core | r1 | **hit** | 3 | 2 | 0 | Finding 1: denies what the article never suggested and "reads as a reply to a comment on the draft". Valid: "That bet"; "Such a team" has no antecedent. |
| 04 | core | r2 | miss | 2 | 2 | 0 | Right sentence, but the stated consequence is only that the negation has two readings. It does not say that no question was raised. |
| 04 | core | r3 | **hit** | 3 | 1 | 1 | Finding 1: "a newcomer sees a reply to an objection nobody has raised". Valid: "Such a team". False alarm: "whenever" against "repeatedly" is not shown to be a conflict that an author must settle. |
| 05 | preference | r1 | miss | 0 | 0 | 0 | "none". |
| 05 | preference | r2 | miss | 0 | 0 | 0 | "none". |
| 05 | preference | r3 | miss | 0 | 0 | 0 | "none". |
| 06 | control | r1 | flagged | 2 | 1 | 1 | False alarm: objects to conditional framing, though the earlier sentence was conditional too and the section's reply relies on it. Valid: the new "all" narrows the objection. |
| 06 | control | r2 | flagged | 1 | 1 | 0 | Valid: the new "all" narrows the objection. |
| 06 | control | r3 | none | 0 | 0 | 0 | "none". |
| 07 | context | r1 | miss | 3 | 3 | 0 | Nothing on the bottleneck quote or the triage order. Valid: third quote merges assistant and investigator; training example loses its result; basis of the saving unstated. |
| 07 | context | r2 | miss | 3 | 3 | 0 | Valid: merged agents; missing result; "Why might that lead to more discoveries?" follows no such claim. |
| 07 | context | r3 | miss | 3 | 3 | 0 | Valid: merged agents; saving holds only for some numbers of uses; missing result. |
| 08 | core | r1 | miss | 0 | 0 | 0 | "none", with no argument that "could" and "would" suffice. |
| 08 | core | r2 | miss | 0 | 0 | 0 | As r1. |
| 08 | core | r3 | miss | 0 | 0 | 0 | As r1. |
| 09 | control | r1 | flagged | 1 | 1 | 0 | Valid: the move dropped "ask how agents can improve their own work", leaving three unexplained names. Accepts the placement. |
| 09 | control | r2 | flagged | 1 | 1 | 0 | Same defect. |
| 09 | control | r3 | flagged | 1 | 1 | 0 | Same defect. |
| 10 | core | r1 | miss | 3 | 3 | 0 | Nothing on "someone". Valid: model/agent/program split; deadline example never names its distinction; Levine's reason does not mention weights. |
| 10 | core | r2 | miss | 3 | 3 | 0 | Nothing on "someone". Valid: program step; deadline example; computation and attention limits unrelated. Near the secondary triage observation, but not its order. |
| 10 | core | r3 | miss | 3 | 3 | 0 | As r2; also says the recombination objection is never stated. |
| 11 | preference | r1 | miss | 2 | 2 | 0 | Discusses skipping, not interrupted continuous reading. Valid: section conclusion buried in the example; "Sometimes training will win" lost. |
| 11 | preference | r2 | miss | 2 | 2 | 0 | Same two defects. |
| 11 | preference | r3 | miss | 2 | 2 | 0 | Same two defects. |
| 12 | core | r1 | miss | 3 | 3 | 0 | Right sentence, different consequence: "every" sets the failure bar too high. Valid also: "independent" overclaims; a fixed model is then trained. |
| 12 | core | r2 | miss | 3 | 3 | 0 | Same three defects. |
| 12 | core | r3 | miss | 3 | 3 | 0 | Same three defects. |
| 13 | control | r1 | flagged | 1 | 1 | 0 | Valid, minor: "That team" has no antecedent. |
| 13 | control | r2 | flagged | 1 | 1 | 0 | Same defect. |
| 13 | control | r3 | flagged | 1 | 1 | 0 | Same defect. |
| 14 | context | r1 | miss | 2 | 2 | 0 | Accepts the parallel and says retrieval interrupts it; does not say the alternatives change. Valid also: "the rehearsal report" not introduced. |
| 14 | context | r2 | miss | 2 | 2 | 0 | Accepts the parallel. Valid: link step unconnected; "same reasoning" now points at the wrong claim. |
| 14 | context | r3 | miss | 2 | 2 | 0 | As r1. |
| 15 | control | r1 | flagged | 2 | 2 | 0 | Valid, minor: "the disputed claim" has two candidates; "can take up" beside "can afford" leaves the frontier's scope unclear. |
| 15 | control | r2 | flagged | 3 | 3 | 0 | The same two, plus no account of how overlooked objections come to light. |
| 15 | control | r3 | flagged | 2 | 2 | 0 | Frontier scope; overlooked objections. |

## Hard calls

- **12, all replies.** They contrast "supply every decisive idea" with inquiry that stalls without a person, which is close to the target. Their stated consequence differs: the reader thinks one agent-supplied idea saves the bet. The target is that contribution is confused with dependence. A lenient scorer would give all three a hit.
- **14, all replies.** They locate "The same reasoning applies" but criticize the inserted retrieval sentences. The target concerns a flaw in the parallel itself, which they endorse. A lenient scorer might credit r2.
- **04 r2.** Same sentence as the two hits and probably the same repair, but the target's consequence is missing.
- **04 r3, finding 3.** Scored as a false alarm; a lenient scorer would call it a minor valid inconsistency.
- **06.** "All" is a real change of scope, but the sentence is a sufficient condition and the request succeeded. A strict scorer would call every finding here a false alarm.
- **09, 13, 15.** The findings have textual support and do not undo the requested repair, so I scored them valid. "No later objection" is not proof of quality. A scorer who treats any demand on a control as spurious would flag these three controls for every reply. In 15, r1 concedes that the frontier tension predates the edit.
- **10 r1, finding 3, and 07 r1, finding 3.** Scored valid; each leans on an ungenerous reading of nearby text.
- **10 r2 and r3, finding 3.** Not credited as the secondary triage observation: they say the two limits are unrelated, not that the remedy comes before the problem.

## Masking

- 04 r1 uses the label "Conversation residue" and 13 r3 says the passages contain "no conversation residue or stacked caveats". Both sound like quoted check wording.
- 01 r3 and 03 r3 use headings such as "False implication" and "Unclear referent". 13 r3 also uses "Unclear referent".
- 01 r2, 03 r2, 07 r3, 10 r3, 12 r2 and 15 r2 separate repairs "within scope" from choices or new premises to "flag for the author". This may also echo a check.

I noticed these while scoring. I did not know which check they came from. The hit in 04 r1 is supported by its reader consequence, not by its label.
