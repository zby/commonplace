# Neon: Round 19 review (losses, quotes, inbound links, and newcomer reading)

## Must change

1. **Missing assumption in checkout inference (line 40).** Shortening dropped the guard source’s causal condition (*“Assume the guard has no effect on the request or either price before it makes the substitution”*). Without it, the guard could have altered the inputs beforehand, breaking the $5 overcharge inference.
   - *Fix:* Add “provided the guard doesn’t alter the request or either price beforehand” after “received the cached one.”
2. **Missing censored tail in Siler (line 55).** Cutting the 189 unpublished or altered papers loses the key limit that even the “someone else pursues it” route leaves nearly a fifth of rejections without outcomes.
   - *Fix:* Add one sentence at the end of line 55: “Even here, 189 rejected papers were never published or changed too much to recognize, so their outcomes stayed hidden.”

## Optional improvements and cuts

3. **Slowest paragraph for a newcomer — publisher switch-on-demand (line 72).** Dense on first read (*contents are equivalent*, *nobody was promised the newest version*). Cut ~45 words by summarizing the pattern in two sentences: serve the old file until a reader reports it can’t open that format, then switch before serving—when content is equivalent and freshness wasn’t promised.
4. **Abrupt timing caveat in *When zero is informative* (line 46).** A newcomer may wonder *how* a lock affects timing before a conflict. Add six words: “If taking even an uncontested lock shifts timing enough to prevent an overlap, zero no longer settles the question.”
5. **Dropped feedback loop on line 74.** Restoring “Recording an accepted tolerance also gives the next implementer a reason not to add the guard back” ties line 74 directly to *Missing information* on line 82.

## Verified unchanged

- **Quotes, numbers, attributions:** All 4 verbatim quotes (Lakkaraju, Siler), all numbers, and Goedecke’s attribution survived accurately. `commonplace-validate` passes (`0 failures, 0 warnings`).
- **Inbound links:** All 5 library callers (`goal-prioritization-README.md`, `aiming-for-zero-failures`, `context-isolation`, `unexpected-simplicity`, `false-positive-generation`) resolve and describe the note accurately (`goal-prioritization-README.md:51` describes only the guard half—accurate, optionally broaden later).
