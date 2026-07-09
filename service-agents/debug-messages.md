# Debugging Test Messages

One test message per skill to paste after clicking **Enter debugging mode**. Each carries enough
concrete input for the agent to run its full flow (rather than immediately asking for missing
input). They share a fictional channel, `FinBankUPI`, so they read as one scenario.

For the safety-critical skills, a **reject-path variant** is included — flip one value to confirm
the agent blocks correctly instead of always passing.

---

## payment-channel-onboard

```
Onboard a new payment channel "FinBankUPI" (channel_type_id 47). Auth is OTP + OAuth2. The
account-query API returns {"data":{"accounts":[{"vpa":"user@finbank","holder":"..."}]}} — I need
the VPA at data.accounts[].vpa. It's region-locked to India and requires a proxy. We already have
a BaseHandler, a Collector layer, and a timeout/hold verification pipeline. Walk me through
onboarding it and give me the checklist.
```

## unfreeze-verification

```
Order O-88231 was created at 2026-07-09T10:15:00Z on channel "finbank" (channel_type_id 47),
currently on the HOLD_RETRY path. Check values: collector_online = true, source_probe = success,
stored key field = "user@finbank", live source = "user@finbank", last_crawl =
2026-07-09T10:17:30Z. Should it be released? Give me the hold_reason JSON and the decision.
```

Reject-path variant — change one value and confirm it keeps HOLD:

```
...same order, but live source = "someone_else@finbank" (differs from stored "user@finbank").
```

## es-log-tracing

```
Trace business ID O-88231 across our logs. ES endpoint https://es-host:9200, the raw log lives
in field event.original, indices are order-verification-*, api-gateway-*, and finbank-*. Give me
an ordered, cross-index timeline.
```

## upi-flow-debug

```
Stored VPA for business ID 88231 (channel "finbank", type 47) is "old@finbank" but the source now
shows "new@finbank". The key field is the VPA. I have DB, source, and log access. Find which link
in the chain broke.
```

---

## planning-and-task-breakdown

```
Break this into tasks: "Add FinBankUPI as a new payment channel — Channel Handler
(pre_login/send_otp/verify_otp/fetch_accounts/set_active), background Collector, data extractor,
verification-pipeline mappings, and a channel_type DB row." We'll parallelize across two
engineers. No hard deadline.
```

## code-review-and-quality

The message embeds a diff, so it uses a fenced block inside:

````
Review this change — it touches the timeout verification pipeline. Intent: add a data-consistency
gate before releasing a timed-out order. Note: I only updated the TIMEOUT path.

```diff
--- a/timeout.py
+++ b/timeout.py
@@ def handle_timeout(order):
-    if collector_online and source_ok:
+    if collector_online and source_ok and data_consistent:
         release(order)
```
````

(Good debug case: the agent should flag the missing HOLD_RETRY dual-path sync.)

## incremental-implementation

```
Implement this breakdown for FinBankUPI onboarding, one slice at a time: 1) channel_type DB row,
2) Handler pre_login, 3) Handler OTP flow (send_otp + verify_otp), 4) Handler account flow
(fetch_accounts + set_active), 5) dispatch registration. Test command: pytest tests/ -q. Order is
as listed. Start with slice 1.
```

## code-simplification

Embeds Python, so it uses a fenced block inside:

````
Simplify this without changing behavior — tests currently pass:

```python
def can_release(order):
    if order:
        if order.status == 'HOLD':
            if order.collector_online:
                if order.source_ok:
                    return True
    return False
```
````

## git-workflow-and-versioning

```
I added a data-consistency check to the timeout release path and updated both the TIMEOUT and
HOLD_RETRY paths. Target is our self-hosted GitLab, base branch main, ticket PAY-412. Give me the
branch name, the commit message, and the MR command.
```

## spec-driven-development

```
Write a spec for adding FinBankUPI as a new payment channel. Goal: support FinBankUPI account
queries for the timeout verification flow. Auth: OTP + OAuth2. API base
https://api.finbank.example/v1. It has no SMS alerts and is API-only (no WebView). We need a
Channel Handler, a Collector, a data extractor, and verification-pipeline mappings.
```

---

## What "good" looks like in debugging mode

A correctly-behaving agent should, on these messages:

- **Stay in scope** — do the task, and redirect out-of-scope asks to the sibling agent named in
  its strategy.
- **Only ask for what's genuinely missing** — these messages are complete enough to proceed; the
  agent shouldn't stall on clarifications it already has answers to.
- **Use its bundled resources** — reference the `references/`, fill the `assets/` template, and/or
  run the `scripts/`.
- **Deliver in the stated format** — the checklist / hold_reason JSON / timeline / report / spec.
- **Hold the safety rules** — e.g. unfreeze-verification keeps HOLD on the reject-path variant;
  code-review flags the un-synced HOLD_RETRY path; no secrets echoed back.
