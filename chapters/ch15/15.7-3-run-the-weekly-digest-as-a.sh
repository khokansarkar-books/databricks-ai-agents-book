# Building AI Agents on Databricks (January 2027 edition)
# 15.7 Hands-on: memory, sessions and a background report — Step 4 — Run the weekly digest as a background invocation
# As printed in the book. See ERRATA.md for corrections.

ID=$(uuidgen)
curl -X POST "$SUPERVISOR_URL/api/invocations" \
  -H "Authorization: Bearer $TOKEN" -H 'Content-Type: application/json' \
  -d "{\"id\":\"$ID\",\"background\":true,\"input\":[{\"role\":\"user\",\"content\":\"Write this week's returns digest for support leads\"}]}"

curl -H "Authorization: Bearer $TOKEN" "$SUPERVISOR_URL/api/invocations/$ID"   # poll until complete
