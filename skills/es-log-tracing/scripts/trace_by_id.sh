#!/usr/bin/env bash
# Trace one business ID across every log index, in time order.
#
# Usage:
#   ES_HOST=https://es-host:9200 ES_AUTH='user:password' LOG_FIELD='event.original' \
#     ./trace_by_id.sh <BUSINESS_ID> [index1 index2 ...]
#
# Defaults are placeholders — set ES_HOST / ES_AUTH / LOG_FIELD for your stack.
# Discover LOG_FIELD first by inspecting one unfiltered result (see references/index-layout.md).
set -euo pipefail

BUSINESS_ID="${1:?usage: trace_by_id.sh <BUSINESS_ID> [indices...]}"
shift || true

ES_HOST="${ES_HOST:-https://es-host:9200}"
ES_AUTH="${ES_AUTH:-user:password}"
LOG_FIELD="${LOG_FIELD:-event.original}"

# Indices to sweep (override by passing them as extra args).
if [ "$#" -gt 0 ]; then
  INDICES=("$@")
else
  INDICES=(order-verification api-gateway channel-a channel-b)
fi

for idx in "${INDICES[@]}"; do
  echo "=== ${idx}-* ==="
  curl -s -u "$ES_AUTH" \
    "${ES_HOST}/${idx}-*/_search" \
    -H 'Content-Type: application/json' \
    -d "{
      \"query\": {\"match_phrase\": {\"${LOG_FIELD}\": \"${BUSINESS_ID}\"}},
      \"_source\": [\"@timestamp\", \"${LOG_FIELD}\"],
      \"size\": 20,
      \"sort\": [{\"@timestamp\": \"asc\"}]
    }"
  echo
done
