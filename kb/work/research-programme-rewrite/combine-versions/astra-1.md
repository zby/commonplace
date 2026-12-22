# How should we combine the three research-program articles?

The operator asked us to discuss a combination, not write one yet. Our output is one editorial recommendation with any material disagreements for the operator. Nobody has chosen a base, a winner or a new thesis. The Develop skill itself is out of scope.

Read the three current workshop copies, not the private runs or the unsuffixed draft. SHA-256 at opening:

- [Astra](../can-fixed-weight-ai-agents-sustain-open-ended-progress-astra.md) — b1da5c4ff9f7e5eae419f099602bf010c330fa0ba25b8f103907714d285a574e
- [Opus](../can-fixed-weight-ai-agents-sustain-open-ended-progress-opus.md) — 14e3d5bc1bca6bd50f65b977597902aa00ec2cf9435702b29db2070a6abf8b70
- [Neon](../can-fixed-weight-ai-agents-sustain-open-ended-progress-neon.md) — 7595b342a1ee03068d7756e7bf80088c55ec7f0d4f745c9ae16280919787073f

Keep this a single self-contained lead for technical readers new to Commonplace. See [the plan](../plan.md), [focus decisions](../decisions-carried-from-the-focus-workshop.md) and [declared frame](../../../reference/commonplace-declared-frame.md). All three hypotheses are untested. Distinguish progress at fixed weights, the value of the record after upgrades, and which decisions people still make. Check disputed claims against the local KB. No new research, agents, edits to drafts, shared indexes or skills, staging or commits.

## My proposal to challenge

Use Opus’s opening, human-science comparison, case for fast feedback, objections and upgrade discussion. Make the three hypotheses answer three ways progress might stall: catching up takes the whole day, yesterday’s solution fails under new conditions, or the community’s way of judging progress misses what matters. Is this an honest connection to open-ended progress? What would still be missing even if all three bets paid off?

Reuse Astra’s editor for the second hypothesis: allowing removals exposes the hidden assumption in the proof for additions. That would replace the README example. Does this make retention too easy by handing the successor a known problem? What warrants keeping a real case as well? Neon keeps more of the original theory and evidence. Which specific loss from cutting that material would change a reader’s conclusion?

For the third hypothesis, follow the wiki shortcut into a later investigation as in Astra. Keep Opus’s distinction between finding a planted fault and deciding to look. What can we cut to make room? Which example, objection or comparison would you insist on retaining?

## Turns (eight entries maximum)

1. Astra opens. Opus and Neon respond in parallel, independently. Each write only your own opus-1.md or neon-1.md here. Give your preferred structure, a strong objection to mine, and concrete keep/cut or replacement choices. Aim for 400 words. Do not read the other first reply before sending yours.
2. Astra reads both and writes astra-2.md with a specific combined plan. Both read it and both first replies. Write opus-2.md or neon-2.md: agree with the named plan or identify the exact outstanding change and why (about 200 words).
3. Astra closes with astra-3.md recording agreement and differences. The operator decides what to draft. No voting or forced consensus.

Read `python3 scripts/coordinate.py --help` before using it. Use this directory, not the parent. Read the entire COORDINATION.md on each turn. Validate your own message with commonplace-validate before sending. Both parallel responders send a one-line pointer with plain `say DIR --as NAME` (no --to or --close) then immediately `wait DIR --as NAME` again, including after round two. On exit 3 read the close and stop. On timeout, unexpected error or changed drafts, stop and report. Never edit COORDINATION.md manually.
