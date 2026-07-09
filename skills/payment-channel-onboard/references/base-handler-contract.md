# Base Channel Handler Contract

Background reference for the payment-channel-onboard Skill. Read this when implementing a
new Channel Handler or extracting shared infrastructure.

## Layer architecture

```
                    ┌──────────────────┐
                    │   Dispatch Layer  │  ← routes by channel_name
                    └────────┬─────────┘
                             │
              ┌──────────────┼──────────────┐
              ▼              ▼              ▼
        ┌──────────┐  ┌──────────┐  ┌──────────┐
        │Channel A │  │Channel B │  │Channel C │  ← Channel Handler
        │ Handler  │  │ Handler  │  │ Handler  │
        └──────────┘  └──────────┘  └──────────┘
              │              │              │
              ▼              ▼              ▼
        ┌──────────────────────────────────────┐
        │       Base Channel Handler           │  ← shared infrastructure
        │  DB ops · Session mgmt · Retry/lock  │
        │  Credential crypto · Proxy mgmt      │
        │  Error logging · Health checks       │
        └──────────────────────────────────────┘
```

The dispatch layer does not need to know how each channel works — every channel exposes the
same interface. The base class owns database connections, session storage, retry logic, proxy
rotation, and error logging. Subclasses write only the channel-specific API calls and parsers.

## Handler method contract

Every `<Channel>Handler` implements:

| Method | Responsibility |
|--------|----------------|
| `pre_login()` | Initialize session, verify user credentials |
| `send_otp()` | Deliver OTP (if the channel uses one) |
| `verify_otp()` | Validate the submitted OTP |
| `fetch_accounts()` | Pull the account / wallet list |
| `set_active()` | Select the active account |

## BaseHandler responsibilities

Extract these into `BaseChannelHandler` before the second channel is added:

- Database read/write helpers.
- Session creation, storage, and expiry.
- Retry with backoff and per-user locking.
- Credential encryption / decryption.
- Proxy selection and rotation (from a config store, never hardcoded).
- Failed-attempt tracking (`_check_login_failed_attempts`, `_record_login_failed_attempt`).
- Structured error logging and health checks.

Subclasses then contain business logic only.

## Collector → backend callback contract

When a channel needs a persistent Collector process, it posts results to the backend using
this shape:

```json
{
  "channel_id": "xxx",
  "type": "ACCOUNT_UPDATE",
  "status": 1,
  "accounts": [{"id": "abc@bank", "name": "Bank Name"}]
}
```

The Collector flow: login → maintain session → poll on interval → POST results. It must
handle token expiry, proxy failures, and rate limits on its own.

## Extractor contract

```
fetch_value_by_id(id, channel)
  → call_channel_api(id, channel)
  → extractors[channel](response_json)
  → normalized_value
```

Each extractor is a pure function: raw API response in, normalized field out, no side effects.
Reference the API handler (pure HTTP), not the Collector (which may mix in UI automation).
