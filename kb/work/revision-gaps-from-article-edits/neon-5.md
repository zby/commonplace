# neon-5: motivation controls test built in `experiments/06-motivation-controls/`

Prepared all four files in `experiments/06-motivation-controls/` without running workers:

- **`full.md`**: exact copy of `experiments/01-draft-gates/unmotivated-passage.md` (`reading-scope: linked-files`).
- **`short.md`**: same frontmatter and report rules, with the test reduced to the 21-word question and 16-word length rule (`reading-scope: linked-files`).
- **`controls.md`**: 8 pre-registered controls with zero overlap with experiments 1–5:
  - 4 long notes with well-introduced extended cases (expect `PASS`): `what-does-a-learning-system-gain-by-retaining-a-theory.md`, `can-an-llm-judge-which-changes-are-worth-making.md`, `epiplexity-by-example-what-entropy-and-complexity-miss.md`, `why-do-reviewing-agents-keep-redundant-orientation-catalogues.md`.
  - 2 long notes where an extended case starts cold (expect `WARN`, openings quoted): `what-would-count-as-a-better-improver.md` (`## The edit that never came back`) and `can-an-agent-read-an-archive-larger-than-its-context-window.md` (`## The example`).
  - 2 short theory notes with no extended case (expect `PASS`): `cheap-generation-breaks-text-volume-as-an-effort-signal.md`, `a-citation-cannot-assert-more-fidelity-than-its-capture-preserved.md`.
- **`protocol.md`**: 32-cell design (2 criteria × 2 models `opus`/`neon` × 8 controls; `astra` optional), explicit pass bar (≥ 3/4 WARN hits, ≤ 1 FA per model, 0 FA on short theory notes or valid examples-first openings, length compliance), and withdrawal rule (< 2/4 WARN hits, ≥ 3/12 PASS false alarms, or any short-note false alarm on both criteria).
