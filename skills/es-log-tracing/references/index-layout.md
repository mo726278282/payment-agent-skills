# Index Layout and Log Conventions

Background reference for the es-log-tracing Skill. Read this before building a trace query.

## Index layout

A typical payment system splits logs across indices by function:

| Index/topic | What's in it | Used for |
|-------------|-------------|----------|
| `order-verification-*` | Timeout verification flow | Release/cancel decisions |
| `api-gateway-*` | HTTP request logs | Callbacks, API calls |
| `channel-a-*` | Channel A collector | Channel A operations |
| `channel-b-*` | Channel B collector | Channel B operations |

Indices are usually time-sharded: `{prefix}-{YYYY.MM.dd}`. A `{prefix}-*` glob hits every shard.

## The log-field fragmentation problem

Different logging pipelines put the raw log line in different fields:

- `event.original` — Filebeat raw log
- `message` — parsed subset (may not contain everything)
- `log` — some agents use this

Do not guess. Run a query without filters on one index and inspect a result to see where the
text lives, then use that field name (`LOG_FIELD`) in every query.

## Log tagging convention

Structured tags make cross-index search efficient:

```
[ORDER_TIMEOUT][UPI_CHECK] field=value, field2=value2
[ORDER_TIMEOUT][BILL_PROBE] channel=A, result=ok
[COLLECTOR_HEALTH] channel=A, online=true
```

Fixed-prefix tags are ideal for `match_phrase`. `key=value` pairs are ideal for downstream
`grep`/`awk`.

## Pitfalls

1. **Field-name fragmentation** — different services use different field names. Check before searching.
2. **Index date format** — confirm `prefix-YYYY.MM.dd` vs `prefix-YYYY-MM-dd`.
3. **match_phrase vs newlines** — if logs contain `\n`, search a substring that doesn't cross the break, or use `match`.
4. **size cap** — ES defaults to 10 results. Bump `size` when you need more.
5. **Timezone** — `@timestamp` is usually UTC. Adjust your mental clock.
