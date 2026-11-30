## API reference specification accuracy rubric

Rate each public API reference page from 1 to 4 by comparing its claims with the endpoint’s authoritative contract and observed behavior. Assess inputs, outputs, constraints, and error semantics. Judge correctness and completeness of those claims, not tutorial quality, code examples, language coverage, or general ease of use. Missing information counts when it leaves a developer likely to make an incorrect request or misinterpret a response.

**4 — Faithful and complete.** The page accurately documents all material inputs and outputs, including types, requiredness, defaults, formats, nullability, and relevant headers or body fields. It states applicable limits and constraints, and describes error conditions and response semantics without material omissions or contradictions.

**3 — Accurate with minor gaps.** Documented behavior is correct, and the page covers the main inputs, outputs, constraints, and errors. One or more secondary details are missing or underspecified, but the gaps are unlikely to cause a typical integration to fail or handle a response incorrectly.

**2 — Materially incomplete or partly incorrect.** The page has useful correct information, but omits or misstates a material field, constraint, default, response detail, or error condition. A developer could plausibly build an integration that fails for supported inputs or mishandles a normal or error response.

**1 — Unreliable specification.** The page contains substantial contradictions with the endpoint contract or observed behavior, or omits enough core information that a developer cannot reliably form valid requests or interpret responses. Following it is likely to produce a broken integration or incorrect error handling.

**Scoring rule:** Use the lowest level that fits any material defect; do not average away a serious error because other sections are correct. Record the specific claim, the authoritative evidence, and the developer impact. If the contract or behavior cannot be verified, mark the page “not rateable” rather than treating uncertainty as a low score.
