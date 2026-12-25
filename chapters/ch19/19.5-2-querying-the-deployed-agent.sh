# Building AI Agents on Databricks (January 2027 edition)
# 19.5 Querying the deployed agent
# As printed in the book. See ERRATA.md for corrections.

APP_URL=$(databricks apps get agent-bricks-support-supervisor --output json | jq -r .url)
TOKEN=$(databricks auth token --profile prod | jq -r .access_token)

curl --request POST "$APP_URL/api/invocations" \
  --header "Authorization: Bearer $TOKEN" \
  --header "Content-Type: application/json" \
  --data '{"input": [{"role": "user", "content": "Where is my order?"}]}'
