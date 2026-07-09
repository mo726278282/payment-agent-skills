# Channel Onboarding Checklist: {{channel_name}}

- **Channel type ID:** {{channel_type_id}}
- **Auth model:** {{otp | oauth2 | api_key | mtls}}
- **Proxy required:** {{yes | no}}
- **Date started:** {{date}}

## 1. Research
- [ ] Auth model confirmed
- [ ] Response shape documented (path to the needed field)
- [ ] Network / region / proxy requirements confirmed

## 2. Channel Handler
- [ ] `pre_login()`
- [ ] `send_otp()`  (if applicable)
- [ ] `verify_otp()`
- [ ] `fetch_accounts()`
- [ ] `set_active()`
- [ ] Reuses `BaseHandler` (no copy-pasted infrastructure)

## 3. Dispatch registration
- [ ] pre_login endpoint
- [ ] send_otp endpoint
- [ ] verify_otp endpoint
- [ ] fetch_accounts endpoint
- [ ] set_active endpoint

## 4. Collector (if persistent process needed)
- [ ] Login + session maintenance
- [ ] Interval polling
- [ ] Callback POST matches contract
- [ ] Handles token expiry / proxy failure / rate limits

## 5. Data extractor
- [ ] Pure function, references API handler (not Collector)
- [ ] Returns normalized field
- [ ] Handles the channel's specific format (VPA / QR ID / account number)

## 6. Verification pipeline mappings
- [ ] `channel_type_id → channel_name`
- [ ] `channel_name → data_source`
- [ ] Channel-specific checks (if any)

## 7. Database
- [ ] `INSERT INTO channel_type (name, status) VALUES ('{{CHANNEL_NAME}}', 1);`

## Verification
- [ ] Handler passes HTTP tests for every endpoint
- [ ] Collector can login and retrieve data
- [ ] Callback correctly updates backend state
- [ ] Extractor returns live data for the channel
- [ ] Log system shows the full login → fetch → callback trace
- [ ] Verification pipeline (if present) handles this channel correctly

## Pitfalls checked
- [ ] Phone/account format normalized before comparing
- [ ] Proxy config stored in config store, not hardcoded
- [ ] HTTP client survives TLS fingerprinting (e.g. `curl_cffi`) if the channel blocks vanilla `requests`
- [ ] No handler duplication left behind
- [ ] No dispatch endpoint missing the channel branch
- [ ] Channel name spelled consistently everywhere (no `paytm_business` vs `paytmbusiness` drift)
