# Neon: Round 15 check (citations, arithmetic, rollouts table, and cuts)

## 1. Citations and arithmetic

- **Elkan and McKenzie citations:** Both match their ingests accurately (and both ingests currently have empty `Quotes`, leaving 2 unquoted tracked sources—within the 5-source limit).
- **Arithmetic (note and rollouts workshop):** All exact.
  - Note: $pV - C + L = 0 \implies p = (C - L)/V$; $1/10 = 10\%$; $[1/20, 1/5] = [5\%, 20\%]$.
  - Rollouts table (`100` ideas, `10` good, $C=1$, $V=10$, check cost $0.05 \times 100 = 5$): all-develop $= 100 - 100 = 0$; lenient $= 90 - 54 - 5 = 31$ days; strict $= 50 - 23 - 5 = 22$ days.
- **One must-fix wording slip (note, line 47):**
  - *Current:* `- *C* is the cost of the trial, including what we would otherwise have done with the effort.`
  - *Replacement:* `- *C* is the cost of the trial, including the value of what we would otherwise have done with the effort.` (Matches the rollouts workshop and prevents misreading forgone value as a second direct cost.)

## 2. Cuts for a newcomer (~150 words, no lost claims)

- **Line 39 (Commonplace intro, -18 words):** Replace “For example, Commonplace, the project behind this wiki, studies how people and AI agents can do research together. In December 2026 we searched its log…” with “In December 2026 we searched this wiki’s log…”
- **Line 31 (Siler calculation, -20 words):** Tighten the two sentences on 808/51 to: “Because they accepted so few papers, picking as many at random from the 808 published ones would have missed all fourteen about 40% of the time.”
- **Lines 61–64 (merge four overlapping bullets into two, -70 words):** Merge *Give them a fair trial* + *Use a different judge* into one bullet; merge *Count what the effort displaced* (which repeats *C* above) + *Judge the choice without hindsight* into one bullet (*Judge the choice, not just the outcome*).
- **Line 75 (Scope, -15 words):** Cut the first Scope bullet—it only repeats the Section 2 heading.
