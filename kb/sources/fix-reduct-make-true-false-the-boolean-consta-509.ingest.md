---
description: "MeTTa-MOSES PR #509 reports that a reducer variant matched 80 more Classic trees but one fewer truth table, a case where checking form would reverse the choice about behavior."
source: https://github.com/iCog-Labs-Dev/metta-moses/pull/509
api_url: https://api.github.com/repos/iCog-Labs-Dev/metta-moses/pulls/509
captured: "2027-01-01T19:06:54.921021+00:00"
capture: gh-api
genre: github-issue
snapshot_sha256: 1a7ca80adf87992a35066b8daccee6bffd72438586722aff274bc57ae0b7f607
ingested: "2027-01-01"
type: types/ingest-report.md
domains: [MeTTa-MOSES, Boolean reduction, Classic MOSES, differential testing]
tags: [evaluation]
---

# Ingest: Boolean constants and Classic MOSES agreement in MeTTa-MOSES PR #509

## Classification

Yagth, the author of [pull request #509](https://github.com/iCog-Labs-Dev/metta-moses/pull/509), describes the repair, the tests and a rejected alternative. The record marks the request closed but does not establish that it merged.

## Summary

Yagth reports that a proposed change to the MeTTa-MOSES Boolean reducer would have matched 80 more expression trees from Classic MOSES, the original program, but one fewer truth table. The author rejected that variant. The proposed repair instead gives constants their own symbols so cleanup can distinguish them from empty nodes used as placeholders. Eight places that used the old representation reportedly needed guards.

The repair branch reportedly matched Classic on 1,158 of 1,159 scorable trees by truth table, up from 1,130 on `dev`. Both versions passed all 85 test files, but the expectations differed. Yagth describes 17 renamings and three corrections, including a test that had expected a contradiction to reduce to true.

## Quotes

> Constants were signalled by *emptying a junctor* (`(OR)` = false, `(AND)` = true), and only one of the four laws governing them was implemented, so a `false` was dropped as the identity. Implementing all four over that encoding worked, but `(AND)`/`(OR)` are **overloaded** — they are also the dangling placeholders knob building leaves behind, and keeping the two readings apart needed an ordering discipline that every future change would have had to respect. **So the constants get their own symbols, `TRUE`/`FALSE`, emitted at the point of detection.** A childless `(AND)`/`(OR)` now means *only* "placeholder", so cleanup can delete freely.
> --- `kb/sources/.snapshots/fix-reduct-make-true-false-the-boolean-consta-509.md:28-35` @ `sha256:1a7ca80adf87992a35066b8daccee6bffd72438586722aff274bc57ae0b7f607`

> The cost is that a constant is now a Symbol, not an Expression, so `car-atom`/`decons-atom`/ `map-atom` on one yields zero solutions — silent, no error. Eight call sites needed inertness guards, two of them silent *wrong answers* rather than failures.
> --- `kb/sources/.snapshots/fix-reduct-make-true-false-the-boolean-consta-509.md:42-44` @ `sha256:1a7ca80adf87992a35066b8daccee6bffd72438586722aff274bc57ae0b7f607`

> **Differential against classic `test_reduct`, 1159 scorable trees** — 557 harvested from every boolean tree in the test suite, 320 random, and 300 generated over 2–3 variables so contradictions and tautologies are dense. Compared **by truth table, not shape**: classic's effort-2 normal form isn't always minimal, so a syntactic check overstates divergence.
> --- `kb/sources/.snapshots/fix-reduct-make-true-false-the-boolean-consta-509.md:56-59` @ `sha256:1a7ca80adf87992a35066b8daccee6bffd72438586722aff274bc57ae0b7f607`

> **Suite: 85 files, 0 failures** (`dev` is also 85/85 in the same environment).
> --- `kb/sources/.snapshots/fix-reduct-make-true-false-the-boolean-consta-509.md:69-69` @ `sha256:1a7ca80adf87992a35066b8daccee6bffd72438586722aff274bc57ae0b7f607`

> **Twenty test expectations changed**, each checked against classic before being touched; nothing removed, disabled or weakened. Seventeen are renames — the expected value *was* the constant under the old encoding. Three are corrections: `tree-test:88`, for one, asserted that an unsatisfiable formula reduces to **true**, the very defect this branch removes.
> --- `kb/sources/.snapshots/fix-reduct-make-true-false-the-boolean-consta-509.md:73-76` @ `sha256:1a7ca80adf87992a35066b8daccee6bffd72438586722aff274bc57ae0b7f607`

> - **0-Subsume still emits an empty `(AND)`.** Emitting `TRUE` buys 80 syntactic matches (1060 → 1140) but costs a tree (1158 → 1157)
> --- `kb/sources/.snapshots/fix-reduct-make-true-false-the-boolean-consta-509.md:88-89` @ `sha256:1a7ca80adf87992a35066b8daccee6bffd72438586722aff274bc57ae0b7f607`

> | | `dev` | this branch | |---|---|---| | semantically identical to classic | 1130 | **1158 / 1159** | | syntactically identical (effort 2) | 943 | **1060 / 1159** |
> --- `kb/sources/.snapshots/fix-reduct-make-true-false-the-boolean-consta-509.md` @ `sha256:1a7ca80adf87992a35066b8daccee6bffd72438586722aff274bc57ae0b7f607` — How Has This Been Tested? — reference comparison

## Connections Found

The [Classic MOSES instructions](./metta-moses-classic-moses-as-the-oracle.ingest.md) prescribe separate checks for behavior and tree shape. The PR supplies a case for [Oracle strength spectrum](../theory/oracle-strength-spectrum.md) where choosing the check changes which patch wins. A truth table compares outputs for every assignment of the variables in a given tree. Tree identity also demands the same expression for that function, even when a smaller expression gives identical outputs.

## Extractable Value

1. **Keep the rejected variant as a test of the acceptance rule.** On the same corpus, making `0-Subsume` emit `TRUE` instead of an empty AND reportedly raised shape matches at reduction effort level 2 from 1,060 to 1,140 but lowered truth-table matches from 1,158 to 1,157. A reviewer maximizing structural agreement would have accepted a regression in behavioral agreement with Classic. [quick-win]

## Limitations (our opinion)

The reported group sizes total 1,177, but the author gives 1,159 scorable trees without explaining the difference. Some trees were deliberately generated to contain many contradictions and tautologies. Neither count supports an estimate of disagreement in use. The [porting instructions](./metta-moses-classic-moses-as-the-oracle.ingest.md) call for a Classic version, which this account does not pin. Classic and the port could share an error. The totals do not identify which cases changed or isolate the effect of introducing explicit constants.

## Recommended Next Action

Add the rejected `0-Subsume` variant to [Oracle strength spectrum](../theory/oracle-strength-spectrum.md) to show how maximizing the number of matching trees could reduce the number of matching truth tables.
