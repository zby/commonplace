---
description: "Use when a sentence about other systems, other people, or the artifact's own method asserts more than the available evidence shows, or when the operator says a sentence is too strong"
type: types/edit-operation.md
effort: judgment
decision: none
depth: 2
---

# Narrow overclaims

Make every load-bearing sentence assert only what its evidence can show, and
mark what it cannot as a gap rather than filling it.

Effort: judgment. Deciding what the evidence bounds needs the stronger model. When the conversation that raised the overclaim is the evidence, that evidence must be supplied as an input; the revise workflow runs this operation only with a `must-keep` input.

## Steps

Apply these moves, each to the sentence that needs it:

- **From held to judged.** A claim about what a system holds, believes, or
  lacks becomes a claim about what its gate, code, or outputs judge. "None
  holds a theory" becomes "none is set up to test that; what they retain is
  judged by score, not by explanation."
- **No attributed expectations.** Do not say what builders or authors expect
  unless a publication says it. State the rival hypothesis on its own as the
  simplest alternative, and let the artifact deny it.
- **Name the instrument actually used.** Where the artifact claims its method
  can decide something precisely, replace the claim with the instrument that
  produced the result in the artifact and a sentence saying what is not yet
  stated.
- **Narrow, do not delete or silently convert mode.** A weakened sentence keeps
  its place and its link, so the reader still sees the point and its limit. Do
  not weaken a universal claim into a vacuous tendency with no stated refuter,
  drop an ideal-type adequacy record, or shift causal layer beyond the evidence.
  When evidence points to a mode conversion (statistical or ideal-type) rather
  than local narrowing, leave the claim unchanged and report the candidate mode
  and its required guard (stated refuter or adequacy record) for the operator.

A flagged sentence whose evidence supports it as written stays as written.
The assessment's flag is a claim to check, not a finding to satisfy; report
the sentence with the evidence that holds it.

## Report

Each changed sentence as before and after, one line each, with the evidence
that bounds it.

## Preserve

The claims in the `must-keep` input, the write brief's Must keep, and any
declared claim modality (including stated statistical refuters and ideal-type
adequacy records). Narrow such a claim's wording or convert its mode only if
the operator confirms; report the proposed narrowing or mode conversion instead
of applying it.
