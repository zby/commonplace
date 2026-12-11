---
description: "Golem v1.5 reliability page: exactly-once for in-runtime code, at-least-once for the external request in flight at a failure, SDK-committed idempotency keys, HTTP-only retries; no oplog mechanics"
source: https://learn.golem.cloud/v1.5/concepts/reliability
captured: "2026-12-10"
capture: trafilatura
capture_scope: full-source
genre: tool-announcement
snapshot_sha256: cf5f07b165540cd0c21b46029f3a7482c70cb00b7da7cb72b3034509eaaa544f
ingested: "2026-12-10"
occasion: "Evidence for kb/work/agent-runtime-design/the-select-call-lemma-is-not-a-recipe-for-a-runtime-owned-loop.md. The companion ingest kb/sources/golem-cloud-v1-5-concepts-agents.ingest.md found that the agents page delegates journaling and recovery mechanics to this reliability page. Attend to: what the oplog records and at what granularity; how host calls (clock, randomness, HTTP, I/O) are intercepted and how replay substitutes recorded values, so the determinism rule is enforced by the runtime and not by author discipline; how host calls are identified in the oplog and whether replay matches by position; how concurrent or out-of-order completions are recorded; whether snapshots shorten recovery replay; and what is not recoverable. v1.5 docs may differ from 1.6."
type: types/ingest-report.md
domains: [durable-execution, exactly-once-semantics, idempotency-key, golem]
tags: [architecture]
---

# Ingest: Golem Cloud v1.5 — Reliability (concepts page)

## Classification

Vendor product documentation: the reliability concept page of the Golem durable-computing platform's v1.5 docs. It is filed under `tool-announcement`, like its companion agents-page ingest, because it states a vendor's guarantees for its own shipped platform without evaluation, failure data or implementation detail. Roughly half the page is a generic glossary of distributed-systems reliability terms; the rest states Golem's guarantees and limitations.
Author: Golem Cloud documentation (the vendor); no named author or date.

## Summary

The page defines four reliability properties — resiliency (external failures), robustness (internal failures), fault-tolerance (systemic faults) and high availability — and then states what Golem guarantees for each. Golem claims transactional execution, durable agent state, exactly-once agent-to-agent messaging and automatic retries for external calls. Its stated mechanism for seeing external interactions is that Golem ships its own WASI implementation, so every interaction between a component and the system passes through the runtime. Fault-tolerance is defined over "failure events" (OS and hardware faults, orchestrator termination, restarts, updates), which explicitly exclude the agent's own internal errors. The central limitation is that external requests get only at-least-once semantics for the last request in flight when a failure event lands; the remedy is an idempotency key generated through the SDK, which Golem commits to durable storage immediately. A self-generated random key carries a small risk of not being committed before the request is sent. Automatic retries cover only HTTP request failures, cannot see a transient error inside a 200 response, and end by marking the agent failed. Per-agent availability depends on cluster size, rebalancing, executor health and shard-manager health. The page does not describe the oplog, what it records, how replay substitutes recorded values, how calls are matched, how concurrency is recorded, or snapshots.

## Quotes

> However, for remote operations, such as invoking an HTTP API, Golem cannot generally guarantee exactly-once semantics. This is because a failure event may occur after a request has been sent, but before the response has been received. In this scenario, during the recovery, the request must be retried, which may lead to the remote system processing the same request multiple times.
> --- `kb/sources/.snapshots/golem-cloud-v1-5-concepts-reliability.md` @ `sha256:cf5f07b165540cd0c21b46029f3a7482c70cb00b7da7cb72b3034509eaaa544f` — Execution Semantics

> To mitigate this issue, you should consider using HTTP APIs that support the
> [The Idempotency-Key HTTP Header Field](https://datatracker.ietf.org/doc/draft-ietf-httpapi-idempotency-key-header/) .
> This header allows you to provide a unique key for each request, which the
> remote system can use to ensure that the request is idempotent.
> --- `kb/sources/.snapshots/golem-cloud-v1-5-concepts-reliability.md` @ `sha256:cf5f07b165540cd0c21b46029f3a7482c70cb00b7da7cb72b3034509eaaa544f` — Execution Semantics

> Idempotency keys guarantee exactly-once semantics for requests that support them, ensuring that the remote system can safely process the request multiple times without causing any side effects.
> --- `kb/sources/.snapshots/golem-cloud-v1-5-concepts-reliability.md` @ `sha256:cf5f07b165540cd0c21b46029f3a7482c70cb00b7da7cb72b3034509eaaa544f` — Execution Semantics

## Connections Found

For the occasion, this page is a negative and bounding source rather than the mechanism source the agents ingest expected. [Golem Cloud v1.5 — Agents](./golem-cloud-v1-5-concepts-agents.ingest.md) is its see-also companion: that ingest expected this page to explain journaling and recovery, and this page leaves the same oplog questions open. It answers only the outer questions: where interception happens (Golem's own WASI layer), which faults trigger recovery, and which external-effect window remains open.

On the effect window, the page is evidence for the Scope condition in [The practical scheduler is the host language, not a reified select](../theory/the-practical-scheduler-is-the-host-language.md), which requires recovery by replay to be free of unrecorded effects. Golem documents the residual a shipped durable runtime cannot close by recording alone: one in-flight external request may repeat, and the receiver must deduplicate it. It is also evidence for the effect-repetition paragraph in [Workflow compatibility across implementation changes](../theory/workflow-compatibility-across-implementation-changes.md), though only for repetition caused by crash recovery, not by code changes. On the axis "external-effect guarantee under replay", it compares with [Temporal Workflow Definition](./temporal-workflow-definition.ingest.md), whose captured page leaves this window unstated, and with the [Eigenius review](../agentic-systems/reviews/eigenius.md), where the same redispatch window was inferred from code rather than declared by a vendor. On "how to retry safely after an ambiguous external failure", it compares with [Verified tool calls improve LLM agent reliability](./verified-tool-calls-improve-llm-agent-reliability.ingest.md): the paper places verification and idempotency at the agent level, and Golem places retries and key commitment at the runtime level. Golem's blind spot for errors inside 200 responses is the paper's gap between the response channel and the effect channel. It also bounds the "exactly-once effects" property listed in the [jdegoes recursive agent architecture](./jdegoes-recursive-agent-architecture-2081854216264392934.ingest.md) essay: the vendor's own page limits exactly-once external effects to receivers that honour idempotency keys.

Terminology: Golem's "robustness" means handling internal failures, while [Reliability dimensions identify different verification questions](../theory/reliability-dimensions-identify-different-verification-questions.md) uses robustness to mean stability under input perturbation. The two four-part taxonomies divide reliability along different axes and should not be merged. Golem's "transactional execution" means an agent that starts will run to completion across faults; it does not mean atomic rollback.

## Extractable Value

1. **The page does not answer the occasion's oplog questions** -- it says nothing on oplog contents or granularity, how replay substitutes recorded clock, randomness or I/O values, whether calls are matched by position, how concurrent completions are recorded, or whether snapshots shorten recovery replay. Treat the reliability page as closed for those questions; evidence must come from another Golem page on durability or the oplog, or from the source code. [just-a-reference]
2. **Interception is placed at the system-interface layer** -- Golem's claim that a custom WASI implementation gives it "direct insight" into all component–system interactions is the only mechanism statement on the page. If it holds, recording is enforced by the runtime for everything that crosses WASI, not by author discipline. It is consistent with the occasion's "runtime-enforced determinism" reading, but it says nothing about how recorded values are substituted. [quick-win]
3. **Record durability timing can re-introduce author discipline** -- the idempotency-key guidance implies that a value produced inside the agent (a self-generated random key) is not necessarily durably committed before the next external request. The SDK call, or a manual commit, forces that commit. For the occasion, this means runtime recording does not on its own close the crash window between producing a value and acting on it; commit points matter, and the page leaves them partly to the author. This is an inference from a recommendation, not a stated design rule. [experiment]
4. **Exactly-once inside, at-least-once for one external request** -- a shipped vendor statement of the narrowed residual: exactly-once for local code and agent-to-agent messaging, at-least-once only for the external request in flight at the failure event, closed by a key committed before dispatch and deduplicated by the receiver. It supports the candidate claim from discovery that exactly-once external effects need receiver deduplication on a pre-committed key, which recording alone cannot provide. [deep-dive]
5. **What is not recoverable by replay** -- internal agent errors are excluded from failure events; persistent external failures end with the agent marked failed; transient errors carried inside successful protocol responses are invisible; and specific agents are unavailable while a node or shard manager recovers. These are concrete scope boundaries for any claim that a durable runtime makes direct-style loops crash-transparent. [quick-win]
6. **Vocabulary collision on "robustness"** -- Golem's internal-failure sense versus the perturbation sense in the reliability-dimensions note. This is a candidate vocabulary-collision ledger entry if both senses reach authored notes. [just-a-reference]

## Limitations (our opinion)

This is vendor documentation: every guarantee is the vendor's description of intended behaviour, with no failure data, test evidence or account of how the guarantees are achieved. "Exactly-once" for local code and messaging is asserted without the mechanism (oplog, replay, commit protocol) that would make it checkable, so the page cannot support any claim about how replay works. Its claim that recovery repeats "no operations" sits uneasily next to its own idempotency-key advice, which implies that values can be lost between production and commit; the page does not reconcile the two. Retry coverage is listed as HTTP request failures only, which may be an incomplete documentation list rather than a real limit. Much of the page is a generic reliability glossary that adds nothing specific to Golem. The page is for v1.5; 1.6 may differ, and the page carries no date.

## Recommended Next Action

Snapshot and ingest Golem's v1.5 documentation or source on the oplog and durability (the page describing oplog entries, replay and persistence levels or manual commit), so that the occasion's questions on recording granularity, positional matching, concurrent completions and snapshot-shortened replay get a direct answer.
