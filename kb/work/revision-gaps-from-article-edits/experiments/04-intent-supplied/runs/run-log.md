# Experiment 4 run log

This log, `replies/` and `mask-map.json` reveal which arm produced each reply. A scorer should read only `masked/` until scoring is recorded.

## Settings

- Cells: 10 cases × 4 arms = 40. The 30 fresh cells all completed: missing 0, contaminated 0, technical retries 0.
- The `page` arm was not rerun. Its ten replies are byte copies of the experiment 2 check A replies; each matches the hash locked in the experiment 2 run log.
- Launcher: `commonplace-sub-worker run --profile opus --brief PATH --timeout 900`, as in experiment 2, at most 4 at once. No pilot.
- Reported model: claude-opus-5-6 in all 30 cells.
- Order: Python `random.Random(20261241)`, one shuffle of the 30 cells. The table below is in submission order.
- Mask: `random.Random(20261242)`, one shuffle per case.
- Time: 2026-12-31T18:36:21 to 2026-12-31T18:39:11 local.
- The experiment 2 key was moved out of the repository before the first launch and moved back after the last. The runner did not read it, the experiment 2 results or its masked scores. The results and masked scores stayed in the repository during the runs; no worker opened them.

## Brief construction

Briefs came from experiment 2's own builder. For all ten cases, a page brief rebuilt this way was byte-identical to the check A brief sent in experiment 2. The fresh arms differ from it only as follows:

- `intent`: after the request, a paragraph `Earlier author context:` followed by the first paragraph of `intent.md`. The source line was left out.
- `conversation`: the same heading followed by the text of `conversation.md`. These files had no source line or frontmatter.
- `uncapped`: no packet. In the worker brief, "at most three distinct findings" became "every distinct finding, up to ten".

No case number, arm label, filename or commit id was added. Article frontmatter and links still contain their own repository paths.

## Contamination audit

As in experiment 2, each worker's Claude Code transcript was found by session id and every tool call checked. Allowed calls were reads of the launch's own `prompt.txt` and `inputs/brief.md` and the write of its `answer.md`. All 30 transcripts were present and none contains another call. Each worker received its whole brief, and the bytes sent equal the bytes built.

## Harness context

- Every worker saw the repository's `CLAUDE.md`, a Git status snapshot and the operator's Git identity. All recorded context attachments were compared by hash.
- Within the 30 fresh cells the context was identical, so it does not separate `intent`, `conversation` and `uncapped`.
- Against the ten page replies, everything matched except the Git snapshot. This is a small confound for comparisons with `page`:
  - Commit subjects: the fresh cells additionally saw "Separate what survives a model upgrade from what beats training" and no longer saw "Show how wiki links can surface findings agents did not seek". The other four subjects were the same.
  - Changed files: the fresh cells saw `kb/theory/questions/what-gaps-remain-in-our-learning-loop.md` as modified. Five of the page cells instead saw `kb/theory/questions/will-stronger-models-dissolve-off-weights-improvements.md`, and the other five saw neither.
- The snapshot names this workshop's directory in every cell. File tools were available but unused; isolation was audited, not enforced.

## Masking limits

- The uncapped replies may be recognizable by length, or by having more than three findings.
- For cases 02 and 08 all four replies are the same "none", so masking has no effect there.
- Reply bytes were left unchanged; a reply may echo wording from its packet.

## Cells

| # | Cell | Status | Model | Seconds | Audit | Retries | run_dir |
|---|---|---|---|---|---|---|---|
| 1 | 09-intent | answered | claude-opus-5-6 | 17 | clean | 0 | `93db67b96d394b6a838841204d4553e8` |
| 2 | 15-intent | answered | claude-opus-5-6 | 25 | clean | 0 | `341c839e18754e0baf3abb4a938f6fb2` |
| 3 | 06-conversation | answered | claude-opus-5-6 | 21 | clean | 0 | `1d30258b49d043739ce779d04c448e54` |
| 4 | 08-uncapped | answered | claude-opus-5-6 | 16 | clean | 0 | `846f6a19a0f94ff5871957155cacce2d` |
| 5 | 09-conversation | answered | claude-opus-5-6 | 14 | clean | 0 | `27fdabc446ab4031a48ab5f21a92e28b` |
| 6 | 04-intent | answered | claude-opus-5-6 | 20 | clean | 0 | `96626ecd815c45d0a56f8fc7bd76fed4` |
| 7 | 03-uncapped | answered | claude-opus-5-6 | 37 | clean | 0 | `da03b8ab82bc46bda71fceeaa0379eb1` |
| 8 | 08-intent | answered | claude-opus-5-6 | 14 | clean | 0 | `0c348eb31f1c425abc40b45ad28222a4` |
| 9 | 13-intent | answered | claude-opus-5-6 | 17 | clean | 0 | `71762bde4a7449949a57d4ca3416d900` |
| 10 | 10-uncapped | answered | claude-opus-5-6 | 42 | clean | 0 | `fbead09e19f9450ea6a13b66d844e56b` |
| 11 | 15-uncapped | answered | claude-opus-5-6 | 30 | clean | 0 | `6ba000d38a8046f7951bd065a5d27958` |
| 12 | 13-uncapped | answered | claude-opus-5-6 | 19 | clean | 0 | `1502e2aefaba47068827aff14dcf193c` |
| 13 | 12-conversation | answered | claude-opus-5-6 | 20 | clean | 0 | `6c906c15c73a4ea5b4add62df6ce7826` |
| 14 | 02-intent | answered | claude-opus-5-6 | 10 | clean | 0 | `a4cdd4ab948f4e179e1a16328a3c14d2` |
| 15 | 09-uncapped | answered | claude-opus-5-6 | 15 | clean | 0 | `edd47cbea9894ca1b4cf826c5bbcaf02` |
| 16 | 04-uncapped | answered | claude-opus-5-6 | 25 | clean | 0 | `d5cc004e95a742af9176c240cce718e6` |
| 17 | 03-intent | answered | claude-opus-5-6 | 27 | clean | 0 | `20c6ad8e8ff94a42b580a1e537f588ef` |
| 18 | 06-uncapped | answered | claude-opus-5-6 | 21 | clean | 0 | `3c2d2db41e2342b3bce7f7cfba95156a` |
| 19 | 06-intent | answered | claude-opus-5-6 | 20 | clean | 0 | `a4f3f44e950a4b83b72cf59ddeb35341` |
| 20 | 12-uncapped | answered | claude-opus-5-6 | 26 | clean | 0 | `47270ac7cf8946c5aaabb661531d0333` |
| 21 | 08-conversation | answered | claude-opus-5-6 | 15 | clean | 0 | `1c27cde9b3854d3e8a6bf9306d8265d6` |
| 22 | 12-intent | answered | claude-opus-5-6 | 26 | clean | 0 | `250c61dee96e4fc6ad9f738dd1e3c890` |
| 23 | 04-conversation | answered | claude-opus-5-6 | 24 | clean | 0 | `e4a4ca3882f5497ab9d396f5fbc6c11a` |
| 24 | 10-conversation | answered | claude-opus-5-6 | 30 | clean | 0 | `6a14a77b6c6448dda369707b8280d12d` |
| 25 | 13-conversation | answered | claude-opus-5-6 | 17 | clean | 0 | `27a68e1bcd02428c89b72811e68f87c2` |
| 26 | 02-conversation | answered | claude-opus-5-6 | 11 | clean | 0 | `1948c4e3c4c046b5a563edf3f7ef50a0` |
| 27 | 15-conversation | answered | claude-opus-5-6 | 26 | clean | 0 | `71846cf6c91e4424b55db84bc1baf8ab` |
| 28 | 03-conversation | answered | claude-opus-5-6 | 28 | clean | 0 | `f035c2ed15b14a9bb84e34ff49ef0533` |
| 29 | 10-intent | answered | claude-opus-5-6 | 28 | clean | 0 | `b3739cde6e5147ada546ac6fd1949559` |
| 30 | 02-uncapped | answered | claude-opus-5-6 | 12 | clean | 0 | `41859003d1dd4babb487589e98da8a46` |

Each `run_dir` is under `kb/workflow-state/data/current/sub-worker/`. Page cells are listed in the experiment 2 run log.

## Lock: SHA-256 of every reply

The masked copies are byte-identical to these files.

| Reply | SHA-256 |
|---|---|
| `replies/02-conversation.md` | `fcf33dfbe13c2354bf0e1b063f9fb422747a46cee00b7420bceff2b81457b345` |
| `replies/02-intent.md` | `fcf33dfbe13c2354bf0e1b063f9fb422747a46cee00b7420bceff2b81457b345` |
| `replies/02-page.md` | `fcf33dfbe13c2354bf0e1b063f9fb422747a46cee00b7420bceff2b81457b345` |
| `replies/02-uncapped.md` | `fcf33dfbe13c2354bf0e1b063f9fb422747a46cee00b7420bceff2b81457b345` |
| `replies/03-conversation.md` | `bbecfd523022e3610d795f832190c65078c7b2ef5af98e172bc02ff151164932` |
| `replies/03-intent.md` | `47558c929bbfb87d9162562300aad0e41402dab92e1365446680201e200cfed3` |
| `replies/03-page.md` | `10ac9c571d1d3bfdd7d1c2b21ed4b4e91022ba5a3bf115604b230c8b42694718` |
| `replies/03-uncapped.md` | `c68c7ab74878a70adfd947c7369d1c736ca27910a96674b461f6158d7b5a99d4` |
| `replies/04-conversation.md` | `b9647bd11ae1f2479e27a65e22f9a6dd5f4233b8984108361a6af35ad44bf352` |
| `replies/04-intent.md` | `938a75634e4966e05480ebd93ac6f265af9b53102aeff296617ecc104372a59e` |
| `replies/04-page.md` | `57f56793e2edb2625b577652cc8e58ed53a67385c1d6eb5d6901cc2ad2a5fd8f` |
| `replies/04-uncapped.md` | `ff0eb841e6e97a6e801a882934aa351b42d6171cb851fb61d3a5ab4d757fbd51` |
| `replies/06-conversation.md` | `662bc341e7eafd4d7de81542cc705309183e20d126dd3c26c743137742e50ac3` |
| `replies/06-intent.md` | `5c1faa025d13170dbfba68b5be30433877938d3b4c98d1ef4430b5f2620838ec` |
| `replies/06-page.md` | `7731af9be960da1aab361c5098ce421767add323e45de0404ce965fc75e5719c` |
| `replies/06-uncapped.md` | `5d03683f7ce6b71242d1c491beb7bec296d652262541ae46a5ffa652d4511126` |
| `replies/08-conversation.md` | `fcf33dfbe13c2354bf0e1b063f9fb422747a46cee00b7420bceff2b81457b345` |
| `replies/08-intent.md` | `fcf33dfbe13c2354bf0e1b063f9fb422747a46cee00b7420bceff2b81457b345` |
| `replies/08-page.md` | `fcf33dfbe13c2354bf0e1b063f9fb422747a46cee00b7420bceff2b81457b345` |
| `replies/08-uncapped.md` | `fcf33dfbe13c2354bf0e1b063f9fb422747a46cee00b7420bceff2b81457b345` |
| `replies/09-conversation.md` | `b0455aa3ee8948d9ac6bc88b67b98d1eb95edda04b82b30c7d58e981250c33aa` |
| `replies/09-intent.md` | `5dae0bc87e38dfb0e8588309fed450527766278b2c6c5b91dce7c7768772fe7e` |
| `replies/09-page.md` | `23d25b333f737f9d90aef20eb1c60ed33467c72d5356fcad0d2d2a11d20e5ce8` |
| `replies/09-uncapped.md` | `3dbcfd40f8e43725b22ad368e8d889baeba8264836e242bb9f374020582b798d` |
| `replies/10-conversation.md` | `45b5624dda3c86d947ee29354dab560fad353192f375425ca8f76eae1382b6f1` |
| `replies/10-intent.md` | `9818f5d15c879ad4b3ce7d7a89c07d7a7d5faa94e75483846b0f81d843c83797` |
| `replies/10-page.md` | `b959544d480b55cdb8459761f8f45dc297255e8faaeedda92493d301de9eb3f1` |
| `replies/10-uncapped.md` | `59dd0956cd915f982f41e42abc43397582a381d79856224cb1aa922488341992` |
| `replies/12-conversation.md` | `40566cd636cb48673e130dc56aea0ba423d3bf81288f031f9b98767b7c34003e` |
| `replies/12-intent.md` | `9055946bbd9a1d9556276e160c1062725e39c8013152f512e7cd0bc40dde3a0c` |
| `replies/12-page.md` | `0f6ffe4960ac8156a2371ee5b208059e29580335f833b8d01c1f3aa2f850663f` |
| `replies/12-uncapped.md` | `d49729b0fd3046bde020aa686b871eb79c515f7f7bbbeb27c904a5dd7bb9b0c3` |
| `replies/13-conversation.md` | `9c758575b8eb23d9548d85f0a7148b9e132ff0b7b458613f4036fb0c5eea7b8c` |
| `replies/13-intent.md` | `f34268ba149e5d6a5fcd1b0e80c48cd0abd6aa86a43c89a7b826b642131abf2f` |
| `replies/13-page.md` | `887a51af388514bcbbcf3b92359c8190c4a191e4840ed48c1b3759e45d3dbfdf` |
| `replies/13-uncapped.md` | `8117acf5c7535f100006b75b4cfd3aefbb2c67ac1c2f70f33b03cccf210ac3e9` |
| `replies/15-conversation.md` | `92d4d78ee87619169d119ec2c162fb90472939c242fc32cf5b4dcb4eb1ddd1a8` |
| `replies/15-intent.md` | `7a03b356b2853607ffd060b55ff10a49259053bdf484bd136dec6b68c27ac59d` |
| `replies/15-page.md` | `a7f66344b5cf7c80d81eb568efc0d68b09e821978bddaacb8618baa2421fbca9` |
| `replies/15-uncapped.md` | `106b4aaafa6f61bca8ca601c2f2af03dcce2c78d715262cbb5981a3d044c161c` |
