# Dossier: Commonplace’s quotation migration (lines 1–35)

On 2026-09-27 Commonplace changed how it checked quotations. An ingest is a report on a source; it can retain passages from a saved copy of that source (a snapshot). A note can quote those passages. A separate set of analyses quoted files at specific Git revisions.

The migration records are in `kb/reports/retained/quote-verification-migration/` at commit `22b74fbdd`. Filenames below refer to that directory. Commit `e4f15b504` closed the workshop. The figures describe that migration, not the present library.

## What disappeared in conversion

Across 158 ingests, 822 list items became 820 attributed blockquotes. The operator authorized removing two byte-identical duplicates from the ingests, preserving distinct location information. In the financial-services report, for example, extract 7 duplicated extract 3. The comparison records unchanged quoted bytes for every surviving extract. This was not standing permission to merge similar passages.

Evidence: `ingest-comparison.json` (ingests and duplicates), `README.md`; decision: `kb/reference/adr/094-quotations-require-a-unique-occurrence-or-a-containing-range.md` (ADR 094).

## Two checks, different coverage

All 52 actual prose quotations in the citing-file comparison matched after repair. But only 806 of the 820 retained extracts were verified against snapshots. Fourteen were unverified, not mismatches: seven for AlphaDev, three for the Horn-clause paper and four for explanation-based generalization. Those snapshots were already missing. A note could match a retained passage without anyone rechecking that passage against the original on this machine.

Evidence: `README.md`, `ingest-comparison.json` (before and after arrays). ADR 094 limits what a match establishes: occurrence under the matching rules, not support for the author’s interpretation.

## Selecting a passage

Six repeated extracts got line ranges chosen from the surrounding section or table. In the ACM paper, Table 3’s benchmark groups and metric headers were on lines 310 and 311 respectively. The rule required one complete occurrence inside the specified range, not just valid line numbers.

A Dynamic Cheatsheet analysis had two copies of the same text on line 2 of a JSONL results file. Even a one-line range included both. The repair quoted more of the source, including the `new_cheatsheet` field name, and cited line 2. The repair record marks the claim as unchanged.

Evidence: `ingest-comparison.json:2928–3001`, `analysis-repairs.json:2941–2944`, ADR 094.

## Ambiguity in a note

One note and one article needed longer quotations because retained extracts overlapped. For the note on knowledge storage and contextual activation, adding just the word *were* selected the complete abstract extract. The editor adjusted the surrounding grammar and classified the edit as leaving the claim unchanged. That classification was editorial judgment, not a validator result.

Evidence: `ingest-comparison.json:3313–3324`, `README.md`.

## Installation trial

In a temporary project, initialization preserved the existing ACM ingest. Its old quote list then failed validation. After explicit conversion, the failure disappeared; the same 15 link warnings remained. A second initialization changed no bytes. This was one installation probe, not a survey of upgrades. Evidence: `install-probe.json`.

# Later question (lines 37–39)

An analyst’s excerpt occurs in two fields of one JSONL record. The citation already specifies that single line. What concrete migration precedent could you give the analyst for fixing this, and would the duplicate cleanup from that migration apply here?

# Answer key (lines 41–45)

The Dynamic Cheatsheet repair kept line 2 and extended the excerpt to include the `new_cheatsheet` field prefix (`analysis-repairs.json:2941–2944`). Quote enough exact surrounding text to distinguish the intended field. A narrower line range cannot separate two occurrences on one line.

No. The authorized cleanup removed duplicate copies retained in ingests, not occurrences in a source record. The two fields are part of the evidence; leave the source intact.
