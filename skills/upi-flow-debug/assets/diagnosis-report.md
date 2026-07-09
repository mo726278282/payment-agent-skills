# Flow Diagnosis: {{business_id}}

- **Channel:** {{channel_name}} / type {{channel_type}}
- **Key field:** {{vpa | qr_id | account_number}}
- **Date:** {{date}}

## ① Stored value
```
{{stored_value}}   (updated_at: {{updated_at}})
```

## ② Live source value
```
{{live_value}}     (fetched live, not cached)
```

## ③ Comparison
- Verdict: {{match | mismatch | source_null | callback_never_fired}}
- Interpretation: {{...}}

## ④ Callback trace
- Callback found in api-gateway logs: {{yes | no}}
- Evidence: {{log line / timestamp}}

## ⑤ Collector trace
- Pulled data: {{yes | no}}
- Attempted callback: {{yes | no}}
- Callback parameters correct: {{yes | no}}
- Evidence: {{log line / timestamp}}

## Channel change-detection type
- {{compares-then-updates | overwrites-blindly}}
- Risk of a silently lost correct value: {{yes | no}}

## Conclusion
- **Broken link:** {{collector | callback | handler | persistence | none — data is consistent}}
- **Evidence:** {{...}}
- **Fix / next step:** {{...}}
