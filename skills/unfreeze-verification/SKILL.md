---
name: unfreeze-verification
description: Run a multi-step verification pipeline over a held order before releasing or cancelling funds. Use when a payment, lending, or withdrawal system needs risk-control checks on timed-out or held orders and must decide whether it is safe to finalize.
---

# Order Verification Pipeline

A dual-path (TIMEOUT + HOLD_RETRY) verification pipeline that checks system health and data
consistency before an order is automatically released or cancelled.

## Capability

- **Provides:** A four-check pipeline (collector health, source probe, data consistency, temporal ordering) whose results combine into a single `can_finalize` decision, plus a traceable `hold_reason` record.
- **Handles:** "Should this held order be released?", "add a new verification check", "why did this order stay on HOLD".
- **Out of scope:** Deciding business risk thresholds; moving funds; anything that is not a pre-release verification.
- **Uses:** `references/verification-pipeline.md`, `assets/hold-reason-template.json`, `scripts/hold_reason_validate.py`.

## Required Input

The client Agent must provide:

- Order ID and its creation timestamp.
- Channel ID and channel type.
- Access (or values) for: collector-online state, source probe result, stored vs. live key field, last-crawl timestamp.
- Which path is running — TIMEOUT (first timeout) or HOLD_RETRY (retry).

## Client Interaction Flow

1. Confirm the request is a pre-release verification, not order creation or refund logic.
2. Collect the Required Input; identify missing check data.
3. Ask concise clarification questions only when a check cannot run without it.
4. Confirm the deliverable: a finalize/hold decision plus a populated `hold_reason`.
5. Run all four checks; combine into `can_finalize`.
6. Report the decision, which checks failed, and the reason for each.

Do not discuss the pricing or billing of this Skill itself — Anvita Flow handles pricing outside the Skill.

## Execution Instructions

Read `references/verification-pipeline.md` for the full check logic, then:

1. **① Collector health** — is the background collector alive (`state_store.is_member('collector_online_set', channel_id)`). If the state store is unreachable, **reject** — never release because you could not check.
2. **② Source probe** — actively call the data source to confirm the collector can retrieve data. Needs both mapping tables (`channel_type_id → channel_name`, `channel_name → data_source`); a missing entry means "unverifiable".
3. **③ Data consistency** — compare stored key field against the live source; block on mismatch. Gate per-channel for sources without real-time query.
4. **④ Temporal ordering** — confirm the source was last crawled *after* the order was created; block if `last_crawl < order_create_time`.
5. **Combine** — `can_finalize = ① ∧ ② ∧ ③ ∧ ④` in a single place, never scattered.
6. **Record** — write every check result and reason into `hold_reason` (use `assets/hold-reason-template.json`), then validate it with `scripts/hold_reason_validate.py`.
7. **Both paths** — any check added to TIMEOUT must be added identically to HOLD_RETRY. This is the most common bug source.

## Delivery Standard

- **Deliverable type:** A JSON `hold_reason` object plus a finalize/hold decision.
- **Required fields:** `collector_online`, `source_probe`, `data_consistency`, `time_order`, and a `reason_*` for each.
- **Quality requirements:** Every check has a boolean result and a reason string; `can_finalize` computed once; both paths carry identical logic.
- **File naming rule:** `hold-reason-<order_id>.json`.

## Failure Handling

- On any inability to verify (state store down, mapping missing, probe failed) the safe default is **block/keep HOLD**, never release.
- Do not fabricate a check result to reach a release decision.
- If a check cannot run, record it as failed with an explicit reason, not as passed.
- Never expose credentials, tokens, or another order's data.

## Bundled Resources

- `scripts/hold_reason_validate.py`: Validates a `hold_reason` JSON has all four checks with reasons and recomputes `can_finalize`.
- `references/verification-pipeline.md`: Full logic for each of the four checks, the dual-path pattern, and how to add a new check.
- `assets/hold-reason-template.json`: The `hold_reason` structure to populate per order.
