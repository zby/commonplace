# Experiment 4 addendum: an uncapped page arm

Added by Fable on 2026-12-31 before any experiment 4 launch, to test the
rival explanation in `neon-4.md`: fresh readers reported the two or three
most salient flaws and the three-finding cap cut off the operator-corrected
defect ("defect-salience competition").

## Arm `uncapped`

Same ten cases, same inputs as the page arm (worker brief, check A,
request, before, after) and no added packet. One change to the worker
brief: replace "at most three distinct findings" with "every distinct
finding, up to ten". Ten fresh sessions, same Opus profile, launched in the
same randomized batch as the intent and conversation arms.

## Decision, fixed before launch

Score with the original key, blind to arm, together with the other arms.

- Salience competition is supported if `uncapped` gains at least two net
  core hits over page. Then the cap, not missing intent, explains most
  misses, and the cost is the number of other findings an author must read
  per hit; report that number.
- It is rejected for these cases if `uncapped` gains no net core hit.
- One net hit is inconclusive.

Report hits by rank: at which position in the reply the keyed finding
appeared. Report total findings per reply, so the reading cost of an
uncapped check is visible. Controls: report controls with a false alarm and
total spurious findings as for the other arms; an uncapped arm is expected
to produce more findings on controls, and that is a cost, not a hit.

Limits are those of the main protocol. In addition, `uncapped` differs
from page in output budget, which the main protocol holds constant across
its own arms.
