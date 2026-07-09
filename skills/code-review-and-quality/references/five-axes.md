# Five-Axis Review Rubric

Background reference for the code-review-and-quality Skill.

**Approval standard:** approve a change when it definitely improves overall code health, even if
it isn't perfect. Don't block because it isn't exactly how you'd write it.

## 1. Correctness — Does it do the right thing?
- Logic correct? Edge cases covered?
- Null handling? Exception paths?
- Concurrency-safe? Transaction boundaries correct?

## 2. Readability — Can someone understand this in 6 months?
- Names clearly express intent?
- Complex logic commented?
- Function length reasonable (< 50 lines)?

## 3. Architecture — Is it in the right place?
- Follows existing patterns?
- New dependencies justified?
- Correct layer (handler / service / model)?

## 4. Security — Any vulnerabilities?
- SQL injection (parameterized queries)?
- Sensitive info in logs (passwords, tokens)?
- Input validation sufficient?

## 5. Performance — Will it slow things down?
- N+1 queries?
- Unnecessary large data loads?
- Missing indices?

## Payment-system-specific checks

### Dual-path sync
If you changed the TIMEOUT path, the HOLD_RETRY path must be synced. Most common bug source.

### Channel handler duplication
Does the new handler reuse `BaseHandler`, or copy-paste 400 lines of infrastructure?

### Logging
New critical operations must have corresponding logs in `[TAG][STEP]` format.

### Mapping tables
When adding a channel, are both `channel_id_to_name` and `channel_name_to_source` updated?
