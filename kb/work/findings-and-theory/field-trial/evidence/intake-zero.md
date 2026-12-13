# C1 Account for quotation losses

Commonplace migration, 2026-09-27. Evidence below: `22b74fbdd:kb/reports/retained/quote-verification-migration/`; IC = `ingest-comparison.json`.

Across 158 ingests, 822 items became 820 blockquotes. Surviving quoted bytes were unchanged. The operator authorized removing two exact duplicates (financial-services extract 7 repeated 3), preserving distinct locations. No general merge permission. (IC, README.md)

# C2 Separate citation matches from source checks

All 52 prose quotations matched after repair. Only 806/820 retained extracts were verified against saved sources. Missing snapshots left 14 unchecked, not mismatched: AlphaDev 7, Horn-clause paper 3, explanation-based generalization 4. Occurrence does not establish interpretive support. (README.md, IC, ADR 094)

# C3 Select repeated passages by context

Six extracts gained ranges. Use section or table context (ACM Table 3: groups line 310, metrics 311). Require exactly one complete occurrence inside the range. (IC:2928–3001, ADR 094)

# C4 Distinguish same-line copies

Dynamic Cheatsheet JSONL line 2 contained both copies. Quoting through `new_cheatsheet` distinguished one; retain the line citation. (analysis-repairs.json:2941–2944)

# C5 Resolve overlapping retained extracts

Adding *were* selected the complete abstract extract in the contextual activation note. Adjust surrounding grammar; claim preservation was editorial judgment, not validation. (IC:3313–3324)

# C6 Test upgrades with existing content

One temporary installation preserved an ACM ingest whose old quote list then failed validation. Explicit conversion cleared the failure, leaving 15 link warnings unchanged. Reinitialization changed no bytes. (install-probe.json)
