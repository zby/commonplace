# Does an editor preserve the requirement a brief names?

**Proposed design, 2026-12-13. No runs yet.** The decision is whether to test a tool that selects requirements to show an editor. The [archived comparison](./reanalysis.md) suggests a reason to try. Editors kept a section near its original length in both runs with the original brief and missed that requirement in both runs with a reconstructed brief. Many details changed together, so we still need to isolate what naming the requirement does.

## Predictions

If naming a requirement protects it specifically, swapping the named requirement should shift which one survives. If equally detailed briefs merely induce equal care throughout the document, neither requirement should benefit systematically from being the one named. Both effects could coexist.

A swap has another possible explanation. Emphasizing one requirement could hurt the other without improving the named one. Two additional conditions help distinguish these possibilities.

## Four briefs for the same edit

Every brief has the same opening and two slots. Each slot contains either a target reminder or a reminder of comparable length and specificity about an unrelated, already explicit requirement. Use the same alternative each time a slot omits its target. The names below describe which targets appear.

| Condition | Slot 1 | Slot 2 |
|---|---|---|
| Neither | Alternative 1 | Alternative 2 |
| A only | A | Alternative 2 |
| B only | Alternative 1 | B |
| Both | A | B |

For example, ask an editor to shorten a service guide by a quarter while keeping it usable. Suppose the guide includes an exception for weekend requests and the reason a manual fallback exists. A says “Keep the exception for requests received on weekends.” B says “Keep the reason for offering a manual fallback.” The alternatives might preserve a required heading and a contact address already marked mandatory. A scorer checks separately whether the exception still applies and whether the reason is still explained. A mention of the fallback alone fails B.

These are replacements. Even the neither condition supplies a detailed brief. A benefit here would support choosing what to put in limited space. Estimating the effect of supplying any brief at all requires a separate comparison.

## Freeze before collecting results

- Select 12 fresh documents with one realistic editing request each. Reserve the historical pilot for design. Each document must already satisfy two distinct, compatible requirements whose importance the editor cannot infer from the supplied guidance. The request must put both at risk without naming either. Exclude cases where satisfying one entails the other.
- Have two readers independently check the starting text against both scoring rules. Record the supporting passages, what would count as loss, and why the request can still be met with both preserved. Resolve disagreements or replace the document before assignment. Freeze the eligible set, exclusions, documents, requests, four briefs and scoring rules with checksums.
- Randomly label the two requirements A and B per document. Match the alternatives to their slots in length and specificity. Check that they neither reveal the targets nor compete directly for the same passage. Reverse slot order for the second repetition in all four conditions.
- Fix one model version, harness, editing instructions, tool access and per-run budget. Within each document and repetition, randomly order the four conditions using a recorded seed. Run fresh isolated sessions with only the assigned packet. Keep the original commission, other conditions, scores, previous runs and version history inaccessible. Save the mapping from anonymous output IDs to conditions separately until scores are final. Save outputs separately from the KB.
- Budget 12 documents × 4 conditions × 2 repetitions = **96 editor calls**. Have two independent readers score each output using the original text, request and full scoring rules. Withhold the brief and assignment. A third reader resolves disagreements. Record usage and elapsed time by document and condition. Treat this as a feasibility study. The historical scores do not establish power for this new contrast.

## Score and decide

Score A, B and both alternatives separately. For the primary outcome a requirement scores 1 if the editor delivers an edit that satisfies the request and preserves the requirement, and 0 otherwise. Record clarification, refusal and incomplete delivery separately. They score zero for delivery and remain unscored for textual loss. Report preservation among completed compliant edits as a sensitivity check. If the two analyses disagree on direction, leave the mechanism open. Preserve partial outputs. Retry an infrastructure failure once with the same packet in a fresh session. If a cell remains missing, mark the comparison incomplete.

For each document, average each score across the two repetitions. Then calculate two differences.

- **A advantage** = A's score with A only minus A's score with B only.
- **B advantage** = B's score with B only minus B's score with A only.

Average those two differences for the document. Average the 12 document results with equal weight. An editor who always preserves A and loses B scores zero on the comparison. An editor who always keeps just the named target scores one, even though both briefs lose one requirement.

Show each document's result, both directional averages and the range of overall averages obtained by leaving out one document at a time. For a randomization check under the sharp null that swapping A only and B only changes no outcome, exchange those two assignments independently within each document and repetition. Compare the observed average with all 2²⁴ possible signed averages, counting ties in the upper tail. This check concerns the assigned packets. It gives no population guarantee.

**Proposed decision rule.** Pursue a separate transfer test if both directional averages are positive, the one-sided randomization probability is at most 0.05, and both checks below show positive gains on both targets. Otherwise report which condition failed. A sparse or imprecise result leaves the explanation open.

1. Compare A only with neither on A, and B only with neither on B. Require positive average gains for both. If the swap advantage comes only from damage to the other requirement, selective protection has little support.
2. Compare both with B only on A, and both with A only on B. Require positive average gains for both to claim the benefit survives a second reminder. A reversal suggests competition or a change in what the alternatives do.

Also check losses on the alternatives and on the unnamed target. Report any tradeoff alongside the gain. A benefit for the named item alone cannot justify adopting a selector that increases total losses.

## Test transfer separately

If the first study warrants it, use fresh documents and randomly vary both the selected reminder and its location. Compare A only with B only in a separate brief and in the edit request, moving the same text and holding the rest of the packet fixed. Retain the brief conditions as a concurrent comparison so a change of documents cannot by itself explain a difference between locations.

A positive advantage in both locations would support testing selection across those two delivery paths. A clear advantage confined to the brief would narrow the proposed use. If neither shows the original advantage, investigate replication before attributing anything to location. Freeze the new sample and decision rule separately. This second study is outside the 96 calls.
