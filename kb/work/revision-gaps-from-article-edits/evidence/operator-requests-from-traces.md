# Who asked for each research-program edit, and how

Mined 2026-12-31 from session traces. Scope: the 21 commits
`0eea6adfe`..`9bd7a5f55` on `kb/articles/research-program.md`. Times are UTC
(local commit times are UTC+1). Traces are private: quotes are short, the rest
is paraphrased.

**Result.** For 16 of 21 commits the operator named the specific need. Two
came from agent diagnoses after a generic operator request to "check flow and
coherence". Two started from an outside reader's comment that the operator
pasted in and narrowed. One has no trace. No commit started from an agent's
unprompted remark or from an automated pass alone. No trace shows
`commonplace-revise` being run on the article in this period.

## Where the traces are

| Commits | Session | Status |
|---|---|---|
| `0eea6adfe` | none found | Absent from this checkout's reflog as a local commit; it arrived with the fast-forward pull of 12-31 07:48. No Codex, Claude, Pi or Antigravity trace here is dated 12-30. The origin of the change is unknown. |
| `e168235f9`..`bcb3d43f3` (8) | Claude Code cloud session `session_012CPazjcDaNyn7H8xg1PpxJ` (Fable) | Read in full through the remote-session tool. No local file. |
| `88d01292a` | Codex `01a2cb16-9e16-7fe1-9c0b-c247e4217c5c` (Astra) | Local. It also produced the recombination note linked from the article. |
| the other 11 of 12-31 | Pi `~/.pi/agent/sessions/--home-zby-llm-commonplace--/2026-12-31T07-49-25-642Z_01a2cb13-3e09-7586-a245-08f071f2637d.jsonl` (Astra) | Local. **This, not the Codex file, is the main session.** |
| `ec1b47e93` (CSS only) | Claude Code `a78256ce-42a6-481c-bfca-a77f08aaef2d` (Fable) | Local. Did not edit the article. |

Antigravity holds only headless Neon workers for this period, no operator
conversation.

## Commit by commit

### 12-30, cloud session (Fable)

| Commit | Time and request | Pointed at | First attempt |
|---|---|---|---|
| `e168235f9` | 11:50 "still pretty demanding … Maybe we should motivate it even better - this would nudge readers to add some effort, but also tell them what they lose if they don't"; 11:51 "So they can skip it in an informed way" | Missing motivation before the stool case | Operator unprompted. Agent diagnosed (payoff last, hard paragraphs unmotivated, reuse not announced) and drafted a signpost. Accepted. |
| `4bb5d1cd7` | 12:00 "the following two bets should be a list or in other way connected to the declaration" | Structure: a declaration detached from its items | Accepted. |
| `af5573409` | 12:03 "this is hard to understand the relation to the bets" | The paragraph saying either bet could fail | Corrected three times, next three rows. |
| `7d8ba2c55` | 12:05 "the fact that people help agents doesn't mean that agent's cannot work on their own" | Wrong implication; "Here again" suggests a repeated point | Corrected: the fix argued with the old wording. |
| `0b6f4230b` | 12:07 "Here you talk to the previous version of the article, not to the reader" | Text that answers the edit history | Fixed, then corrected again. |
| `44a441d2b` | 12:09 "Now you state it as a fact - I think it would be better marked as an assumption" | Hypothetical written as assertion | Accepted. Agent also made the second case parallel, unasked. |
| `52ba96ce5` | 12:25 "add something that would help a reader not knowing bitter lesson to understand what it is against" | Missing background for an outside reader | "This is good", with one follow-up, next row. |
| `bcb3d43f3` | 12:30 "might not be immediately understood as Commonplace. Can we link it somehow without too much further inflation?" | Unclear referent ("a wiki full of …") | Accepted, at equal length. |

Four commits in six minutes (`af5573409`..`44a441d2b`) repaired one paragraph.
At least two of the three corrections were to defects the agent's own previous
edit had introduced. Each edit was validated and pushed; none was reread against the
reader's position first. `commonplace-validate` passed every time.

### 12-31, Astra

| Commit | Request | Origin and outcome |
|---|---|---|
| `20e5541ca` (09:49) | Accumulated from several requests. 07:55 (Codex) link the notes that answer "llms cannot create new concepts"; 08:06 (Pi) "another case where a known researcher says that" (Levine); 08:20 and 08:25 link the new recombination note; 08:44 "initiative can be organized around" the unresolved frontier; 09:08 "we should add this to the article - it shows we are really Bitter Lesson aligned"; 09:09 "we also should invite others to join" | Operator raised every idea; the agent proposed placement and wording. Two corrections before the text settled: 08:23 the agent overclaimed Levine's meaning; 09:01 it misread the frontier as something agents must detect changes in, when it is work ready to do. |
| `88d01292a` (10:32) | 10:31 "we state they are logically independent - but I think the impression that makes is wrong" | Operator unprompted in this session. ChatGPT had made the same point in a comment the operator pasted into the Pi session at 08:39. That session's agent had not turned it into an edit. Accepted at once. Astra also amended the brief, the only article commit of 12-31 that did. |
| `6a946d65d` (10:54) | 10:36 "make another check for flow and coherence"; 10:38 "OK - do that revision", then ask Fable and Neon | **Agent diagnosis on a generic request**, plus the friction gate. The economics passage was the agent's proposal (09:12, 09:47), answering outside reviewers. Accepted. It also deleted the `e168235f9` signpost, see below. |
| `50c6eabac` (10:57) | 10:50 "add some formatting to make the reading easier - for example … mark it so that the reader can skip it easily" | Operator raised the need; agent designed six subheadings, a table and lists. Committed, then rejected as too much 40 minutes later. |
| `89bd887ea` (11:17) | 10:23 and 10:27 discuss competing programs; 10:29 make the comparison "a separate article"; 11:16 move it and link it | Operator raised it, though the agent had also favoured discussing neighbours. Agent chose the link position, which was corrected next. |
| `b6b777b84` (11:26) | 11:26 "should go into the traditional place in the ending" | Operator correcting the agent's placement. |
| `065d56aa0` (11:46) | 11:35 "too much formatting - it is a little bit cluttered. Maybe we need some longer paragraphs too?"; 11:38 add pull quotes; 11:39 quotes "should be much more self-sufficient"; 11:41 check for "breaking flow" | Operator unprompted, correcting `50c6eabac`. The agent's first pull quotes depended on context and were rejected. The friction gate (Fable) added two transition repairs. |
| `f7563c9bb` (13:01) | 12:31 "someone for human or agent - I think this might be confusing"; 12:32 "there is a flow problem around this paragraph" | Operator unprompted. Both defects came from the agent's edits (`20e5541ca`, `065d56aa0`) and survived later coherence checks. Agent's diagnosis of the second: solution given before the problem. Accepted. |
| `b2f686f4d` (13:07) | 12:33 pasted ChatGPT comment: the article undersells the wiki as a mechanism of discovery; 12:34 "really important - but I don't want to inflate the article too much"; 13:02 "now revise"; 13:07 first bet needs "something about organization - it is a full system - not just agents" | Outside comment, endorsed and narrowed by the operator. The agent had raised a related argument at 08:28 and the operator had parked it. The system-not-agents point is the operator's own, a repeat of one made at 08:34 (Codex) about the recombination note. |
| `a3f630088` (13:21) | 13:14 "check again flow and coherence"; 13:19 "apply also the rest accordingly to your judgement, but try not to break the flow" | **Agent diagnosis on a generic request**, with the friction gate. Accepted at the time. It introduced "The same reasoning applies", rejected later. |
| `7115d37df` (13:34) | 13:30 pasted Fable comment: name an agenda, promote retrieval; 13:32 "I don't want to add agenda now", but retrieval could be more significant | Outside comment, narrowed by the operator. Agent proposed two sentences; accepted. The chat that produced the Fable comment was not found. |
| `9bd7a5f55` (13:49) | 13:47 "it is not that the same reasoning applies … we use the same argument but in a different way" | Operator unprompted, correcting a false parallel the agent wrote in `a3f630088`. Accepted. |

### The comparison article

The operator had it drafted at 10:57. The first draft was a decision guide
("What should the next hundred agent runs buy?"). All 44 assessments ran on it.
Fable and Neon both found that it hands the reader the diagnosis. The agent
proposed to fix that. The operator instead changed the commission: 11:07
"resign the ambition"; 11:08 "humble and short with links to the programs
themselves". An intermediate rewrite was also discarded. After the scope of
this workshop (14:43, `078472206`) the operator corrected the framing again:
Commonplace also asks "all the other questions".

## Automated and independent reviews

On the article itself, only two report criteria ran on 12-31, never the
standard gate set. The full set ran on supporting notes and the comparison
drafts.

| Time | Run on the article | What it reported | Effect |
|---|---|---|---|
| 10:36 | friction (Opus) | Five weak joints in the argument, mostly bet 2; opening ("never trained another model") seems to conflict with bet 2 | Agent used the conflict and the bet 2 joints; it declined to add a caveat for the autonomy joint |
| 10:40 | friction (Fable), critique (Neon) | Cheaper methods do not imply more discoveries; training-only team unfairly handicapped; more candidates do not repair a poor score | Integrated into `6a946d65d` |
| 11:42 | friction (Fable) | Two weak transitions | Integrated into `065d56aa0` |
| 13:03 | friction (Fable), critique (Neon) | Automating organization does not show the method scales | Limits named in `b2f686f4d` |
| 13:14 | friction (Fable) | Direction of the capability effect asserted, not derived | Agent called it a research question, not an editorial defect; operator agreed |

The findings I read concern **support for claims**. None matched a
need the operator raised by hand: motivation, orientation, referents, clutter,
link position or the false parallel. I read the reported summaries and the
retained 10:36, 13:03 and 13:14 results, not every finding.

The better reader-facing diagnoses (crowded concept section, abrupt
transitions, change of subject before the economics section) came from the
agent's own straight-through reread, which it did alongside the gate.

The skills named in the traces were `cp-skill-edit` (12-30 and Codex),
`cp-skill-write`, `cp-skill-ground`, `cp-skill-ingest`, `cp-skill-connect` and
`cp-skill-review`.

## What the operator said about the process

- **Reviews breed caveats.** Said in four sessions on 12-31
  (08:13, 09:26, 09:43, 09:52). 08:13: "fixing the small issues found by the
  reviews sometimes lead to unreadable notes". The same instruction was typed
  each time.
- **Editing breaks flow.** Three sessions, nearly the same words (09:40,
  09:53, 10:16): run a revision for flow and coherence "because they often
  break after heavy editing".
- **Motivation first.** 08:31, on the recombination note: "start with the
  motivation - then example - then more explanation", because "the reader
  would understand what to expect and what is important for the argument".
  This followed an earlier request (08:29) for a concrete example in the
  intro, which the agent met by opening with the example.
- **Genre.** 08:49: "this is a reasearch program - not a closing report". The
  agent agreed it had applied the standard for reporting results.
- **Length is a constraint on every addition.** 12-30 12:30, 12-31 09:12 and
  12:34 all ask for the gain without inflating the article.
- **Titles with "can" or a near-tautology** claim too little (09:15, 09:17,
  12:50, 12:53). About supporting notes, not the article.
- No remark was found that explicitly contrasts human with agent readers in
  these sessions. That premise is stated in the request for this workshop.

## Misread, declined or undone

1. **An operator-requested signpost was removed by the next agent.**
   `e168235f9` added the motivation and skip instructions the operator asked
   for. Astra deleted most of it in `6a946d65d`, saying it sounded like
   "apologizing to the reader". The article's brief never recorded the
   request: the cloud session reported "The brief is unchanged". The reason
   stood only in the commit message. Astra did list the removal in its report
   at 10:44, without saying it reversed an operator request. Six minutes later
   the operator asked again for a way to let readers skip a long example.
   Whether they had noticed the removal is not recorded.
2. **An unadopted reader pass was available.** At 10:36 Astra loaded
   `kb/work/research-program/reader-perspective-pass.md`, a trial prompt that
   targets passages where "the reader cannot tell why the author is saying
   this now". The needs above still had to be raised by hand afterwards, so
   having the prompt in context was not sufficient in this one case.
3. **Overcorrection.** Formatting went from none to six subheadings, then back
   to two (`50c6eabac`, `065d56aa0`).
4. **Agent fixes that addressed the operator, not the reader:** `7d8ba2c55`.
5. **Findings declined with a reason:** caveats on autonomy, thresholds and
   protocols, expanding the comparison, and Fable's request for an agenda
   (declined by the operator).

## Synthesis

### Commits by origin

| Origin | Count | Commits |
|---|---:|---|
| Operator named the need, no prior agent proposal of it in that session | 16 | `e168235f9` `4bb5d1cd7` `af5573409` `7d8ba2c55` `0b6f4230b` `44a441d2b` `52ba96ce5` `bcb3d43f3` `20e5541ca` `88d01292a` `50c6eabac` `89bd887ea` `b6b777b84` `065d56aa0` `f7563c9bb` `9bd7a5f55` |
| Operator approved an agent proposal, after a generic "check flow" request | 2 | `6a946d65d` `a3f630088` |
| Outside reader's comment, selected and narrowed by the operator | 2 | `b2f686f4d` `7115d37df` |
| Agent unprompted | 0 | |
| Automated pass alone | 0 | Gate findings contributed to `6a946d65d`, `065d56aa0`, `b2f686f4d`, `a3f630088` |
| Unknown | 1 | `0eea6adfe` |

`20e5541ca`, `89bd887ea` and `b2f686f4d` are mixed; each is filed under its
main source. The operator's requests in seven commits (`7d8ba2c55`,
`0b6f4230b`, `44a441d2b`, `b6b777b84`, `065d56aa0`, `f7563c9bb`, `9bd7a5f55`)
corrected text or layout an agent had introduced in this same series.

### Needs the operator raised by hand

Counted once per commit where the need appears, so a commit can count twice.
The categories are mine.

| Need | Count | Commits |
|---|---:|---|
| Wrong or misleading implication (false parallel, hypothesis stated as fact, bets seeming unrelated, help mistaken for failure, agents where the system is meant) | 5 | `7d8ba2c55` `44a441d2b` `88d01292a` `b2f686f4d` `9bd7a5f55` |
| Presentation and pacing: lists, formatting, clutter, link position, pull quotes | 4 | `4bb5d1cd7` `50c6eabac` `b6b777b84` `065d56aa0` |
| Missing idea or connection to other work (objection, frontier, invitation, neighbours, organization, retrieval) | 4 | `20e5541ca` `89bd887ea` `b2f686f4d` `7115d37df` |
| Orientation of an outside reader: unknown background, unclear referent, text addressed to a past draft | 4 | `52ba96ce5` `bcb3d43f3` `0b6f4230b` `f7563c9bb` |
| Local relation or order unclear: how a passage bears on what precedes it | 3 | `4bb5d1cd7` `af5573409` `f7563c9bb` |
| Motivation: why invest attention here, what is lost by skipping | 2 | `e168235f9` `50c6eabac`; also 08:31 on the recombination note |

Motivation is rare by count, but the operator raised it in three separate
sessions and an agent undid the one edit that met it.

### Candidate gaps this evidence suggests

- No gate run on the article looks for the reader-facing needs above; the two
  criteria used test argument support.
- Operator rulings made during an edit are not carried to the next agent
  unless someone updates the brief.
- Agents do not check their own replacement text for leftovers of the
  conversation, or for new false implications.
- Two standing instructions (limit caveats; reread for flow after heavy edits)
  are retyped by the operator in each session.

## Limits

One article, one operator and two days. Origin is judged from the visible
exchange; ideas the operator took from chats outside these traces look
unprompted here. Encrypted messages between Codex subagents were not readable.
