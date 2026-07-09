---
name: upi-flow-debug
description: Trace payment data from collector to callback to persistence to find where a stored value diverged from its source. Use when the database value doesn't match what the data source reports and the Agent needs to locate the broken link in the chain.
---

# Payment Data Flow Debugging

When the stored value disagrees with the source, the discrepancy is on one link in the chain.
This Skill walks the chain in order to find it.

## Capability

- **Provides:** A five-step diagnosis (stored → live → compare → callback → collector), the extractor pattern, a change-detection comparison table, and a one-shot diagnosis script.
- **Handles:** "Stored value doesn't match source", "the callback didn't update the DB", "which link dropped the data".
- **Out of scope:** Onboarding a new channel (use `payment-channel-onboard`); pure log tracing without a mismatch (use `es-log-tracing`); business rules on which value is "correct".
- **Uses:** `references/extractor-pattern.md`, `assets/diagnosis-report.md`, `scripts/diagnose_flow.sh`.

## Required Input

The client Agent must provide:

- The business ID with the suspected mismatch.
- Channel name / type.
- DB access (or the stored value), source access (or the live value), and log access.
- The key field being compared (VPA, QR ID, account number, etc.).

## Client Interaction Flow

1. Confirm there's an actual stored-vs-source mismatch to diagnose.
2. Collect the business ID, channel, and access to DB / source / logs.
3. Ask concise clarification questions only when a step can't run.
4. Confirm the deliverable: which link broke and the evidence.
5. Walk the five steps in order; don't skip ahead.
6. Report the broken link, the evidence, and the change-detection type of the channel.

Do not discuss the pricing or billing of this Skill itself — Anvita Flow handles pricing outside the Skill.

## Execution Instructions

The chain: `Collector pull → Callback → Backend handler → Persist`. Walk it in order — read
`references/extractor-pattern.md` for the extractor and change-detection details.

1. **① Check stored value** — `SELECT key_field, updated_at FROM data_table WHERE id = <business_id>;`
2. **② Check live source** — call `fetch_from_source(business_id, channel_type)`.
3. **③ Compare** — use the outcome table: match = fine; both differ = keep digging; live `null` = source query failed; stored `null` = callback never fired.
4. **④ Trace the callback** — search API-gateway logs for the callback endpoint + business ID. No callback found means the collector didn't send it or the send failed.
5. **⑤ Trace the collector** — search collector logs for the business ID: did it pull data, attempt the callback, and send correct parameters?
6. **Run the script** — `scripts/diagnose_flow.sh <ID>` runs stored / live / callback-log / collector-log in one shot.
7. **Note the channel's change-detection type** — some channels overwrite blindly and can silently replace a correct value with a stale one.

## Delivery Standard

- **Deliverable type:** A filled diagnosis report (from `assets/diagnosis-report.md`).
- **Required sections:** Stored value, live value, comparison verdict, callback trace, collector trace, conclusion (which link broke).
- **Quality requirements:** Each step's evidence recorded; extractor referenced the API handler not the collector; live (not cached) data confirmed.
- **File naming rule:** `flow-diagnosis-<business_id>.md`.

## Failure Handling

- Do not conclude a link is fine without evidence for it — an unchecked step is not a passed step.
- If a channel overwrites without comparing, flag that the "correct" value may already be lost rather than asserting the current value is right.
- If a source query is cached, refetch live before comparing.
- Never expose credentials, tokens, or another business ID's data.

## Bundled Resources

- `scripts/diagnose_flow.sh`: One-shot diagnosis — prints stored value, live value, callback logs, and collector logs for one ID.
- `references/extractor-pattern.md`: The extractor pattern, why to reference the API handler, and the channel change-detection comparison.
- `assets/diagnosis-report.md`: Output template for recording each step's evidence and the conclusion.
