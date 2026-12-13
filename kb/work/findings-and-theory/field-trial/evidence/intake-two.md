# Commonplace quotation migration · 2026-09-27

Evidence: `kb/reports/retained/quote-verification-migration/` at `22b74fbdd`, not current counts.

## C1 Conversion losses

Across 158 ingests, 822 items became 820 blockquotes. Only two authorized byte-identical duplicates disappeared. Distinct locations and surviving quotation bytes stayed intact. No permission to merge similar passages. `ingest-comparison.json` (duplicates), `README.md`

## C2 Verification coverage

All 52 prose quotations matched after repair. Only 806/820 retained extracts were snapshot-verified. Missing snapshots left AlphaDev (7), Horn clauses (3) and explanation-based generalization (4) unchecked, not mismatched. `README.md`, `ingest-comparison.json` (before/after)

## C3 Interpretation

A match establishes occurrence under the matching rules, not support for the interpretation. ADR 094

## C4 Repeated passages

Use section or table context to select a range containing exactly one complete occurrence. ACM Table 3 separates benchmark groups (310) from metric headers (311). `ingest-comparison.json:2928–3001`, ADR 094

## C5 Same-line duplicates

Dynamic Cheatsheet’s JSONL line 2 still matched twice. Extending the quotation through `new_cheatsheet` distinguished the intended field. `analysis-repairs.json:2941–2944`

## C6 Overlapping retained extracts

Adding *were* selected the complete abstract in the contextual activation note. The editor adjusted surrounding grammar and judged the claim unchanged; validation cannot decide that. `ingest-comparison.json:3313–3324`

## C7 Initialization versus conversion

One temporary installation preserved the invalid ACM quote list. Explicit conversion cleared the failure, leaving all 15 link warnings. Reinitialization changed no bytes. `install-probe.json`
