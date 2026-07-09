---
name: payment-channel-onboard
description: Onboard a new bank, wallet, or third-party payment channel using a repeatable multi-channel adapter checklist. Use when the Agent needs to add a payment channel to a system that already integrates several, and wants each integration consistent and contained.
---

# Payment Channel Adapter Pattern

A repeatable checklist for adding a new payment channel to a multi-channel system so every integration stays consistent, isolated, and testable.

## Capability

- **Provides:** A 7-step onboarding path — Channel Handler, dispatch registration, Collector, data extractor, verification-pipeline mappings, and database setup — plus a verification and pitfall list.
- **Handles:** "Add channel X", "how do I structure a new bank/wallet integration", "what am I missing before this channel goes live".
- **Out of scope:** Writing the channel-specific API client for a bank whose docs the Agent has not supplied; credential provisioning; production deployment.
- **Uses:** `references/base-handler-contract.md`, `assets/onboarding-checklist.md`, `scripts/verify_channel_registration.py`.

## Required Input

The client Agent must provide:

- Channel name (canonical identifier) and channel type ID.
- Auth model (OTP / OAuth2 / API key / mutual TLS).
- API response shape for the field(s) to be extracted.
- Network constraints (region lock, proxy required).
- Whether the system already has a `BaseHandler`, a Collector layer, and a timeout/hold verification pipeline.

## Client Interaction Flow

1. Confirm the request is a channel onboarding, not a bug in an existing channel.
2. Collect the Required Input; identify what is missing.
3. Ask concise clarification questions only for genuinely blocking gaps (e.g. auth model, response shape).
4. Confirm the deliverable: a completed onboarding checklist and/or the code for each layer.
5. Execute the checklist, reading `references/base-handler-contract.md` for the shared contract.
6. Report which steps are done, which are blocked, and any assumptions made.

Do not discuss the pricing or billing of this Skill itself — Anvita Flow handles pricing outside the Skill.

## Execution Instructions

1. **Validate input** — confirm channel name, auth model, and response shape are known. Read `references/base-handler-contract.md` for the layer architecture and method signatures.
2. **Research the channel API** — answer three questions before writing code: auth model, response shape (how deep is the needed field), network requirements (region lock, proxy).
3. **Implement the Channel Handler** — a `<Channel>Handler` exposing `pre_login`, `send_otp`, `verify_otp`, `fetch_accounts`, `set_active`. If this is the second channel, extract a `BaseHandler` first — do not copy-paste infrastructure.
4. **Register in the dispatch layer** — add the channel branch to *every* endpoint (pre_login, send_otp, verify_otp, fetch_accounts, set_active). A missing branch is a silent 404.
5. **Build the Collector** — if the channel needs persistent polling, add a worker that logs in, maintains session, polls, and POSTs results using the callback contract in the reference.
6. **Build the data extractor** — one pure function per channel: raw API response in, normalized field out. Reference the API handler, not the Collector.
7. **Update the verification pipeline** — add `channel_type_id → channel_name` and `channel_name → data_source` mappings, plus any channel-specific checks.
8. **Database** — `INSERT INTO channel_type (name, status) VALUES ('CHANNEL_NAME', 1);`
9. **Verify** — run `scripts/verify_channel_registration.py` against a manifest of the channel to confirm every layer is wired, then walk the checklist in `assets/onboarding-checklist.md`.

## Delivery Standard

- **Deliverable type:** Completed Markdown checklist (from `assets/onboarding-checklist.md`) and/or per-layer code.
- **Required sections:** Handler, dispatch, Collector, extractor, pipeline mappings, database, verification results.
- **Quality requirements:** Every dispatch endpoint carries the channel branch; both mapping tables updated; extractor is a pure function; full login → fetch → callback trace visible in logs.
- **File naming rule:** `channel-onboarding-<channel_name>.md`.

## Failure Handling

- Do not invent an API contract for a channel whose documentation was not provided — request it.
- If the system has no `BaseHandler` yet and this is the second channel, flag the duplication risk explicitly rather than silently copying.
- If a step cannot be completed (e.g. no test credentials), report the cause and the steps already finished.
- Never expose credentials, proxy configs, tokens, or another channel's data in output.

## Bundled Resources

- `scripts/verify_channel_registration.py`: Validates a channel manifest — checks all handler methods, dispatch endpoints, and both mapping tables are present; reports gaps.
- `references/base-handler-contract.md`: Layer architecture, `BaseHandler` responsibilities, method signatures, and the Collector→backend callback contract.
- `assets/onboarding-checklist.md`: Fillable 7-step onboarding checklist with the verification list and pitfalls.
