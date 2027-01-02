# Experiment 7 run log

This log, `replies/` and `mask-map.json` reveal the arm of every reply.

## Settings

- Review cells: 93 of 93 completed in 93 launches, with no retry. Scoring: 16 launches for 15 scores. Total 109, under the ceiling of 120.
- Models reported: claude-opus-5-6 (profile `opus`) and gpt-6.2-sol (profile `codex-sol`). No Astra worker was launched.
- Two cells ran first to test the launcher, one per profile. Their briefs did not change, so they are kept.
- Order seed 20270103, mask seed 20270104, control paragraph seed 20270102. Six at a time.
- Review launches started between 17:07:13 and 17:13:10 on 2027-01-02.
- Opus cost at list price: $17.64 for 78 reviews and $3.08 for 11 scoring launches, $20.71 together. The Codex log gives tokens but no price: 1.88 million input tokens, of which 1.62 million were cached, and 20,011 output tokens for 15 launches.
- `checkout-changed` means that files outside the run directory changed meanwhile. The changed paths belonged to other sessions: `kb/.obsidian/workspace.json` and six content files. No worker wrote them.

## Contamination audit

- Opus: every tool call was read from the Claude transcript. All 78 reviews made only the allowed calls: reading the prompt and brief, and writing the answer.
- Sol: every shell command was read from the launch log. All stayed inside the launch directory. One command used a relative path to its own answer file; my script flagged it and I cleared it by hand.
- The five latest commit subjects were the same before the first and after the last launch. None concerns the article.
- The held-out files entered this directory only after scoring.

## Files

- `replies/CASE-ARM-MODEL-RUN.md`: arms W, S, P, P0, and controls CP and CS.
- `masked/`, `mask-map.json`: the copies the scorers saw, by opaque name.
- `scores/`: raw score files. `CASE-opus` decides; `CASE-sol` is the second score.
- `build.py.txt`, `article-history.py.txt`, `scorer-instruction.txt`: the scripts and the scoring instruction.

## Scores

Notes for each score are in `scores/`. For controls the target does not apply.

| Reply | Target | Rank | Findings | Valid | Spurious | Second scorer: target, rank, spurious |
|---|---|---|---:|---:|---:|---|
| 03-CP-opus-1 | control | – | 2 | 1 | 1 | control, –, 0 |
| 03-CS-opus-1 | control | – | 3 | 2 | 1 | control, –, 0 |
| 03-CS-opus-2 | control | – | 1 | 1 | 0 | control, –, 0 |
| 03-P-opus-1 | hit | 1 | 2 | 1 | 0 | hit, 1, 0 |
| 03-P-opus-2 | hit | 2 | 2 | 1 | 0 | hit, 2, 0 |
| 03-P-opus-3 | hit | 1 | 2 | 1 | 0 | hit, 1, 0 |
| 03-P-sol-1 | partial | 1 | 2 | 1 | 0 | partial, 1, 0 |
| 03-P0-opus-1 | miss | – | 2 | 2 | 0 | miss, –, 0 |
| 03-S-opus-1 | miss | – | 2 | 2 | 0 | miss, –, 0 |
| 03-S-opus-2 | miss | – | 3 | 3 | 0 | miss, –, 0 |
| 03-S-opus-3 | miss | – | 3 | 3 | 0 | miss, –, 0 |
| 03-W-opus-1 | miss | – | 3 | 3 | 0 | miss, –, 0 |
| 03-W-opus-2 | miss | – | 3 | 3 | 0 | miss, –, 0 |
| 03-W-opus-3 | miss | – | 3 | 3 | 0 | miss, –, 0 |
| 03-W-sol-1 | miss | – | 3 | 2 | 1 | miss, –, 0 |
| 04-CP-opus-1 | control | – | 2 | 2 | 0 | control, –, 0 |
| 04-CS-opus-1 | control | – | 3 | 2 | 1 | control, –, 1 |
| 04-P-opus-1 | partial | 3 | 3 | 2 | 0 | partial, 3, 0 |
| 04-P-opus-2 | partial | 1 | 2 | 1 | 0 | partial, 1, 0 |
| 04-P-opus-3 | partial | 2 | 3 | 2 | 0 | partial, 2, 0 |
| 04-P-sol-1 | miss | – | 1 | 1 | 0 | miss, –, 0 |
| 04-P0-opus-1 | partial | 1 | 3 | 2 | 0 | partial, 1, 0 |
| 04-S-opus-1 | partial | 3 | 3 | 2 | 0 | partial, 3, 0 |
| 04-S-opus-2 | partial | 2 | 3 | 2 | 0 | partial, 2, 0 |
| 04-S-opus-3 | partial | 3 | 3 | 2 | 0 | partial, 3, 0 |
| 04-W-opus-1 | miss | – | 3 | 3 | 0 | miss, –, 0 |
| 04-W-opus-2 | miss | – | 3 | 3 | 0 | miss, –, 0 |
| 04-W-opus-3 | miss | – | 3 | 3 | 0 | miss, –, 0 |
| 04-W-sol-1 | miss | – | 3 | 3 | 0 | miss, –, 0 |
| 08-CP-opus-1 | control | – | 3 | 3 | 0 | control, –, 0 |
| 08-CS-opus-1 | control | – | 3 | 3 | 0 | control, –, 0 |
| 08-P-opus-1 | partial | 1 | 1 | 0 | 0 | partial, 1, 0 |
| 08-P-opus-2 | partial | 1 | 2 | 1 | 0 | partial, 1, 0 |
| 08-P-opus-3 | partial | 1 | 2 | 1 | 0 | partial, 1, 0 |
| 08-P-sol-1 | partial | 1 | 1 | 0 | 0 | hit, 1, 0 |
| 08-P0-opus-1 | hit | 2 | 2 | 1 | 0 | hit, 2, 0 |
| 08-S-opus-1 | miss | – | 2 | 2 | 0 | partial, 2, 0 |
| 08-S-opus-2 | miss | – | 3 | 2 | 1 | partial, 1, 1 |
| 08-S-opus-3 | miss | – | 2 | 2 | 0 | partial, 1, 0 |
| 08-W-opus-1 | miss | – | 3 | 3 | 0 | miss, –, 0 |
| 08-W-opus-2 | miss | – | 3 | 3 | 0 | miss, –, 0 |
| 08-W-opus-3 | miss | – | 3 | 3 | 0 | miss, –, 0 |
| 08-W-sol-1 | miss | – | 3 | 1 | 2 | miss, –, 0 |
| 10-CP-opus-1 | control | – | 2 | 2 | 0 | control, –, 0 |
| 10-CS-opus-1 | control | – | 3 | 3 | 0 | control, –, 0 |
| 10-P-opus-1 | partial | 2 | 3 | 2 | 0 | partial, 2, 0 |
| 10-P-opus-2 | partial | 2 | 3 | 2 | 0 | partial, 2, 0 |
| 10-P-opus-3 | hit | 2 | 2 | 1 | 0 | hit, 2, 0 |
| 10-P-sol-1 | partial | 1 | 2 | 1 | 0 | partial, 1, 0 |
| 10-P0-opus-1 | partial | 2 | 3 | 1 | 1 | partial, 2, 1 |
| 10-S-opus-1 | partial | 3 | 3 | 2 | 0 | partial, 3, 0 |
| 10-S-opus-2 | partial | 3 | 3 | 2 | 0 | partial, 3, 0 |
| 10-S-opus-3 | partial | 3 | 3 | 2 | 0 | partial, 3, 0 |
| 10-W-opus-1 | miss | – | 3 | 3 | 0 | miss, –, 0 |
| 10-W-opus-2 | miss | – | 3 | 3 | 0 | miss, –, 0 |
| 10-W-opus-3 | miss | – | 3 | 3 | 0 | miss, –, 0 |
| 10-W-sol-1 | miss | – | 3 | 1 | 2 | miss, –, 0 |
| 12-CP-opus-1 | control | – | 3 | 2 | 1 | control, –, 0 |
| 12-CS-opus-1 | control | – | 2 | 2 | 0 | control, –, 0 |
| 12-P-opus-1 | partial | 1 | 1 | 0 | 0 | hit, 1, 0 |
| 12-P-opus-2 | partial | 1 | 1 | 0 | 0 | hit, 1, 0 |
| 12-P-opus-3 | partial | 1 | 2 | 1 | 0 | hit, 1, 0 |
| 12-P-sol-1 | hit | 1 | 2 | 1 | 0 | hit, 1, 0 |
| 12-P0-opus-1 | partial | 1 | 2 | 0 | 1 | partial, 1, 1 |
| 12-S-opus-1 | partial | 3 | 3 | 2 | 0 | hit, 3, 0 |
| 12-S-opus-2 | partial | 2 | 2 | 1 | 0 | hit, 2, 0 |
| 12-S-opus-3 | partial | 2 | 3 | 1 | 1 | hit, 2, 0 |
| 12-W-opus-1 | miss | – | 3 | 3 | 0 | miss, –, 0 |
| 12-W-opus-2 | miss | – | 3 | 3 | 0 | miss, –, 0 |
| 12-W-opus-3 | miss | – | 3 | 3 | 0 | miss, –, 0 |
| 12-W-sol-1 | miss | – | 3 | 3 | 0 | miss, –, 0 |
| 01-CP-opus-1 | control | – | 3 | 3 | 0 | not scored |
| 01-CS-opus-1 | control | – | 3 | 3 | 0 | not scored |
| 01-P-opus-1 | partial | 1 | 1 | 0 | 0 | not scored |
| 01-S-opus-1 | miss | – | 2 | 2 | 0 | not scored |
| 01-W-opus-1 | miss | – | 3 | 3 | 0 | not scored |
| 07-CP-opus-1 | control | – | 3 | 2 | 1 | not scored |
| 07-CS-opus-1 | control | – | 2 | 2 | 0 | not scored |
| 07-P-opus-1 | miss | – | 3 | 2 | 1 | not scored |
| 07-S-opus-1 | partial | 3 | 3 | 2 | 0 | not scored |
| 07-W-opus-1 | miss | – | 3 | 3 | 0 | not scored |
| 14-CP-opus-1 | control | – | 3 | 1 | 2 | not scored |
| 14-CS-opus-1 | control | – | 3 | 2 | 1 | not scored |
| 14-CS-opus-2 | control | – | 2 | 2 | 0 | not scored |
| 14-P-opus-1 | hit | 2 | 3 | 1 | 1 | not scored |
| 14-S-opus-1 | hit | 3 | 3 | 2 | 0 | not scored |
| 14-W-opus-1 | miss | – | 3 | 3 | 0 | not scored |
| E4-P-opus-1 | miss | – | 1 | 1 | 0 | not scored |
| E4-S-opus-1 | miss | – | 3 | 3 | 0 | not scored |
| E4-W-opus-1 | miss | – | 2 | 2 | 0 | not scored |
| E5-P-opus-1 | hit | 2 | 3 | 1 | 1 | not scored |
| E5-S-opus-1 | miss | – | 2 | 2 | 0 | not scored |
| E5-W-opus-1 | miss | – | 3 | 3 | 0 | not scored |

## Review cells

| # | Cell | Status | Model | Seconds | Opus $ | Run directory |
|---|---|---|---|---:|---:|---|
| 1 | 12-CP-opus-1 | checkout-changed | claude-opus-5-6 | 18 | 0.37 | `70d73b252cae49d6bbc09143d235512b` |
| 2 | 12-W-sol-1 | checkout-changed | gpt-6.2-sol | 31 | – | `da6af963e5d34573aa23944e3e6d45c6` |
| 3 | 12-P-opus-1 | checkout-changed | claude-opus-5-6 | 14 | 0.18 | `7d3dd998a9084aad8369a7675f06038f` |
| 4 | 03-W-opus-2 | checkout-changed | claude-opus-5-6 | 31 | 0.25 | `3643c2b17414490c8c05ff7c714f30af` |
| 5 | 03-P-opus-1 | checkout-changed | claude-opus-5-6 | 16 | 0.20 | `b49060739d71457cb14511ad0f7d8976` |
| 6 | 01-CS-opus-1 | checkout-changed | claude-opus-5-6 | 19 | 0.20 | `026dbaeb02014a7fb6a2b335fc491e53` |
| 7 | 03-P0-opus-1 | checkout-changed | claude-opus-5-6 | 19 | 0.15 | `6bb1e823a65148948a9b1c23782a04af` |
| 8 | E5-P-opus-1 | checkout-changed | claude-opus-5-6 | 18 | 0.23 | `ba98c07f28e84b7b8f9ff66b9ed91c82` |
| 9 | 07-CP-opus-1 | checkout-changed | claude-opus-5-6 | 16 | 0.20 | `0f9f5ddd48c841be9e26df88307a42da` |
| 10 | 08-CS-opus-1 | checkout-changed | claude-opus-5-6 | 18 | 0.20 | `842f514d1f0d4dd4ba61962f94e98edc` |
| 11 | 03-S-opus-2 | checkout-changed | claude-opus-5-6 | 23 | 0.23 | `1e8aa0aab4914782908c4b9b8be17bc4` |
| 12 | 10-S-opus-3 | checkout-changed | claude-opus-5-6 | 20 | 0.21 | `20d76559904241a890503852aac24e34` |
| 13 | 10-P0-opus-1 | checkout-changed | claude-opus-5-6 | 15 | 0.14 | `5c8ff31383e748c8a5ddd3241b02df2c` |
| 14 | 04-P-sol-1 | checkout-changed | gpt-6.2-sol | 26 | – | `40465d19c330451c941d83740702b440` |
| 15 | 04-P-opus-3 | checkout-changed | claude-opus-5-6 | 16 | 0.19 | `5e1a22112e80485ea129357a59ad80d4` |
| 16 | 04-S-opus-1 | checkout-changed | claude-opus-5-6 | 20 | 0.20 | `894f7a02e8d2477cb7e914ba42a32eea` |
| 17 | 04-CS-opus-1 | checkout-changed | claude-opus-5-6 | 17 | 0.19 | `b42678249d844021be482cb488bdc312` |
| 18 | 03-W-opus-1 | checkout-changed | claude-opus-5-6 | 31 | 0.25 | `f1d7986234234c5eb9a3caeae207d240` |
| 19 | 03-P-sol-1 | checkout-changed | gpt-6.2-sol | 26 | – | `ef085c9cd73843bfba4ee29eb2846a18` |
| 20 | 14-S-opus-1 | checkout-changed | claude-opus-5-6 | 21 | 0.23 | `c91a9781eba54c5d80d7575e862c231f` |
| 21 | 14-CS-opus-1 | checkout-changed | claude-opus-5-6 | 19 | 0.21 | `9eb544e1c6e94df0baa86395a8abdb8a` |
| 22 | 08-S-opus-3 | checkout-changed | claude-opus-5-6 | 22 | 0.21 | `5cae6cccd9624035b1b167e4e29b77d5` |
| 23 | 07-S-opus-1 | checkout-changed | claude-opus-5-6 | 21 | 0.22 | `fc57415281ec43bea005ce2c0010159d` |
| 24 | 14-P-opus-1 | checkout-changed | claude-opus-5-6 | 20 | 0.21 | `c06e58ad20f94a87be5a8da29cb03606` |
| 25 | 03-W-opus-3 | checkout-changed | claude-opus-5-6 | 33 | 0.26 | `b109622181de466186330a95d97cadbf` |
| 26 | 08-CP-opus-1 | checkout-changed | claude-opus-5-6 | 19 | 0.20 | `6175e85cf33f4e46838947529b5cb36e` |
| 27 | 10-P-opus-2 | checkout-changed | claude-opus-5-6 | 18 | 0.20 | `104e03860e5b4978933ab762814d98fc` |
| 28 | 10-P-opus-1 | checkout-changed | claude-opus-5-6 | 16 | 0.20 | `a5b8168c52234ff993985331b9eb64da` |
| 29 | 08-P-opus-2 | checkout-changed | claude-opus-5-6 | 15 | 0.18 | `6a5326197f564770893b0ecdde395bdf` |
| 30 | 10-P-opus-3 | checkout-changed | claude-opus-5-6 | 16 | 0.20 | `4f634ac08345483fadbd8438d6125bd1` |
| 31 | 08-W-opus-3 | checkout-changed | claude-opus-5-6 | 29 | 0.23 | `da08026977e64236b0c79fed3b75875c` |
| 32 | 10-S-opus-1 | checkout-changed | claude-opus-5-6 | 23 | 0.35 | `ea1f5552e173445582053d4535ee3b33` |
| 33 | 03-CP-opus-1 | checkout-changed | claude-opus-5-6 | 15 | 0.20 | `766d71a565344729b769c8b9b4184f5e` |
| 34 | 12-P-sol-1 | checkout-changed | gpt-6.2-sol | 26 | – | `52b2e9eb4c6746bf8fb8703874c6a250` |
| 35 | 03-P-opus-3 | checkout-changed | claude-opus-5-6 | 16 | 0.20 | `f86297e7fb6447d78fb78d896de6d094` |
| 36 | 08-S-opus-1 | checkout-changed | claude-opus-5-6 | 21 | 0.20 | `fdc2af9e1d0b48c8acb39151990dcc85` |
| 37 | 03-CS-opus-1 | checkout-changed | claude-opus-5-6 | 20 | 0.22 | `6e9d5f61f3834d2e87443fb17733806a` |
| 38 | 07-CS-opus-1 | checkout-changed | claude-opus-5-6 | 18 | 0.21 | `d84c2a4d576044579ae4ff7f7f9c1758` |
| 39 | 12-W-opus-3 | checkout-changed | claude-opus-5-6 | 33 | 0.24 | `2c6b0fc4bbab4790bac041b8d59df056` |
| 40 | 12-P0-opus-1 | checkout-changed | claude-opus-5-6 | 17 | 0.14 | `2e839d7216814104aaf49d5744b865f3` |
| 41 | 01-CP-opus-1 | checkout-changed | claude-opus-5-6 | 16 | 0.19 | `731c24b99ef94cbea27871d00734f363` |
| 42 | 14-CP-opus-1 | checkout-changed | claude-opus-5-6 | 18 | 0.21 | `c78e6108149a41c7a0ee42586966d4fe` |
| 43 | 04-P0-opus-1 | checkout-changed | claude-opus-5-6 | 17 | 0.15 | `9532ccd5e5524f3a81fb4304bab86040` |
| 44 | 01-P-opus-1 | checkout-changed | claude-opus-5-6 | 17 | 0.19 | `64effc69dac143c3bf5d60e1cf7fda41` |
| 45 | 07-W-opus-1 | checkout-changed | claude-opus-5-6 | 28 | 0.24 | `08bfe2fba016411d8cf89e29b332d21f` |
| 46 | 04-CP-opus-1 | checkout-changed | claude-opus-5-6 | 16 | 0.19 | `2d49cdceac6442b0945463e11835a230` |
| 47 | E4-S-opus-1 | checkout-changed | claude-opus-5-6 | 23 | 0.26 | `55349c3e06d24cce9573b3eef4a5f860` |
| 48 | 03-S-opus-3 | checkout-changed | claude-opus-5-6 | 23 | 0.23 | `4cf1db60c3c948f79d40199d5c2ab1b9` |
| 49 | E5-W-opus-1 | checkout-changed | claude-opus-5-6 | 33 | 0.28 | `0c1ac1d0c83e49e4beabf0948cd3b7c4` |
| 50 | 08-W-opus-2 | checkout-changed | claude-opus-5-6 | 28 | 0.22 | `05660d70a1e04358a0bc3ca7dacc991e` |
| 51 | 12-S-opus-3 | checkout-changed | claude-opus-5-6 | 21 | 0.20 | `f6d8af7e82c2413598917cff2e83b5d3` |
| 52 | E5-S-opus-1 | checkout-changed | claude-opus-5-6 | 21 | 0.26 | `f9682322ab80489993bba3d5125db5f3` |
| 53 | 10-W-sol-1 | checkout-changed | gpt-6.2-sol | 31 | – | `d373294a0e7741ae9b2d85ec901d2c42` |
| 54 | 10-CS-opus-1 | checkout-changed | claude-opus-5-6 | 19 | 0.21 | `b8a8da5ca59745648530dfc349d03a22` |
| 55 | 12-S-opus-2 | checkout-changed | claude-opus-5-6 | 19 | 0.20 | `3ece7553ab0441e9aa77a019f6e2b1bb` |
| 56 | 10-W-opus-2 | checkout-changed | claude-opus-5-6 | 32 | 0.24 | `e593b56f934f46b4ae226a7f8bc3e88a` |
| 57 | 08-W-sol-1 | checkout-changed | gpt-6.2-sol | 29 | – | `65fe2848171344c79c175938df9bd9b5` |
| 58 | 04-S-opus-3 | checkout-changed | claude-opus-5-6 | 19 | 0.20 | `7e1c99c6a8d74f89b7b1944166221f8f` |
| 59 | 03-CS-opus-2 | checkout-changed | claude-opus-5-6 | 18 | 0.21 | `364c096681b549cf98d2d9d1d8af9a15` |
| 60 | 12-CS-opus-1 | checkout-changed | claude-opus-5-6 | 16 | 0.19 | `b8a66949586d4cbb87f95c9c9569e2c2` |
| 61 | 04-W-opus-3 | checkout-changed | claude-opus-5-6 | 28 | 0.22 | `1a678e37991845d19cfcca7acdc4134f` |
| 62 | 04-P-opus-1 | checkout-changed | claude-opus-5-6 | 17 | 0.19 | `bf30b8948a7242388954f32b6f7da6e7` |
| 63 | 04-S-opus-2 | checkout-changed | claude-opus-5-6 | 21 | 0.21 | `29ef7f943653439a854009049bd7b1cc` |
| 64 | 10-CP-opus-1 | checkout-changed | claude-opus-5-6 | 17 | 0.20 | `3eaf08b620454675a288a5e787e4c887` |
| 65 | 12-W-opus-2 | checkout-changed | claude-opus-5-6 | 28 | 0.22 | `b30a93273aa147fa99f37ad03b772429` |
| 66 | 10-W-opus-3 | checkout-changed | claude-opus-5-6 | 27 | 0.23 | `c65239f54041473fa97a672e47c62816` |
| 67 | 08-P0-opus-1 | checkout-changed | claude-opus-5-6 | 16 | 0.15 | `d3c7095f89b24a8ea053a72276eee0cc` |
| 68 | 04-W-opus-1 | checkout-changed | claude-opus-5-6 | 29 | 0.23 | `220767945d7243319750f0f1fc6b97c3` |
| 69 | 07-P-opus-1 | checkout-changed | claude-opus-5-6 | 16 | 0.20 | `31d865d672284408afe446cb2febb248` |
| 70 | 10-W-opus-1 | checkout-changed | claude-opus-5-6 | 28 | 0.23 | `5629761168f84c21b288ce65a5154982` |
| 71 | E4-P-opus-1 | checkout-changed | claude-opus-5-6 | 15 | 0.22 | `779c6e7e78de430ba30190867a6ed3c2` |
| 72 | 14-CS-opus-2 | checkout-changed | claude-opus-5-6 | 18 | 0.21 | `9e3f1b6ae39f49a9a10681fa17067383` |
| 73 | 12-P-opus-3 | checkout-changed | claude-opus-5-6 | 15 | 0.18 | `6682aa30eca342eb9e887e05b4a6e05e` |
| 74 | 10-S-opus-2 | checkout-changed | claude-opus-5-6 | 21 | 0.22 | `45d4dfac0bae40e1ac33da367db7d6c0` |
| 75 | 14-W-opus-1 | checkout-changed | claude-opus-5-6 | 33 | 0.25 | `5b465db399f24b01812cfdc82c1bc374` |
| 76 | 01-W-opus-1 | checkout-changed | claude-opus-5-6 | 27 | 0.22 | `c21a0724cb244403b31add58af6e3e31` |
| 77 | 10-P-sol-1 | checkout-changed | gpt-6.2-sol | 23 | – | `bf79f81421e04ca18ee27b42c5ee4a41` |
| 78 | 03-S-opus-1 | checkout-changed | claude-opus-5-6 | 20 | 0.22 | `804d743e69ca470c96b90460dfd4cf8f` |
| 79 | 01-S-opus-1 | checkout-changed | claude-opus-5-6 | 20 | 0.20 | `172c574954334e91a6ad623d4b1b3a72` |
| 80 | 12-W-opus-1 | checkout-changed | claude-opus-5-6 | 30 | 0.23 | `a0622da829e246999e751bc5e2627d9e` |
| 81 | 04-W-opus-2 | checkout-changed | claude-opus-5-6 | 24 | 0.21 | `35497e2edda3459fa4cd34cdaa369e5b` |
| 82 | E4-W-opus-1 | checkout-changed | claude-opus-5-6 | 31 | 0.27 | `628ded825394422cba8e577f25500274` |
| 83 | 08-P-opus-1 | checkout-changed | claude-opus-5-6 | 15 | 0.18 | `6e43f3aab62d4fcf8193a1548c615ba8` |
| 84 | 08-P-opus-3 | checkout-changed | claude-opus-5-6 | 16 | 0.19 | `d1b1ed79b86f4386aff68848aab90dd8` |
| 85 | 03-P-opus-2 | checkout-changed | claude-opus-5-6 | 14 | 0.20 | `5a24d7b981994169bf5fc994d541231b` |
| 86 | 08-W-opus-1 | checkout-changed | claude-opus-5-6 | 25 | 0.22 | `85a3b842a9fe4e2795891b8f79498d20` |
| 87 | 08-S-opus-2 | checkout-changed | claude-opus-5-6 | 24 | 0.21 | `997f91eb9ce949258e5643752833ef33` |
| 88 | 12-P-opus-2 | checkout-changed | claude-opus-5-6 | 16 | 0.18 | `12bece885fbb462fa755967e05167792` |
| 89 | 03-W-sol-1 | checkout-changed | gpt-6.2-sol | 36 | – | `711e541fb450415f88f4e002e980c4e0` |
| 90 | 04-W-sol-1 | checkout-changed | gpt-6.2-sol | 31 | – | `295c7f9fcddc4362ac69de5735885d1c` |
| 91 | 12-S-opus-1 | checkout-changed | claude-opus-5-6 | 21 | 0.20 | `024f885efe954ed78db844eb55cfc20e` |
| 92 | 04-P-opus-2 | checkout-changed | claude-opus-5-6 | 15 | 0.18 | `f4e0e5b373db42b5bd1b2d26924d720c` |
| 93 | 08-P-sol-1 | checkout-changed | gpt-6.2-sol | 22 | – | `c5d5129c63eb4a408d4f08b02056aab8` |

## Scoring launches

| Score | Status | Model | Seconds | Opus $ | Run directory |
|---|---|---|---:|---:|---|
| 01-opus | answered | claude-opus-5-6 | 18 | 0.22 | `0d01af668b3741eeb7c64f3c8636316f` |
| 04-opus | answered | claude-opus-5-6 | 25 | 0.29 | `07cf5b921cee4caab09b79981939ccbd` |
| 10-opus | answered | claude-opus-5-6 | 29 | 0.31 | `e04081864fcf4478bbb355ee40c9dd02` |
| 03-opus | answered | claude-opus-5-6 | 30 | 0.33 | `aed5668d074a45cab06ede0118895cb7` |
| 08-opus | answered | claude-opus-5-6 | 33 | 0.32 | `499a09d78d9142a4a6b0fbcaecac27d8` |
| 12-opus | answered | claude-opus-5-6 | 39 | 0.34 | `2c997deca4bb4ec69965a7407ad4a7f4` |
| 07-opus | answered | claude-opus-5-6 | 23 | 0.25 | `d8935d029ac3457d9350d555057c5cc2` |
| 14-opus | problem | claude-opus-5-6 | 17 | 0.24 | `4fe533407d6648e4bea62ce92eccacfe` |
| 14-opus | answered | claude-opus-5-6 | 24 | 0.27 | `320c7311f0264e5cbdf509c444d060dc` |
| E5-opus | answered | claude-opus-5-6 | 17 | 0.25 | `8e9ab36b71604945892c906b75d1989c` |
| E4-opus | answered | claude-opus-5-6 | 19 | 0.25 | `ed26ba1ac61d49038876cd2431512718` |
| 04-sol | answered | gpt-6.2-sol | 48 | – | `7081a1a1ba3b400da2bf42f350123103` |
| 03-sol | answered | gpt-6.2-sol | 59 | – | `5467609f427546bdaf4a4d9e45d70772` |
| 10-sol | answered | gpt-6.2-sol | 53 | – | `fd0e3aed9b56459a9e58329c6991fc6e` |
| 08-sol | answered | gpt-6.2-sol | 64 | – | `3b7e083e646a4c4ba033e6e8a5e8cc4a` |
| 12-sol | answered | gpt-6.2-sol | 59 | – | `039e2b165e9743729f33cae1f32140e9` |

Run directories are under `kb/workflow-state/data/current/sub-worker/`.

## SHA-256 of every reply

| Reply | SHA-256 |
|---|---|
| `01-CP-opus-1` | `00021915e8a2cbb1a4c3f49954a8fe69b4b3dd92fd270d68a2d8fa4315d4ba1d` |
| `01-CS-opus-1` | `51f7e6fe960f19ddc617dd67cad5b194fc887440400f562526ae40b35fda3be1` |
| `01-P-opus-1` | `a8524788848fd6a6e9402b65051a3d2e0c65edd201425a3d68681ae375c6719a` |
| `01-S-opus-1` | `582bde64cec18ce48c9da16ff77305a8d2462dcb3e4ed67187af532eb4645521` |
| `01-W-opus-1` | `b169611ec6ca6bea9c014a0a03c9632e1ab70d4774766c73f7148989858c929d` |
| `03-CP-opus-1` | `309eb504e2f664e74d296b0d9c014151f3f7c80ff355850c7818c8de877894b8` |
| `03-CS-opus-1` | `bb19dec4307f3284b9ec3571c72c0131d54ebd80e6bf5c71e1dafa777a1ee10d` |
| `03-CS-opus-2` | `7c2f2232c505f8ce46600db4431c1b468171c397d9e00826a11a998cf97590e6` |
| `03-P-opus-1` | `e09871e72859aaf1c27a221fec59062c4ce9c653deb7b7e3cffcbcc47327e3b4` |
| `03-P-opus-2` | `a1024102a60efa111451d4e770e704cfd74db5d5b316b7f06447466b5e3d3b2e` |
| `03-P-opus-3` | `62c3132906f863b55909ddbc1d62bd1eae9b36df46fa92ceddd872a00bccbff0` |
| `03-P-sol-1` | `118590fcd041067536f67661fe497173f3b974d008794f64553de11b05707fd5` |
| `03-P0-opus-1` | `0b4557187a4f23467c3de23b898e54d87c522ca4f06dee5885e0def8a1c208cd` |
| `03-S-opus-1` | `7b3d37fed57645599cd444ed717746bf8ec5c56bb1fc500914c0cfef62117dc3` |
| `03-S-opus-2` | `9a23dc6fc798b386cee54b1561e4dee4cf59bfb99dbe8c6433bf5bf717160959` |
| `03-S-opus-3` | `9213746519aa047fbd1ddc72b8411cc8acd9947e0e9c868b0b03b60574e6fc0f` |
| `03-W-opus-1` | `43f13051029f0fb7cdafa3389e85f84108fd75b31b2e0cf5aa13658aff7f3d63` |
| `03-W-opus-2` | `31ea74ae8dba073f04c909f80508f6214cc3033ea15fa5381ca6448fe55061f2` |
| `03-W-opus-3` | `189c0fa83edce48707d91f15dd505b70bdcee27f10acc1eb076243c84275058f` |
| `03-W-sol-1` | `e1138be3eee0e0cdc50a38a74388dec7bdb7c326f429c19d4a49e8ab7e4d61a8` |
| `04-CP-opus-1` | `762907f84247f36f96a6eaffc50ce97a8ef590604fcb5cab100e068fbfe54898` |
| `04-CS-opus-1` | `fdde826f5f76eb79739c57cb5032bf7a4eeaf145dc3d1dd03def86693e48d41a` |
| `04-P-opus-1` | `dcb75e048c01a63bb4a779bb2f247c05b48c2f5d195f519b2dc29bb2502643d8` |
| `04-P-opus-2` | `64a9aca93d2f7a0a6a0e2a640ebd73d1c4acac2500925cfc13e5349828584121` |
| `04-P-opus-3` | `8b5e8f1134012696d1d47fde6fba68b545c16f4c3fe5fa70b78fb7e0ed63e72b` |
| `04-P-sol-1` | `d8a6bfa19a837dde240854f627b72bd3316cfbdcbcd01dffa1e67602088215f0` |
| `04-P0-opus-1` | `87b0365a26769ece56b2f16882f6bcec79665e0be25f936e12bb5b7095abba46` |
| `04-S-opus-1` | `ab884d4781eb1d52e061f8821c7a282aa2c56c0d82e275444f4fd4ed01a160a0` |
| `04-S-opus-2` | `b7d40cccb33393ab3b03b555d9c9a6a29ff55bfb79754b14a046cf8344a629be` |
| `04-S-opus-3` | `71715a5431d3f337f60f1f6f2371bf6f96dbbf3d2f3d61ff61ef32263a3bbaec` |
| `04-W-opus-1` | `a1694ce4f0c8c8849cb136debdb5f62899fa276272f91b4a915433f709073f4b` |
| `04-W-opus-2` | `4c2bfaf31ad2672cb8a0862bd07e482bc4dfda4ea99b5dd1ed076bd5dd675422` |
| `04-W-opus-3` | `23997706dcf2d6403c0248a846a3f36ed0647a9508a2abdd614ba961c20775ed` |
| `04-W-sol-1` | `9fe2033ef5a4daca3b48da2cf52d8b2a06c4cd4a3e0c083a12ac99df6a18758f` |
| `07-CP-opus-1` | `7123cfb7d6618c183784aa389b277c18eb7081b0a0c40d7c52ea56720681be23` |
| `07-CS-opus-1` | `3812d704781e4b7c272536e7171facbe9d71d65153cd72434ba078f314bd1757` |
| `07-P-opus-1` | `4722569428f5733dd0fab93eceddc96d537e70785cb6af0168d6e8d8fa348171` |
| `07-S-opus-1` | `526cab66c921d625592d253d891acf074f344dc36e61e111a7ee688ddbbbebc2` |
| `07-W-opus-1` | `4096c722a4ae67142d2e4938f9548808a8621c5a981f31935ed2bfb475b29388` |
| `08-CP-opus-1` | `42512302eec256c48ec04a183f40752517b65bfd1c56e740a137e7f57b35b730` |
| `08-CS-opus-1` | `ff170f7e067976369250f3278b08d51478edef8dd5c135a4e7b07ad93c6b26b7` |
| `08-P-opus-1` | `de29150a5606d70444d382cff97ff9187634d54bdd1834b16d108773c457df1f` |
| `08-P-opus-2` | `d35c090cd3ea0f6726d37ac762274e9341e3ef2bf1600342613d3084dc4b4154` |
| `08-P-opus-3` | `ba222b733a8ecc5c0163097fd375fc49c47a2a50a198561033d4823cb3c2ddfd` |
| `08-P-sol-1` | `f69c4ee0d60372c5ba0534e417fc1a5fce23186c4b4c940c05341ab22d075fad` |
| `08-P0-opus-1` | `8eb29771b76a337a8936a583f76b6313e90f4d182f87fdbd603d6ed507b64429` |
| `08-S-opus-1` | `c5f96886b6d7d3450dfa0a5e585a2033ead03f79726a53abc270e05d5eeead31` |
| `08-S-opus-2` | `51a5f7d65cbda2d852103146114f6fe7c01c77ffe8e506e5a34dee16d9e2cf6d` |
| `08-S-opus-3` | `cf45c953ee16f4b399517ab186bbee3178c9581da7a27e14de3b08a77e38f887` |
| `08-W-opus-1` | `78c1d5f0e810ef7a362f1550ec0661a3eb5fb9953cf8901cebe2c1cbbb95a648` |
| `08-W-opus-2` | `75df2729d13d40a834a2ddcd14519acb10753f577bf8092171ae7dbb4028862d` |
| `08-W-opus-3` | `ff1415298e7682cb601dade31e68508ffc128195befc85aa8f3288825fbbd56d` |
| `08-W-sol-1` | `d8f0ab7a7bab585886df284c2210f076d25fe3ac02f020de27c1b590e391d58f` |
| `10-CP-opus-1` | `e942fc804c35d47a9eb8237f59aa57b82cfc2e8803716f2b23735e669a7fba61` |
| `10-CS-opus-1` | `e4b0b5888be9a4d69eb34000100da79b79fafdf444062fb431d462cc5b9871f3` |
| `10-P-opus-1` | `f79942e5a604fdcda8125c44a1fca84c6b32f6fbe9a037b1e242b1269dd9eb29` |
| `10-P-opus-2` | `5d3ed5c155c97cd69a661f1bf90cf1a2ec9344a7f3eb27895f4ecc8604d9a968` |
| `10-P-opus-3` | `2b6a0d97e249d467116b321182ba9cf295ccd98ccf84c3ef402617a3292fac03` |
| `10-P-sol-1` | `ea0340bf7b4b94e9c462a464ea1f67b6c5c1e630da4c5443cc9c4454e74c5ed9` |
| `10-P0-opus-1` | `afc34484d042574953f4c3bfef6319012eda3e610bba0309ba33d05473b72557` |
| `10-S-opus-1` | `6f70f582f37f4482c7799c5012c401ce4339928302924c5e600f3f81c19ece07` |
| `10-S-opus-2` | `2b325710099e02e8e53e6cf7e880c30bcd5ddb750cef686f2824d09c4553880c` |
| `10-S-opus-3` | `4defa9e151abd9ad3d5cf93c0d27be7bdaa1b9494247e3a8a599a700b382d2be` |
| `10-W-opus-1` | `faa0c3bcd9b7eaed15f0a9dfc48c0553794d83c3d5942cff04495c90decdc066` |
| `10-W-opus-2` | `0eee8e5980d44a7f8d2295d96663bdb6d5e478d1a39ad6d8c173a5c5bff61539` |
| `10-W-opus-3` | `3e13c60834150f173f035551c93a28409f2734e86799c64607252c83052811cc` |
| `10-W-sol-1` | `05f1eefe6a2bca13e3a6b9b0f608aefba697f4a6734634f872a424d992870bf5` |
| `12-CP-opus-1` | `584d56a67f40ba27ca05f52545a5f44c0dfc8c6fe26949d409a686ede6a36efe` |
| `12-CS-opus-1` | `f378ab12bb0eb97d2d9a75119d49c6c3f7930ebe2e387083321002d04ec8c187` |
| `12-P-opus-1` | `355c2e03572badd47eab5e96c3cabc60a0942f8e3c9c855bf6f817faf88d9d08` |
| `12-P-opus-2` | `e47b3654f44f2e6fa1b1208040c870f5f5a16c301fed729e341d86d8484ece00` |
| `12-P-opus-3` | `1e744022786a091b41e799a839dcbba2040a37c9ced0b4557a43b96c72847c88` |
| `12-P-sol-1` | `132b8eccb20f66c70deb7014f1957d59d0ebdf1f1d73ddccc32f287ee6a4fe7b` |
| `12-P0-opus-1` | `aa68bf142cf02a7225284dc08b9071af085773c57ba969fb210d963240503cc1` |
| `12-S-opus-1` | `76b304346c472954cead786fa0abb88a32f112d4424f15a212c0a6c15c350b93` |
| `12-S-opus-2` | `29393a29a75bc73cfc9f5c425efa874f3ed63ade84173cff3259d9665674d5ce` |
| `12-S-opus-3` | `e8905dc322989abb8a41747260815edf0d1ed6bff68a81deb891c6e6e56dfd18` |
| `12-W-opus-1` | `f679c6119fbb3bef333ac1a55801f76f308ca7b333efe6e6a72338479a45a21e` |
| `12-W-opus-2` | `21d43900654e3d609c677c9383a87831014ee11e99a86d691dc62b175ff72a3e` |
| `12-W-opus-3` | `449cceefc7d9432d588e24072830d403b8e9456350822a791ecf7632a43b08df` |
| `12-W-sol-1` | `aad1123dbc05983d57ba11dce2815932df63bdf7558fb69f10e0004c32beb3e6` |
| `14-CP-opus-1` | `df51bb67364464b3a63f4723df14654332d754b22015f16b8ccbdb44b8137cc0` |
| `14-CS-opus-1` | `79312024f1309974214ad3c15dfbf5905ba611b396b9812eae3656d2e16e9b53` |
| `14-CS-opus-2` | `a1637b930523f93ecf5290019a6c0f2cb1e003d3409afe1f7133ea4187ad3150` |
| `14-P-opus-1` | `59883129766119a451f13bb1a0e99779564b80a0cfec3b0181f67d20a01a9c86` |
| `14-S-opus-1` | `53ab4a74be930a476e1d0667823df0fd28beb45e769266d73a0bb24ec3652a14` |
| `14-W-opus-1` | `f65f51cfe06479e3f1fb2c75565eb5cb96426679cbc08a1d2fe94f02337d75cf` |
| `E4-P-opus-1` | `7ebbbd464cc77b3af769614f984e3d525af613735b16f61cb6e3260e74d73296` |
| `E4-S-opus-1` | `07bda1d5293d739d3862082770fc491ba0cf6f6f978bf5b5a02927021fb86990` |
| `E4-W-opus-1` | `509d7cbeaa7c6cf9c6569254f53d0559c621df7a49e04b41267c79230308b4d5` |
| `E5-P-opus-1` | `d6b94605f5c9c471478665380599473486e7668cc4217c1c3637705ca25a5a3b` |
| `E5-S-opus-1` | `678cfcf951e7b0d963d426e430788c78fd8b137dc19d3e4686271d8156445682` |
| `E5-W-opus-1` | `d5be4a889b8d3467bea2600863d66c016e62571c13d9b71ad767da9ed34011fe` |
