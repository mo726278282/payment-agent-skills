#!/usr/bin/env bash
# One-shot payment data flow diagnosis for a single business ID.
#
# Prints, in order: stored DB value, live source value, callback logs, collector logs.
# Set the connection variables for your environment before running — the defaults are
# placeholders.
#
# Usage:
#   ES_HOST=https://es-host:9200 ES_AUTH='user:pass' CHANNEL=channel_name \
#     ./diagnose_flow.sh <BUSINESS_ID>
set -euo pipefail

ID="${1:?usage: diagnose_flow.sh <BUSINESS_ID>}"

ES_HOST="${ES_HOST:-https://es-host:9200}"
ES_AUTH="${ES_AUTH:-user:pass}"
CHANNEL="${CHANNEL:-channel_name}"
LOG_FIELD="${LOG_FIELD:-event.original}"

echo "=== Stored ==="
mysql -e "SELECT key_field, updated_at FROM data_table WHERE id=$ID"

echo "=== Live (fetch fresh, not cached) ==="
python -c "from extractors import fetch; print(fetch('$ID', '$CHANNEL'))"

echo "=== Callback logs (api-gateway) ==="
curl -s -u "$ES_AUTH" "${ES_HOST}/api-gateway-*/_search" \
  -H 'Content-Type: application/json' \
  -d "{\"query\":{\"match_phrase\":{\"${LOG_FIELD}\":\"$ID\"}},\"size\":5,\"sort\":[{\"@timestamp\":\"asc\"}]}"
echo

echo "=== Collector logs (${CHANNEL}) ==="
curl -s -u "$ES_AUTH" "${ES_HOST}/${CHANNEL}-*/_search" \
  -H 'Content-Type: application/json' \
  -d "{\"query\":{\"match_phrase\":{\"${LOG_FIELD}\":\"$ID\"}},\"size\":5,\"sort\":[{\"@timestamp\":\"asc\"}]}"
echo
