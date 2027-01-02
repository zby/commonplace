# Checks for generate-and-test learning

These checks test whether a [generate-and-test learning](./generate-and-test-learning.md) loop governs the specified changes. The [loop note](../generate-and-test-learning-requires-search-evaluation-and-retention.md) states what that mechanism requires. The results say whether a test that can reject governs a retained class of changes, not whether those changes can be described as a choice among alternatives.

Apply the checks when revising the mechanism or its boundary. Report affected cases before revising their expected
placements. Keep case numbers stable and make changes to assumptions
explicit.

Describing an update as a choice among alternatives does not place it
inside. An analyst can compare possible weight changes
in case 5 even when the trainer computes a step directly. The trainer need
not represent those alternatives. By contrast, in case 25 the validation
score actually governs checkpoint choice. An account that calls both
comparisons implemented tests has lost the distinction.

Each case gets one of three results at a named level. *Inside* means a test
that can reject governs the named class of changes. *Degenerate* means the
change is retained and used but nothing could have refused it, as in a
direct update. *Not learning* means nothing is retained and used at that
level, or no process of the system produced the change.

These cases check selected boundaries. Unchanged answers do not prove that
the entire scope is unchanged. Report any additional scope difference the
proposed change exposes.

Adopted 2026-11-21 with the definition. Cases 1–20 were placed while the
definition was drafted. Cases 21–23 were open. Later on 2026-11-21 the
operator removed the legible, addressable store from the conditions. That
change flipped cases 5 and 16 and added cases 24 and 25.

On 2026-11-22 the definition was rewritten. It no longer ties the term to
self-improvement, no longer distinguishes an open from a fixed criterion, and
no longer mentions correction. It adds the ladder of what naming a boundary
adds. That rewrite flipped case 14 and settled cases 21 and 23. Later the
same day the definition adopted the loop note's causal wording for
evaluation, which settled case 22.

On 2026-12-15 the operator added the horizon over which a claim is read. It
defaults to the system's whole future, or until the system removes the
change on purpose, and is stated only when readings conflict. The operator
also placed a product inside the system when the system stores it and
its later work consumes it. Permanence is no longer a membership condition.
That change flipped case 12 at the level of the current schedule. Cases that
state no horizon are read at the default, as they were written, and none of
them flips.

The change from a learner classification to a view preserves the numbered
verdicts as mechanism judgments on their stated readings. In particular,
case 21 treats the count as a trigger. The count alone would not settle
whether a different implementation evaluates a proposed block.

On 2027-01-02 the mechanism was renamed generate-and-test learning and the
name of the view, "selection-based learning", was retired. The same day the
operator admitted direct updates as the degenerate case, whose test is a
no-operation, and ruled that a check on a necessary condition counts as a
first filter for whether a change makes later work better. Condition S
(selection) became T (test). Placements that read "outside" because only
that condition failed now read "degenerate", and placements that failed
retention now read "not learning". All 26 cases were rerun against the
revised definition and none moved. Cases 27–33 were added for lines the
definition draws that no earlier case covered. Also that day the operator
decoupled retention from behavior-determining organization: a product the
system stores and later consumes is retained for the horizon over which it
is consumed, and whether
it is organization is left to that term's definition. No case moves,
because condition R never required organization.

## Tests for changes to the loop account

1. **Process, not outcome.** No condition may require that a change improved
   the system, or that the system can later correct a kept change. Citing
   the term as evidence that the system improved or corrects itself is a
   misuse.
2. **One fixed measure is inside.** Evaluation by one fixed measure and
   evaluation across several measures both count. A proposed condition that
   puts a system outside because it evaluates by one simple measure, or
   because it never revisits a kept change, is a scope decision.
3. **Name the system and the level; state the horizon when it is not the
   default.** Run the checks on the named system and the named class of
   changes, at the default horizon unless the case states a shorter one. A placement
   at a short horizon is not a placement across tasks. A test run outside
   the named system can govern its changes. It does not make the system
   self-improving or double-loop. Do not credit an automated loop with
   tests or criterion revisions its designers make elsewhere.
4. **A readable store is not a condition.** Where the change is held does
   not decide whether the loop operates. A proposed condition that puts a system outside
   because its retained contents are opaque or unwritten is a scope decision.
5. **A change reports the cases it flips.** Run the proposed wording against
   the cases below. Report additional changes of scope even when no numbered verdict
   flips. A change that flips a case is a scope decision for the operator.

## How to read a case

Each case is checked on two conditions at a named level. Some rows also
place the case on the ladder.

- **R, retention.** The change is to something the named system retains, and
  its later work uses it. Where the change is held does not matter.
- **T, test.** A change of the named class is proposed. It is evaluated on
  whether it makes later work better, and the result decides whether the change
  is made, or undone if already made.
  The evaluation need not be a separate stage or actor, but it can reject
  the change, and the rejection is an event distinct from producing the
  next candidate. It may apply one fixed measure or compare across several
  measures. A check on a necessary condition, such as syntax, viability or
  feasibility, counts as a first filter: it refuses candidates that cannot
  make later work better and shows nothing about the rest.
  A direct update, in which the evidence determines the change, fails T. So
  does a change written automatically or on a trigger, and so does recording
  scores while installing every candidate.
  Judge whether rejection is possible over the proposals the decision is
  specified to handle.
  For example, a compiler that blocks installation on syntax errors passes
  T for source text even if the generator guarantees valid syntax. If the
  input type itself rules out syntax errors, that test alone fails T.
  Check separately whether this generator can trigger a rejection (case 23).
- **Result.** *Inside* when R and T hold. *Degenerate* when R holds and T
  fails. *Not learning* at the named level when R fails, or when no
  process of the system produced the change (case 33). This second ground
  takes precedence over *degenerate*.
- **Level.** The class of changes. One system can be degenerate for one class
  and inside for another.
- **Horizon.** The period over which the change is retained and consumed.
  One system can be inside at one horizon and not learning at a longer one. A
  product that is only delivered is outside the system at every horizon;
  case 4 already applies this test to the repaired documents.
- **Ladder.** *Self-improving* when the named system also runs the
  test. *Double-loop* when the named system can revise what it selects
  by, so that a different criterion governs later decisions of the class
  ([single-loop and double-loop](./single-loop-and-double-loop-learning.md)).
  A different verdict under the same criterion is not a different criterion.
  Where a case does not specify the capacity, the kind is undetermined.

A finding that the loop operates requires R and T. In stipulated cases,
unless a branch says otherwise, later work uses the kept change at the
named level, and a case marked single-loop assumes the named system cannot
revise the deciding criterion. No case assumes improved capacity unless it
specifies the comparison.

Some rows add a remark on **correction**. It is additional description, not
part of the loop test, and no verdict depends on it. Correction is
*targeted* when later evidence can count against a particular kept change,
*bundle* when it can only restore an earlier state, and *none* when a kept
change is only ever displaced by a higher scorer.

## Stipulated cases

| # | System, store and decision | Expected result and discriminator |
|---|---|---|
| 1 | A team keeps a routing rule after weighing saved searches against misrouting. Later failures can lead it to revise the rule. | Inside: R and T, with evaluation across several measures. The team selects its own rule, so it is self-improving for this class. Kind undetermined. Revised weights on saved searches against misrouting for later cases would show criterion revision; correcting this one rule does not. If later work is worse, the team made a bad selection. It did not cease to use the process. |
| 2 | A service appends every interaction to a log that its later replies search. A later tool can edit the log, but nothing selects which entries to keep. | Degenerate: automatic storage evaluates no entry, so R alone does not give T. Keeping everything is not a fixed measure, because no result depends on the entry. Introducing the logging is a different class of change, which could be selected. |
| 3 | The team in case 1 still weighs the reasons, but no later round can challenge its decision or act differently in response to an error. | Inside on R and T. "Can be rejected" applies when the change is proposed. No condition requires that a kept change can be revisited. |
| 4 | A link repairer keeps a patch exactly when its fixed validator passes. Separately, the maintaining team reviews where that test suffices, changes the validator after bad repairs, and weighs ambiguous repairs itself. | Repairer alone: inside on R and T, since the validator is one fixed measure; single-loop. R holds only if later repair runs consume the repaired documents. If the documents are only its output, the repairer retains nothing of its own and is not learning. Team plus repairer, for repairs: inside, double-loop, because the team changes the validator. |
| 5 | A team judges whether to deploy a better model release, but the training run retains only numeric weight updates under a fixed loss. | Depends on the level. Weight updates: degenerate. The steps here are assumed unconditional; each is a direct update, so no update is proposed and none can be rejected. The deployment verdict does not control which weight updates are made. Release choices: inside on R and T, provided later work uses the deployed release. The model alone learns by a selection the team performs; the model with the team is self-improving for release choices. Kind undetermined. **Flipped 2026-11-21:** the earlier placement was outside, because the weights are not a readable store. |
| 6 | A team keeps an unexplained prompt variant after weighing mixed outcomes and revisits the choice on new evidence. By stipulation it never formulates or criticizes a claim about why the prompt works. | Inside on R and T. Kind undetermined, because reconsidering a prompt need not revise how later prompts are judged. Neither an explanation of the prompt nor a measured downstream gain is required for the loop to operate. Outside the [theory builder](./theory-builder.md) definition, which requires criticism of what a stated theory says. |
| 7 | An automated builder criticizes what a retained theory says but must select the highest-scoring revision. | Inside on R and T, single-loop. Correction (additional description) depends on what the score takes in. **7a:** the score is a fixed test that takes in nothing new, so yesterday's winner is displaced only when a candidate scores higher, as in case 9: none. **7b:** the failed prediction enters the score or removes the criticized theory from the candidates, as in case 10: targeted. |
| 8 | As in case 7, but the same loop can reject the score winner for a stated reason about future work and can later correct that judgment. | Inside, with evaluation across several measures. A standing exception already allowed by the criterion can defeat this score winner without changing the criterion. Double-loop only if the system can revise what counts for later theory choices; the stipulation leaves that open. |
| 9 | A search keeps the highest-scoring prompt variant on a fixed benchmark. A new variant replaces the kept one only by scoring higher on that same benchmark. | Inside on R and T, single-loop. Correction (additional description): none. The earlier choice is overwritten, never found wrong. |
| 10 | As in case 9, but kept variants are scored again on tasks that arrive later, and a variant is dropped when its score on them falls below the threshold. | Inside, single-loop: the later score controls whether the variant is kept. Correction (additional description): targeted. Nothing in the loop can ask whether the score is the right one. |
| 11 | A problem solver stores a new rule for every subgoal it solves, applies stored rules to later subgoals, and never removes one. | Degenerate: automatic storage. Nothing evaluates a rule and nothing can be rejected. |
| 18 | A nightly job keeps a readable table that ranks help articles for a search box. It raises an article's rank when users click it and lowers it when clicks fall off. Nothing in the job can change the rule. | Degenerate. The rule updates the table directly from its input. Nothing is proposed and nothing can be rejected. This is a direct update. |
| 19 | A code-review bot keeps a readable list of rules and applies them in later reviews. It adds a rule when the same class of bug has been reported five times. It never changes a rule, and when two rules conflict the older one wins. | Degenerate as described: a count trigger. Five reports say when to write a rule. Nothing evaluates the rule that is written. Inside and single-loop only if a check evaluates the drafted rule and can reject it. |
| 20 | A wiki receives every page from an external feed automatically. Editors read it while working and delete pages that prove wrong. | Depends on the level. The imports are automatic and degenerate. The deletions are tested and inside. |
| 21 | A script adds a sender to a blocklist after ten reports about that sender. A moderator removes wrong entries. Compare PRODIGY, an explanation-based learner placed in [single-loop and double-loop](./single-loop-and-double-loop-learning.md). As the source cited there reports, it admits a learned rule on a positive utility estimate and later drops it when the utility measured in use turns negative. | Blocklist additions: degenerate on the trigger reading. The reports both nominate the entry and decide it, so the evidence determines the change and nothing is proposed apart from it. The count is a trigger. Removals: inside. PRODIGY's rules: inside for admission and for dropping, single-loop. Explanation-based learning proposes a rule, and a separate utility measurement decides whether it enters or stays. Dropping it is a rejection distinct from producing the next rule. This matches case 10 and the PRODIGY entry in the single-loop and double-loop definition. **Settled 2026-11-22:** the case was open between the trigger entry and the fixed-measure entry. |
| 22 | An agent decides, in one act, that an observation is worth recording and records it. | Inside, if the act could have ended in not recording. Evaluation need not be a separate stage. Whether this agent ever does decline is a question of evidence, as in case 23. **Settled 2026-11-22:** the definition replaced "a separate step" with the causal wording. |
| 23 | A coding agent's checking prompt can reject a proposed lesson and has never done so. | Inside on T. The loop requires that a change can be rejected, not that one has been. The case stipulates that the prompt can block retention. It does not settle whether the proposer can supply a lesson that fails. **Settled 2026-11-22:** the case was open. |
| 24 | A team discusses a proposal to change how it hands work over, agrees, and works that way from then on. Nothing is written down. | Inside on R and T. The agreed practice is retained in the members' habits and their later work follows it. Kind undetermined. Showing an episode is harder without a record, which is a matter of evidence, not an additional requirement. |
| 25 | A search trains several candidate checkpoints and deploys the one with the highest score on a fixed validation set. The system's later work runs on the deployed checkpoint. | Inside on R and T for checkpoint choices, single-loop. The unconditional gradient steps inside each training run are degenerate. With the model alone inside the boundary, others select its checkpoint. The model with the selection script is self-improving, and adding engineers who can change the score makes it double-loop. |
| 26 | A system receives a proposed patch describing an edit to its instructions and saves the patch file in a queue before reviewing whether to apply it. | Depends on the level. Storing the patch file is a separate change to durable state from applying the edit it describes: saving every incoming patch automatically is degenerate, while saving only patches that pass an intake check is inside for queue storage. Applying the edit the patch describes is checked separately on R and T for the instruction store. **Added 2026-11-22:** moved from the definition body when trimming inline edge-case clauses. |

Case 6 shows a generate-and-test learning loop without theory building. These cases
do not decide whether every theory builder uses such a loop.

## Case 12: keeping a current decision

[Rao and Georgeff (1995)](../../sources/bdi-agents-from-theory-to-practice.ingest.md)
describe the OASIS arrival sequencer, which chooses a landing schedule using
a cost function. A change in wind need not reopen that choice: the sequencer
can keep the schedule while the next aircraft can still meet its assigned
time. The feasibility check can overturn a particular commitment. The
question for the loop test is what changes as a result.

- **Level: the current schedule.** The schedule is kept for later work, a
  feasibility check evaluates it, and the check can reject it. The sequencer
  stores the schedule and its later sequencing consumes it, so the schedule
  is inside the system for the horizon of the sequencing session. R and T
  hold at that horizon. Across sessions nothing is retained, so the sequencer is not learning at that horizon. **Flipped
  2026-12-15:** the case was outside at this level, on Herbert Simon's reading that
  learning is a more or less permanent change in capacity; the horizon is
  now declared.
- **Level: the scheduling procedures.** The reported feasibility check
  decides whether to keep this schedule, not whether to retain or reject a
  procedure for later scheduling. The paper reports no retained change to
  the procedures, so neither R nor T is shown at this level.

**Expected placement:** inside for the current schedule at the horizon of
the sequencing session; not learning at that level across sessions; not
learning for the scheduling procedures at either horizon, since the paper
reports no change to them. The described episode shows
commitment management, not learning a scheduling procedure. This is not a
claim that no BDI architecture learns. The placement would change if the
sequencer retained a revised feasibility rule because of what happened, and
applied it to a later scheduling decision.

## Cases 13–16: the Gödel-machine line

| # | System, store and decision | Expected result and discriminator |
|---|---|---|
| 13 | **[Darwin Gödel Machine](../../sources/darwin-godel-machine-open-ended-evolution-self-improving-agents.ingest.md).** Every compiling, self-editable agent is added to the archive; broken ones are discarded. A benchmark score measured once at admission weights parent selection. | Archive additions: inside on R and T. The proposed change is adding a candidate agent to the archive—not replacing its parent—and later agents are built from the archive (R). Admission rejects any agent that does not compile or can no longer edit code; that viability test is a first filter for whether adding the agent makes the archive better for open-ended search rather than polluting it with a broken branch (T). The benchmark score does not decide admission; it only weights which archived parent is expanded next. Correction (additional description): none. No evidence from after admission updates an agent's own score. |
| 14 | **[Huxley-Gödel Machine](../../sources/huxley-godel-machine-human-level-coding-agent-development.ingest.md).** An admitted agent's selection weight drops when its descendants perform poorly. | Parent-selection weights: degenerate. Descendant outcomes update an ancestor's weight directly, and every agent stays eligible, so no alternative is dropped. Agents: inside if admission can reject an agent, as the word "admitted" implies; the ingest read for this check does not state the test. Correction (additional description): targeted, since evidence from after admission lowers how often the ancestor is chosen. **Flipped 2026-11-22:** the earlier placement was inside, single-loop, for parent selection; the definition now treats each update a weight receives from evidence as a direct update. |
| 15 | **Classical [Gödel machine](../goedel-machines-are-a-proof-governed-case-of-self-modification.md).** It stores readable code, takes live observations into its proofs, and rewrites any part of itself on proving higher expected utility. | Inside, self-improving, **double-loop capable**. Its later operation runs the rewritten code (R), and proof decides the switch (T). §6.1 item 4 permits revision of the utility function and target theorem under the old standard. A successor that ranks later alternatives differently changes the criterion. No observed rewrite is required to establish the capacity. |
| 16 | **Schmidhuber's [incremental self-improvement](../../sources/on-learning-how-to-learn-learning-strategies.ingest.md).** It keeps modifications to a probability distribution over actions only while payoff per time since the modification exceeds the prior baseline. Otherwise it pops the stack and restores the earlier state. | Inside on R and T, single-loop. Self-modification programs propose the changes, and the payoff-rate test is one fixed measure that can reject them. Popping the stack is a rejection distinct from producing the next modification. Correction (additional description): bundle. **Caveat:** this placement rests on the ingest summary, not on a reading of the paper. **Flipped 2026-11-21:** the earlier placement was outside, because the probability distribution is opaque. |

## Case 17: EURISKO changes how it judges generalizations

**Inside, double-loop for deciding which generalizations of heuristics to
keep.** In [Lenat's H12′ episode](../../sources/eurisko-learns-new-heuristics-and-domain-concepts.ingest.md#quotes)
(*Heuretics*, pp. 89–90), replacing AND with OR made a heuristic fire its
preliminary relevance check more often without finding more occasions when
it was useful. Dropping H12′ on that evidence rejected one readable
heuristic (R and T). That alone would be single-loop.

EURISKO also generated restrictions that would have kept H12′ from
surviving. It tried several and retained one against replacing AND with OR
in a heuristic's If slot. The difference is what happens to the next
generalization: its form now counts against it before its own performance
record is available. Lenat attributes this step to EURISKO, not to a
programmer. The episode shows a change in this working criterion, not a
rewrite of EURISKO's overall worth function or proof of improved
performance.

## Cases 27–33: lines drawn on 2027-01-02

Each row is stipulated.

| # | System, store and decision | Expected result and discriminator |
|---|---|---|
| 27 | An optimizer computes a gradient step and applies it only if a line search finds that the loss fell by a set amount. Otherwise the weights stay as they were and a shorter step is computed. Training continues from the accepted weights, and later work runs on the trained weights. | Inside for step adoption: one fixed measure can refuse a step, and refusing it leaves the earlier weights in place, which is distinct from computing the shorter step. Contrast an optimizer that shrinks or widens a trust region from the observed decrease but always takes the step: degenerate, since no step can be refused. Compare case 5, where the steps are unconditional. |
| 28 | Two controllers hold a setting that governs their later operation. **28a** installs a new setting on trial and, when a limit is exceeded, restores the previous setting; drawing another candidate is a separate act. **28b** moves to a new random setting whenever a limit is exceeded, as Ashby's Homeostat does. | 28a: inside on R and T. Restoring the previous setting is a rejection of its own, as popping the stack is in case 16. 28b: degenerate. The setting is retained and used, but exceeding the limit discards it and produces the next one in a single step, so nothing is refused apart from being replaced. |
| 29 | An agent writes tools, runs a fixed compiler on each, installs only those that compile, and invokes installed tools in later tasks. Nothing else evaluates them. | Inside on R and T, single-loop. The compile check is a first filter: it refuses tools that cannot make later work better and shows nothing about the ones it passes. Correction (additional description): none. The placement does not say the installed tools help. If every input the tool format allows compiles, the check fails T and the case is degenerate. A generator that happens never to fail does not have that effect (case 23). |
| 30 | An agent patches one program for fifty rounds against a score and keeps a patch only when the score improves. Each round starts from the best program kept so far. It delivers the final program and keeps nothing for later tasks. | Depends on the horizon. Over the run: inside, because each kept patch is what the later rounds build on. Across tasks: not learning, since nothing is retained; from that horizon the run is plain generate and test. Inside at the default horizon if the agent keeps the program as its own tool for later tasks. Contrast sampling several answers once and delivering the best: not learning at any horizon, because nothing builds on a kept candidate. Compare case 12. |
| 31 | Two ways of training a code-repair model. **31a** samples sixteen repairs per program, scores them, and applies a policy-gradient update computed from all the scores; no step can be refused, and the repairs are discarded after scoring. **31b** generates eight repairs per example, drops the failing ones, keeps the smallest edits as training examples, and then fine-tunes on them with unconditional gradient steps. | 31a: weight updates degenerate, a direct update. The sampled repairs are scored and not retained, so a reward that scores outputs is not a test of the retained change. 31b: for the training pipeline, training examples inside on R and T over the training run, because a repair can be refused and the kept ones are what the fine-tuning consumes. Its weight updates are degenerate, as in 31a. |
| 32 | Two evolution strategies over a parameter vector under a fixed fitness score, each returning the vector that later work runs on. **32a** keeps only the best-scoring candidates of each generation as parents of the next. **32b** scores every perturbation and always applies one update weighted by all the scores. | 32a: inside on R and T, single-loop. A candidate that scores too low leaves no descendants, which is a rejection. 32b: degenerate. The strategy always installs the computed update without testing it, as with the weights in case 14. A family name such as "evolution strategy" does not settle the placement. |
| 33 | A disk fault flips one value in an agent's stored configuration. The agent keeps running on the altered configuration, and its later work differs. | Not learning. The altered value is retained and used, and no test could refuse it, but no process of the agent produced it. Contrast case 18, where the job computes each rank change from its input: degenerate. A random change the agent applies to itself on a schedule and always keeps is also degenerate, because the agent produces it. If the agent later notices the fault and restores the value after a check, that restoration is a separate change, placed on its own. |

## Paired checks for double-loop

Each row is a hypothetical, not a reported run.

| Same starting system | Applies the criterion | Revises the criterion |
|---|---|---|
| Gödel machine evaluating self-rewrites | Proves the same target theorems faster. | Proves it should install a utility function that ranks later alternatives differently. Both switches need proof under the old standard. The old function licenses a successor only when the successor serves it better, so a stand-in is replaced while the objective it serves stays fixed. |
| Commonplace judging instruction edits | Rejects a long edit under its brevity rule. | Finds that short instructions repeatedly omit necessary exceptions and changes the rule for later edits. A language model explaining the failures without authority to change the rule is not enough. |
| Learner with a cheap gate and a fixed objective | Drops a routing rule because its queue-time score falls. | Replaces queue time as the test for later routing rules because short queues can still miss deadlines. The objective need not change. |

## Open cases

No case is open now. A case the mechanism test cannot place goes here, and a
change that settles it moves it to the table above.

One wording point is open:

- **What improvement means.** Condition T asks whether a change makes later
  work better, and the [definition](./generate-and-test-learning.md) treats
  whether it did as a separate question. Neither says what "the system"
  means while changes keep arriving, how a change that was already reverted
  is assessed, or what evidence can stand in for a version of the system
  that is never run.
