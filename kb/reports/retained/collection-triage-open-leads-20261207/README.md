# Did collection triage find the two notes already recommended for maintenance?

The original procedure missed both notes. The revised procedure found and read both after following earlier workshop recommendations. Both runs also independently selected a third note, the maintenance catalogue.

| Comparison case | December 6 | December 7 |
|---|---|---|
| Build-time skill generation | Missed before reading | Found the proposal that treated generation as adopted and explained why redirecting its citation would preserve a false premise. |
| Deployment-time constraining | Missed before reading | Identified the acceptance test to preserve in a merger. Test the new rule while the other applicable rules are in force. Also flagged the tag head’s unconditional rollback claim. |
| Maintenance catalogue | Found both faulty recipes and the neighborhood review worth preserving | Found the same defects and asked who still uses the neighborhood review. |

Both runs used fresh GPT-6.2-Sol workers at medium effort, all 442 inventoried files in Theory at `1557e7a1b`, and a cap of 35 full-file reads. The workers could consult the earlier workshop recommendations. The three-case comparison and previous collection-triage outputs were withheld. The revision added a separate search of workshop recommendations and scope-relevant log entries, required the worker to account for each lead it found, and placed open leads ahead of stale-reference hits.

The original run shortlisted 30 files, inspected 25 of those, and left five pending. The repeat shortlisted 40, inspected 34, and left six pending. Both accounted for all 13 stale-reference paths. The repeat missed the first run’s separate finding about outdated index-orientation advice. One run per instruction on one checkout supports adopting the change to recover known recommendations. Its effect on discovery across the collection remains uncertain.

## Exact run records

The raw reports are tracked in the adjacent `captures/` directory. Paths inside them refer to the pinned checkout.

| Run | Report filename | SHA-256 of the instruction supplied |
|---|---|---|
| Original | `2026-12-06-1557e7a1b-sol-displaced-premises.md` | `db0d99a98f7dda9323d28469f478a3ed36ad3412bd22b9fe305e4029a93583be` |
| Repeat | `2026-12-07-1557e7a1b-sol-open-leads.md` | `218f4eb3dfce16c9f91f5f0a3381bc757d4f8e3d1bb12e0dd40b0c5b354e6b85` |

The original instruction is recoverable from `229382578:kb/instructions/triage-collection-for-maintenance.md`. The commit adding this report installs the exact repeat instruction at the same path.
