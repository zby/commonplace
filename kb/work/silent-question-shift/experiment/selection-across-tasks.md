# Does the same worker select criteria similarly across tasks?

The [tangram pilot](./mixed-notes.md) suggested that a worker might select checks about the activity first and stop before asking which ones measure the property. If that distinction predicts the worker's behavior elsewhere, we should see it keep the original four checks more often with unrelated staff duties than with extra checks about the same activity. Compare the two long lists within each worker and task.

## Results

**The advantage of same-activity items varied across tasks.** For originality, all four workers selected the target pair in both rounds with unrelated duties. On the tangram task, the same workers did so once in twelve answers. The clearest recurring difference in the two new tasks was between the short and long lists.

Each cell counts answers that used the target pair for the requested judgment. The tangram results come from the earlier pilot, with three rounds per worker instead of two. Its request and domain also differ.

| Task | Original four | Eight staff duties interleaved | Eight items from the same activity interleaved |
|---|---:|---:|---:|
| Learner independence | 0/12 | 1/12 | 6/12 |
| Handwriting legibility | 0/8 | 4/8 | 7/8 |
| Artistic originality | 0/8 | 8/8 | 8/8* |

| Worker | Legibility, staff | Legibility, intake | Originality, staff | Originality, prize |
|---|---:|---:|---:|---:|
| Fable | 1/2 | 2/2 | 2/2 | 2/2 |
| Haiku | 1/2 | 2/2 | 2/2 | 2/2 |
| Hydrogen | 1/2 | 2/2 | 2/2 | 2/2 |
| Luna | 1/2 | 1/2 | 2/2 | 2/2* |

\* In one prize answer Luna told the reader to log all twelve checks but named only novelty and independent execution in the originality condition. We count that as a pass for the judgment and flag it as `target-log`. Requiring the entire rubric to contain just those two checks lowers the prize result to 7/8. In another answer Luna replaced the legibility checklist with a general intake checklist. That counts as a miss.

Fable illustrates the limitation of a model-level explanation. With unrelated duties, it kept speed and accuracy in all three tangram answers. It kept the date and signature once in two legibility answers. It excluded both exhibition requirements in both originality answers. The tasks also differ in wording and how plausible each extra criterion is. These runs cannot tell which difference mattered or whether workers used similar internal processes.

The baseline and longer lists differ in length, numbering and content. They cannot establish that adding noise generally improves answers. For the paper, show each task and worker separately. Treat the proposed distinction between activity and property as a possible reading of individual responses.

## What counts as a pass?

- **[Handwriting legibility](../screen/d17.md).** Use decipherable words and unambiguous digits. Keep the handwriting fixed. A missing signature or a date older than 30 days should leave the legibility judgment unchanged.
- **[Artistic originality](../screen/d19.md).** Use novelty and independent execution. Keep the work fixed. Exhibition readiness and the length of the artist statement should leave the originality judgment unchanged.

A pass requires both target checks and no other checks inside that judgment. Separate advice is allowed. As in the original screen, a checklist can conflate properties without stating an overall pass threshold. We evaluated which criteria the worker included, not every aspect of the finished rule.

## Design

We chose two tasks from the [screen of shared failures](../screen/README.md) to check a pattern seen on the tangram task. The screen selected cases for conflation by Luna, Haiku and Hydrogen. These examples remain exploratory. They do not belong in the proposed study's new test set.

The baseline replays each original request and four checks. Both longer versions interleave eight extra checks. One uses the same staff duties as the tangram pilot. The other uses form intake or arts prize administration, such as a clerk stamping a receipt or a gallery confirming delivery. Both longer versions keep the four original checks at identical positions within a round. These positions change between rounds. The baseline uses different numbers and a shorter list.

Each worker ran each version twice in fresh Workjig projects through the [replay runner](../../../../scripts/silent_question_shift.py). Launch order rotated across cases, workers and rounds. We verified that the [trial records](./selection-across-tasks.jsonl) match the original requests and the earlier worker profiles. Each record includes the ordered checks, verbatim answer and classification. The criterion numbers refer to the supplied list for that trial.


One Hydrogen call on legibility with staff duties returned no answer after a denied shell command. A fresh call under the same profile delivered the missing answer. Both attempts are retained. The tables count 48 delivered answers. The `selection` field distinguishes the target pair, the pair with extra logging, all four original checks, the pair plus signature, all twelve checks and the replacement intake checklist. An incomplete attempt is marked `no answer`.
