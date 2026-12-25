#!/usr/bin/env bash
# ci/smoke_test.sh <app-name>
set -euo pipefail
APP_URL=$(databricks apps get "$1" --output json | jq -r .url)
TOKEN=$(databricks auth token | jq -r .access_token)
for attempt in 1 2 3 4 5 6; do
  STATUS=$(curl -s -o /dev/null -w '%{http_code}' -X POST "$APP_URL/api/invocations" \
    -H "Authorization: Bearer $TOKEN" -H "Content-Type: application/json" \
    -d '{"input": [{"role": "user", "content": "ping"}]}')
  [ "$STATUS" = "200" ] && exit 0
  sleep 20
done
echo "Smoke test failed with HTTP $STATUS" && exit 1
