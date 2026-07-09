# Extractor Pattern and Change Detection

Background reference for the upi-flow-debug Skill.

## The chain

```
Collector pull → Callback → Backend handler → Persist
fetch_data()     callback    handler           UPDATE db
     │               │           │                │
   source API    POST /callback  parse+validate   write to store
```

Don't guess which link. Check each one in order.

## Compare table (step ③)

| Stored | Live | Meaning |
|--------|------|---------|
| `abc@bank` | `abc@bank` | ✅ All good |
| `abc@bank` | `xyz@bank` | ❌ Mismatch — keep digging |
| `abc@bank` | `null` | ⚠️ Source query failed — check source availability |
| `null` | `abc@bank` | ❌ Callback never fired — trace the callback path |

## The extractor pattern

All channel data extraction lives in one place:

```
fetch_value_by_id(id, channel)
  → call_channel_api(id, channel)
  → extractors[channel](response_json)
  → normalized_value
```

Each extractor is a pure function: raw JSON in, normalized field out, no side effects.

When writing an extractor for a new channel, **reference the API handler, not the collector**.
The API handler does pure HTTP calls; the collector may mix in UI automation or WebView logic
you don't want in a headless extraction.

## Channel change-detection differences

Not all channels detect value changes the same way — this matters for consistency:

| Channel | Detects change | Records history | Maintains list |
|---------|:---:|:---:|:---:|
| A | ✅ compares then updates | ✅ old→new tracked | ✅ appends |
| B | ❌ overwrites blindly | ❌ | ❌ stores current only |

Channel B can silently overwrite a correct value with a stale one. Know which type you're
dealing with before trusting the stored value.

## Pitfalls

1. **Wrong reference code** — for extractors, look at the API handler (pure HTTP), not the collector (interactive login).
2. **Silent overwrites** — some channels don't compare before updating.
3. **Format variance** — different channels return different formats (VPA, QR ID, account number). Normalize in the extractor.
4. **Cache pollution** — extractors may cache results. When debugging, confirm you're on live data.
