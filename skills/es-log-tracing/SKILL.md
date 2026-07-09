---
name: es-log-tracing
description: Stitch a request's full lifecycle across multiple log indices by business ID. Use when debugging a payment flow, callback, or order in a microservice architecture where logs are scattered across indices (ELK, Loki, etc.) and need to be traced in order.
---

# Distributed Log Tracing

Trace a request's full lifecycle across the several indices it touches, joined by business ID,
so scattered logs read as one ordered timeline.

## Capability

- **Provides:** A query template, an index/field-convention map, and a one-shot trace script that walks all indices for a single business ID in time order.
- **Handles:** "Where did request X go?", "trace this callback", "find failed verifications", "which service dropped the ball".
- **Out of scope:** Fixing the underlying bug (hand off to `upi-flow-debug`); provisioning the logging stack; parsing unstructured logs that carry no business ID.
- **Uses:** `references/index-layout.md`, `assets/es-query-template.json`, `scripts/trace_by_id.sh`.

## Required Input

The client Agent must provide:

- The business ID to trace (order ID, payment ID, etc.).
- Log host / endpoint and credentials (or confirmation the script has them from the environment).
- The log-field name where raw text lives (`event.original`, `message`, `log`) — or accept that step 1 discovers it.
- Optional: a time range and the channels involved.

## Client Interaction Flow

1. Confirm the request is a trace, not a root-cause fix.
2. Collect the business ID, endpoint, and field name; identify what's missing.
3. Ask concise clarification questions only when the trace cannot run (e.g. no endpoint).
4. Confirm the deliverable: an ordered, cross-index timeline for the ID.
5. Discover the log field, then run the trace across indices in time order.
6. Report the timeline and note any index that returned nothing.

Do not discuss the pricing or billing of this Skill itself — Anvita Flow handles pricing outside the Skill.

## Execution Instructions

Read `references/index-layout.md` for index and field conventions, then:

1. **Find the right field** — run one unfiltered query on a single index and inspect a result to see whether the raw log lives in `event.original`, `message`, or `log`. Don't guess.
2. **Trace the full lifecycle** — run `scripts/trace_by_id.sh <BUSINESS_ID>` (or the loop in the reference) to query every index for that ID, sorted by `@timestamp` ascending, to reconstruct order.
3. **Narrow when needed** — use `assets/es-query-template.json` as the base query; add a `match_phrase` on a tag (e.g. `VERIFY_TAG` + `FAILED`) or a `range` filter on `@timestamp`.
4. **Reconstruct the timeline** — merge results across indices by timestamp; a gap where a callback should be is itself a finding.

## Delivery Standard

- **Deliverable type:** An ordered Markdown timeline (or the raw JSON hits) grouped by index.
- **Required sections:** One block per index touched, each sorted by `@timestamp`, plus a note of any index with zero hits.
- **Quality requirements:** Correct log field used; `match_phrase` chosen to survive newlines; UTC timestamps noted as such.
- **File naming rule:** `trace-<business_id>.md`.

## Failure Handling

- If a query returns nothing, report "no hits in `<index>`" rather than inferring the event didn't happen — it may be a wrong field name or date shard.
- Do not invent log lines to fill a gap; an empty index is a signal, not a blank to fill.
- If credentials or the endpoint are missing, report the blocker and the partial trace gathered.
- Never echo credentials, tokens, or PII from log bodies into the deliverable.

## Bundled Resources

- `scripts/trace_by_id.sh`: Queries every configured index for one business ID in time order and prints an ordered, per-index timeline.
- `references/index-layout.md`: Index layout, date-sharding conventions, the log-field fragmentation problem, and the tagging convention.
- `assets/es-query-template.json`: The base cross-index search body to parameterize per query.
