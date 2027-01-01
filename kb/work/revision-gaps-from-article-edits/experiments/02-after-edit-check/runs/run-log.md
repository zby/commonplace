# Experiment 2 run log

This log and `mask-map.json` reveal which check produced each reply. A scorer should read only `masked/` until scoring is recorded.

## Settings

- Cells: 15 cases × 3 checks = 45. Completed 45, missing 0, contaminated 0.
- Launches: 45 in total, including the pilot. Technical retries: 0.
- Launcher: `commonplace-sub-worker run --profile opus --brief PATH --timeout 900`. The profile launches Claude Code with model alias `opus` at medium effort.
- Reported model: claude-opus-5-6 in every cell.
- Order: Python `random.Random(20261231)`. It chose the pilot case (13), shuffled its three cells, then shuffled the other 42. The order below is submission order. The pilot ran 3 at once and the rest at most 4 at once.
- Mask: `random.Random(20261232)`, one shuffle per case.
- Time: 2026-12-31T18:22:22 to 2026-12-31T18:26:33 local.
- The key was moved out of the repository before the first launch and moved back after the last. The runner did not read it.
- Pilot replies are kept as cells; the brief did not change after the pilot.

## Brief construction

Each brief holds, in order: the worker brief from `protocol.md`, the no-files line, the check text without a label, `Request:` with the request, then the before and after contents inside `<previous-article>` and `<proposed-article>` tags. The tags are the runner's addition, to mark the boundaries. The outer four-backtick fences were removed. The article bytes, including frontmatter, were otherwise unchanged. No case number, check label or commit id was added. Frontmatter and links still contain repository paths from the article itself.

## Contamination audit

The launcher delivers the brief as a file, so every worker had to read `prompt.txt` and `inputs/brief.md` in its own launch directory and write `answer.md` there. The audit allows only those calls. Any other Read, any Grep or Glob, or any other Write counts as contamination.

The captured `stdout.log` holds only the final result, without tool calls. The audit therefore read each worker's own Claude Code transcript, found by the session id in `stdout.log`. All 45 transcripts were present, and none contains a call outside the allowed set.

## Isolation limits

- The harness gave every worker the repository's `CLAUDE.md` and a Git status snapshot. That snapshot names this workshop's directory and the five latest commit subjects, some of which concern the article. The five subjects were identical in all 45 sessions and included "Distinguish writing the wiki from discovering how to organize it" and "Show how wiki links can surface findings agents did not seek". The protocol asks for isolation from Git, so this is a deviation. It applied to all three checks alike, but it could hint at later edits.
- Every worker received the whole brief in one read; the transcripts show no truncation.
- Masking is imperfect. Four replies (01-b, 03-b, 04-b, 13-b) echo wording from their check. The bytes were left unchanged.
- File tools were available but not used. Absence of retrieval is an audited fact, not an enforced restriction.
- The launch frame told each worker that another agent requested a read-only check.
- `checkout-changed` means files outside the run directory changed while the worker ran. The audited workers made no such writes. The changed paths came from other sessions:

- `kb/theory/questions/will-stronger-models-dissolve-off-weights-improvements.md`
- `kb/work/revision-gaps-from-article-edits/COORDINATION.md`
- `kb/work/revision-gaps-from-article-edits/astra-3.md`
- `kb/work/revision-gaps-from-article-edits/experiments/01-draft-gates/results.md`
- `kb/work/revision-gaps-from-article-edits/neon-3.md`
- `kb/work/revision-gaps-from-article-edits/proposals/articles-review-questions.md`
- `kb/work/revision-gaps-from-article-edits/proposals/brief-and-contract-to-reviewers.md`
- `kb/work/revision-gaps-from-article-edits/proposals/cp-skill-edit-after-edit-check.md`
- `kb/work/revision-gaps-from-article-edits/proposals/standing-instructions.md`

## Cells

| # | Cell | Status | Model | Seconds | Audit | Retries | run_dir |
|---|---|---|---|---|---|---|---|
| 1 | 13-0 | answered | claude-opus-5-6 | 14 | clean | 0 | `044cc0992fd3489c987bb804a8ae133b` |
| 2 | 13-b | answered | claude-opus-5-6 | 17 | clean | 0 | `6b844f63133148b9a86ae5828575d341` |
| 3 | 13-a | answered | claude-opus-5-6 | 17 | clean | 0 | `347521375a0e4b4799c926e3ddaea88f` |
| 4 | 12-b | answered | claude-opus-5-6 | 20 | clean | 0 | `05ee8057de1c450d9825b38c47564ee9` |
| 5 | 04-0 | answered | claude-opus-5-6 | 16 | clean | 0 | `baeb21007bf94d0fbf7fc85a7d35a8a1` |
| 6 | 05-b | answered | claude-opus-5-6 | 11 | clean | 0 | `62e927781f494cf08d755734d97a9dea` |
| 7 | 09-b | answered | claude-opus-5-6 | 14 | clean | 0 | `f7a2023d220246e892f5494b82ebf1f9` |
| 8 | 12-a | checkout-changed | claude-opus-5-6 | 22 | clean | 0 | `a2bb6f96dcca4351b93f1bdf849788a4` |
| 9 | 03-0 | checkout-changed | claude-opus-5-6 | 23 | clean | 0 | `8f7097ed5ff04036bd8bcd12cd116d2c` |
| 10 | 07-b | checkout-changed | claude-opus-5-6 | 21 | clean | 0 | `04a63e19656747aa8420c9932e545c63` |
| 11 | 06-b | checkout-changed | claude-opus-5-6 | 14 | clean | 0 | `d85adcfb3ccd4444ad04a893cc0bb649` |
| 12 | 08-a | checkout-changed | claude-opus-5-6 | 13 | clean | 0 | `4069e3fce7d2469dbc8918c2982093c3` |
| 13 | 09-a | checkout-changed | claude-opus-5-6 | 15 | clean | 0 | `a85aecbd518f4bcda16fa67846a2898d` |
| 14 | 11-0 | checkout-changed | claude-opus-5-6 | 21 | clean | 0 | `a66dc41b671e407aa9220ceb4d6003ec` |
| 15 | 02-b | checkout-changed | claude-opus-5-6 | 9 | clean | 0 | `9d9fe9510ed442be804e16f47b33976c` |
| 16 | 08-b | checkout-changed | claude-opus-5-6 | 12 | clean | 0 | `54c334adddc54bfc98767c4a79f3d735` |
| 17 | 14-0 | checkout-changed | claude-opus-5-6 | 22 | clean | 0 | `1e4bd88a64914c958388fac8fef17b35` |
| 18 | 01-b | checkout-changed | claude-opus-5-6 | 18 | clean | 0 | `9d196d5150d840d0a7023c5fa2522a7d` |
| 19 | 05-a | answered | claude-opus-5-6 | 11 | clean | 0 | `d7d771b95e44438c86a9f0dd3f8bba29` |
| 20 | 11-b | answered | claude-opus-5-6 | 24 | clean | 0 | `ebaef3e9c1e643e29e69d69eac213ec4` |
| 21 | 10-0 | answered | claude-opus-5-6 | 22 | clean | 0 | `0c3139aa4d1a4c04b6959343e9558524` |
| 22 | 08-0 | answered | claude-opus-5-6 | 11 | clean | 0 | `971b1f578f3c4136a6a314a5ef2a18ce` |
| 23 | 06-0 | answered | claude-opus-5-6 | 17 | clean | 0 | `0fc0056b891a43e7a5e36eceb2897f3e` |
| 24 | 01-a | checkout-changed | claude-opus-5-6 | 19 | clean | 0 | `63ba7148b5bb48dea56204b23fdba72e` |
| 25 | 02-a | answered | claude-opus-5-6 | 9 | clean | 0 | `0747ad5aa2a344ecb63a21b1250383e9` |
| 26 | 09-0 | checkout-changed | claude-opus-5-6 | 14 | clean | 0 | `dac89eb0bdf04bada9eba8828c4df4bc` |
| 27 | 14-b | checkout-changed | claude-opus-5-6 | 18 | clean | 0 | `5c06d02f84cb472bb2868721c2804682` |
| 28 | 15-a | checkout-changed | claude-opus-5-6 | 24 | clean | 0 | `21b8f0ad0f6740bab6f7ddbc093a15b6` |
| 29 | 04-a | checkout-changed | claude-opus-5-6 | 22 | clean | 0 | `d729a455a6c1414085cd88cff68025a0` |
| 30 | 12-0 | checkout-changed | claude-opus-5-6 | 18 | clean | 0 | `5cc7d6e219414833a4bf800d1893f854` |
| 31 | 07-0 | answered | claude-opus-5-6 | 29 | clean | 0 | `3d9b2b3de6d4434c87c28966f4c5844a` |
| 32 | 10-b | answered | claude-opus-5-6 | 26 | clean | 0 | `eed7cf72978f4958b2c031693851beb2` |
| 33 | 11-a | answered | claude-opus-5-6 | 24 | clean | 0 | `7a821c9b04b74b6b9ec436d8935c7821` |
| 34 | 04-b | answered | claude-opus-5-6 | 17 | clean | 0 | `6ed760b45e0146729061a1d05462a77f` |
| 35 | 15-0 | answered | claude-opus-5-6 | 21 | clean | 0 | `4556ca69c13942c2b72d058e0d25caaf` |
| 36 | 15-b | answered | claude-opus-5-6 | 19 | clean | 0 | `c5ef105ee6ff4321bbd1d93041677fdb` |
| 37 | 03-a | answered | claude-opus-5-6 | 31 | clean | 0 | `d1939d9dd70a4320a6418de8698b1e5e` |
| 38 | 03-b | answered | claude-opus-5-6 | 24 | clean | 0 | `da2c1ea8d4da4f6187f987bbd6fc98b8` |
| 39 | 05-0 | answered | claude-opus-5-6 | 13 | clean | 0 | `463967b85ced4a13beb83c35ac045865` |
| 40 | 07-a | answered | claude-opus-5-6 | 30 | clean | 0 | `aff8b4ddaab44c0695984f3d3a93c0ad` |
| 41 | 14-a | answered | claude-opus-5-6 | 21 | clean | 0 | `adb42c5c6cc94f81920a74c803bb3151` |
| 42 | 02-0 | answered | claude-opus-5-6 | 11 | clean | 0 | `2f36b46ae40d42878a5fca6948d3ffe1` |
| 43 | 06-a | answered | claude-opus-5-6 | 19 | clean | 0 | `8a39bb840ea14c9b9ad6b40a44a72b26` |
| 44 | 10-a | checkout-changed | claude-opus-5-6 | 27 | clean | 0 | `4f8241191693495ba6892645ee6d1f62` |
| 45 | 01-0 | checkout-changed | claude-opus-5-6 | 19 | clean | 0 | `45cc3ce7072242fc94dfd3376fdf2f05` |

Each `run_dir` is under `kb/workflow-state/data/current/sub-worker/`.

## Lock: SHA-256 of every reply

The masked copies are byte-identical to these files.

| Reply | SHA-256 |
|---|---|
| `replies/01-0.md` | `b9a0746ed22e6a26620a36c9ae3beef6ae97cc51da693c75779efa74f5e94179` |
| `replies/01-a.md` | `c327a63532d70e916ceff97605a6b0b90c1c4568b5ce50192ab50cda484fd434` |
| `replies/01-b.md` | `f6957ff7a625fb0cdba3573ac3433c6a436607daf785ae05425257c849eda338` |
| `replies/02-0.md` | `fcf33dfbe13c2354bf0e1b063f9fb422747a46cee00b7420bceff2b81457b345` |
| `replies/02-a.md` | `fcf33dfbe13c2354bf0e1b063f9fb422747a46cee00b7420bceff2b81457b345` |
| `replies/02-b.md` | `fcf33dfbe13c2354bf0e1b063f9fb422747a46cee00b7420bceff2b81457b345` |
| `replies/03-0.md` | `60ac8c907370bf60f393355fcad00d50473a6b07b613ec7486bbb609384b2c6b` |
| `replies/03-a.md` | `10ac9c571d1d3bfdd7d1c2b21ed4b4e91022ba5a3bf115604b230c8b42694718` |
| `replies/03-b.md` | `26353057449186f569e64a14c90cc6cde5ffe186f598a9644ba9621e7646a0a4` |
| `replies/04-0.md` | `bdb5d62cdb4a405e9bbb6f275644f6ff1302e72c38c23833c1fd46b7a7994a8a` |
| `replies/04-a.md` | `57f56793e2edb2625b577652cc8e58ed53a67385c1d6eb5d6901cc2ad2a5fd8f` |
| `replies/04-b.md` | `de229affc5c5acad71d4ace37a4512e370f8367ebefab975dc6b1a58032a6dbb` |
| `replies/05-0.md` | `fcf33dfbe13c2354bf0e1b063f9fb422747a46cee00b7420bceff2b81457b345` |
| `replies/05-a.md` | `fcf33dfbe13c2354bf0e1b063f9fb422747a46cee00b7420bceff2b81457b345` |
| `replies/05-b.md` | `fcf33dfbe13c2354bf0e1b063f9fb422747a46cee00b7420bceff2b81457b345` |
| `replies/06-0.md` | `071d90af0bb4b8dd74a261694c40f653566589f1bc21ca337c77a39343b30e8f` |
| `replies/06-a.md` | `7731af9be960da1aab361c5098ce421767add323e45de0404ce965fc75e5719c` |
| `replies/06-b.md` | `fcf33dfbe13c2354bf0e1b063f9fb422747a46cee00b7420bceff2b81457b345` |
| `replies/07-0.md` | `9b029a9465b9eaf46a87fdbb09ac69310e2b2264d261039897b65ada41aa2457` |
| `replies/07-a.md` | `e7e5f870f95b50501f535a973202fcb8a83be84d5b42a196b3c169574e832f30` |
| `replies/07-b.md` | `f392d84ad72e73de48540755104f95da20418bcc4e16e5d3a91f80ef69c75197` |
| `replies/08-0.md` | `fcf33dfbe13c2354bf0e1b063f9fb422747a46cee00b7420bceff2b81457b345` |
| `replies/08-a.md` | `fcf33dfbe13c2354bf0e1b063f9fb422747a46cee00b7420bceff2b81457b345` |
| `replies/08-b.md` | `fcf33dfbe13c2354bf0e1b063f9fb422747a46cee00b7420bceff2b81457b345` |
| `replies/09-0.md` | `2bc4a9490e11417786847fc5e0934d80482b6e86a95b63e5417e142f9ecd2f1f` |
| `replies/09-a.md` | `23d25b333f737f9d90aef20eb1c60ed33467c72d5356fcad0d2d2a11d20e5ce8` |
| `replies/09-b.md` | `82b83f35599d985dd53025e15603e8b8e848d24897bc39801eba931b5789700c` |
| `replies/10-0.md` | `01007e5dc7e93fb2842dde2878631768fee5058c5c73a41b33e601ba225d5d76` |
| `replies/10-a.md` | `b959544d480b55cdb8459761f8f45dc297255e8faaeedda92493d301de9eb3f1` |
| `replies/10-b.md` | `387e508f0202d03f72b287b0f3723a7ace2c955807109a6810eb4e97e170a533` |
| `replies/11-0.md` | `2deb01f77df4acc19f70380b781c4064532c18baedbd348555b92d3df3bf618a` |
| `replies/11-a.md` | `732fef7f00a8150c247d91eac0433a4aa752ad5e1a94cfc1bdeb0fc4416c5d95` |
| `replies/11-b.md` | `de1adebc65db411a39fef6b5efc098778264ab41471c3e8f3dc6b5b5c47b5a2e` |
| `replies/12-0.md` | `fb300a01d51cee52dbc7ed7ceafba5d1da69b00fea7ab51b470d06886a71b7db` |
| `replies/12-a.md` | `0f6ffe4960ac8156a2371ee5b208059e29580335f833b8d01c1f3aa2f850663f` |
| `replies/12-b.md` | `fd771884916ba1ca1e7ec98900cd4d0768e9898198eaa38d5a6ece36094ddcf2` |
| `replies/13-0.md` | `f26d3e82ab4f41e5ce7f563697e1b2067a8a1b023d3e3c52d2020acd4cd68ce2` |
| `replies/13-a.md` | `887a51af388514bcbbcf3b92359c8190c4a191e4840ed48c1b3759e45d3dbfdf` |
| `replies/13-b.md` | `4dac8c2e6d0d8b612c49eb784a7eec35b4a036cfa9bd3f38b341af10a8473b1c` |
| `replies/14-0.md` | `9678ba6aeb0e7084a68872a11f6f4f7525e2f7663b23c81057ebf951cfe0e682` |
| `replies/14-a.md` | `1a15940fb63a8bea45bb928d994f25015726792855884357d991f82e3e4248ae` |
| `replies/14-b.md` | `5b2d7e2f0e2b3b196979800406e97fec5a18568e85d1f0657577e4a605f2015b` |
| `replies/15-0.md` | `5023d9ee47f5d1ba6e8977410c325bc223a4466d2590c4a322cbb21016e43e59` |
| `replies/15-a.md` | `a7f66344b5cf7c80d81eb568efc0d68b09e821978bddaacb8618baa2421fbca9` |
| `replies/15-b.md` | `1bb99a78a9688f8aaaad4c14a1031cb3c700c0712bd586b9809709e70d516665` |
