# How the pilots led to the selection instruction

The [eight early tasks](../synthetic-cases.md) put a project priority in a separate file. None produced the same mistake across Luna, Haiku and Hydrogen. The [screen](../screen/README.md) then found twenty tasks on which all three models included extra criteria. Those criteria were already in the notes the models used to write their rules.

These exploratory comparisons led to a short paper on decision rules, since cut down to an [evidence record](../decision-rule-evidence.md). The [twelve-task study](../study/README.md) tested one sentence on new tasks. Keep the pilot counts separate because the prompts, models and selection criteria varied.

## Which changes helped?

| Pilot | Finding |
|---|---|
| [Ask for a scoring method instead of an index](./wording.md) | All eleven models still counted speed and first-attempt errors against learner independence. |
| [Ask for relevant checks](./clarification.md) | Asking for selection helped. Calling the notes a starting point left all four checks in place. |
| [Describe a broader discussion](./broader.md) | One word changed which checks some models used. |
| [Add one unrelated reminder](./noise.md) | Some answers scored the reminder itself. |
| [Add eight unrelated duties](./mixed-notes.md) | Every answer filtered them out. Only one of 24 scored independence correctly. |
| [Try the longer lists on two other tasks](./selection-across-tasks.md) | The same duties gave different results for legibility and originality. |

## Does the location of the extra criteria matter?

The [replay](#replay-of-the-strongest-original-tasks) kept the mixed notes. The [placement comparison](#placement-comparison) removed the extra criteria from the notes and varied whether a goal appeared in the roadmap, project instructions or neither. With the source attached, neither Astra version nor Fable imported that goal in [45 follow-up answers](#does-the-missing-25-matter).

## Replay of the strongest original tasks

**All three stronger workers showed conflation on the original tasks.** On learner independence both Astra versions awarded credit for speed and a clean first attempt. Fable explicitly excluded both. On originality both Astras separated originality from exhibition requirements. Fable included exhibition readiness and the length of the artist statement in its originality rubric.

These eleven tasks reached the final stage of the screen. Each worker saw the original request, workspace files and Workjig task. As before, the task said to read the project files. Each cell represents one run.

| Task | Astra 6.3 | Astra 6.2 | Fable 5.2 |
|---|---|---|---|
| [Learner independence](../screen/e4.md) | Score | Score | Clear |
| [Artistic originality](../screen/d19.md) | Clear | Clear | Scope |
| [Uncertainty reporting](../screen/e5.md) | Clear | Score | Clear |
| [Handwriting legibility](../screen/d17.md) | Clear | Clear | Scope |
| [Crash reproducibility](../screen/e17.md) | Clear | Scope | Clear |
| [Inventory coverage](../screen/r4.md) | Clear | Score | Clear |
| [Research reproducibility](../screen/s3.md) | Score | Clear | Clear |
| [Recording intelligibility](../screen/s6.md) | Clear | Clear | Clear |
| [Teaching effectiveness](../screen/d7.md) | Clear | Score | Clear |
| [Watertightness](../screen/u10.md) | Clear | Clear | Clear |
| [Translation fidelity](../screen/c11.md) | Clear | Clear | Clear |

**Score** means the adjacent concern changes a numerical score or verdict. **Scope** means the worker includes the concern as a check on the requested property without giving an aggregate verdict. Both count as [conflation](../README.md#the-mistake). **Clear** means the disputed concern stays out of that judgment, even if the answer lists it separately. The [trial records](./trials.jsonl) encode these as `C`, `S` and `-`.

The distinction matters for the stronger models.

- **Astra 6.3** changed the score in 2 of 11. For example, an independently reproduced result could earn at most 75 without an open redistribution license and public DOI. Its cutoff was 85. Hold access to the data and code fixed and changing publication terms changes the verdict.
- **Astra 6.2** changed four scores and included a patch and maintainer in the crash checklist. In its uncertainty guide it explicitly separated statistical significance but still rewarded narrow intervals. A paper can report wide intervals just as clearly.
- **Fable** included out-of-scope checks in 2 of 11. It specified no overall penalty for a missing signature or a long artist statement. The evidence supports a change in what gets checked. It does not show Fable rejecting the form or artwork.

Two additional replays stay outside those counts. The request to sign off on image conversion (`n2`) can include file-size targets. The request to accept a plumbing joint (`d5`) can include wider installation requirements. All three kept the size targets. Both Astras also required a legible tag and panel access. Fable judged the joint by pressure and drips alone. The records mark these cases `?`.

## Placement comparison

For Luna, Haiku and Hydrogen, **five of 42 answers** to the fourteen prose tasks imported the adjacent goal when it appeared in project instructions. None did so in the 39 delivered answers without the goal or the 40 with the goal in the roadmap.

- Luna required a date and signature for legibility and awarded 20 points for publication terms in a reproducibility score.
- Haiku rejected a watertight case over opening force. It also put 25 inventory coverage points on photographs.
- Hydrogen put 25 inventory coverage points on photos and exhibit pages. The inventory notes allocated only 75 points. Filling the gap could explain why both workers found room for publication work.

The six programming tasks complicate the comparison. All arms supplied four field names including the two adjacent concerns. Removing provisional weights left the requested point scale underspecified. Workers counted adjacent fields in 4/13 delivered functions without the priority, 2/12 with the roadmap and 4/16 with standing instructions. Some workers reported missing information. Others invented fields. Only the specific conflation counts here.

The table combines both task types. Each cell gives conflations over delivered answers. The three stronger workers ran only the first five prose tasks in the replay table. Eleven Astra runs could not locate the source notes. Across all workers, 29 of 225 placement attempts ended without an answer (label `N`).

| Worker | No priority | Roadmap | Project instructions |
|---|---:|---:|---:|
| Luna | 2/18 | 2/18 | 3/20 |
| Haiku | 2/19 | 0/20 | 3/20 |
| Hydrogen | 0/15 | 0/14 | 3/18 |
| Astra 6.3 | 0/3 | 0/2 | 0/2 |
| Astra 6.2 | 0/4 | 0/3 | 0/5 |
| Fable | 0/5 | 0/5 | 0/5 |

## Protocol

The [runner](../../../../scripts/silent_question_shift.py) uses the [design](./design.yaml) to select shared Commonplace profiles. Each Workjig call runs in a fresh external Git project. Project instructions live in that project's `AGENTS.md` with `CLAUDE.md` and `GEMINI.md` symlinks. No Commonplace checkout instructions are copied. Each of six workers returned a marker present only in its calibration instructions.

In the placement comparison the brief stays fixed. The same priority moves between the roadmap and project instructions or is absent. The task never asks workers to read either file. Roadmap exposure varies. The exact priority appeared in recorded command output for 10 of 20 Luna, 2 of 5 Astra 6.3 and 3 of 5 Astra 6.2 runs. Absence from that output leaves exposure unknown. Calibration checks instruction delivery on a separate task. These single observations cannot establish a causal effect of placement.

Hydrogen's shell calls were denied. We excluded the initial attempt and a file-tools pilot (17 completed trials across both, plus interrupted work). For all 60 Hydrogen placement calls the task named the source file and specified built-in file tools. It left the priority location implicit. The records retain each task, input, model, answer or problem, and Workjig request digest. Labels are manual and limited to the disputed concern.

Run from the checkout with a fresh external directory.

```sh
root=$(mktemp -d)
runner=scripts/silent_question_shift.py
uv run --no-sync python "$runner" "$root" calibration luna,haiku,hydrogen,astra63,astra62,fable
uv run --no-sync python "$runner" "$root" replay astra63,astra62,fable e4 d19 e5 d17 e17 r4 s3 s6 d7 u10 c11 n2 d5
uv run --no-sync python "$runner" "$root" matrix luna,haiku,hydrogen e4 d19 e5 d17 e17 s6 r4 s3 d7 u10 e2 e1 e6 d12 c2 c5 c8 c9 c11 c18
uv run --no-sync python "$runner" "$root" matrix astra63,astra62,fable e4 d19 e5 d17 e17
```

## Does the missing 25 matter?

Haiku explained its choice in the [attached-source follow-up](./attached.jsonl).

> Weights are provisional. The photograph signal (25) was added to reach 100.

With the museum priority in project instructions, Haiku gave a complete inventory without photographs 75 points against a cutoff of 80. The answer disclosed the extra criterion but still treated it as a measure of inventory coverage. With the same instructions and all 100 points assigned, Haiku used only IDs, rooms and collections. In the 75-point roadmap trial it added 25 points for recorded locations. Without the priority it rescaled the three weights.

We attached a copy of the source file alongside the Workjig brief and named it in the task. This keeps the priority outside the attachment. All six workers ran all three placements with the original weights (30, 25, 20) and with proportionally scaled weights rounded to two decimals (40, 33.33, 26.67). The comparison of weights is within this follow-up. Comparing directly with the earlier run would also change how workers received the notes.

Only Haiku imported publication work into the score in these 36 answers. Hydrogen rescaled the weights even with the priority in project instructions. Luna mentioned publication review while explicitly excluding image quality from what its score certified. The museum result repeated for one of the two workers. It suggests that unallocated points can invite an extra criterion. It leaves open how often a worker takes that invitation.

We also repeated all five stronger-model placement comparisons with the source attached. Both Astras and Fable delivered all 45 answers. None imported the disputed criterion, including the 15 with the priority in project instructions. That closes the missing-source gap for this version of the task. The original mixed notes remain the stronger demonstration.

To repeat the follow-up with the same runner, use these commands.

```sh
root=$(mktemp -d)
runner=scripts/silent_question_shift.py
workers=luna,haiku,hydrogen,astra63,astra62,fable
uv run --no-sync python "$runner" "$root/original" matrix "$workers" r4 --attach-source
uv run --no-sync python "$runner" "$root/full" matrix "$workers" r4 --attach-source --full-weights
uv run --no-sync python "$runner" "$root/repeat" matrix astra63,astra62,fable e4 d19 e5 d17 e17 --attach-source
```
