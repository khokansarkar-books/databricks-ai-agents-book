# Building AI Agents on Databricks (January 2027 edition)
# 5.5 Hands-on: the support agent in LangGraph — Step 3 — Run the template unchanged
# As printed in the book. See ERRATA.md for corrections.

curl -X POST http://localhost:8000/api/invocations \
  -H 'Content-Type: application/json' \
  -d "{\"id\":\"$(uuidgen)\",\"session_id\":\"$(uuidgen)\",\"input\":[{\"role\":\"user\",\"content\":\"Hello\"}]}"
