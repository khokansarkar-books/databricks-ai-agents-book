# Building AI Agents on Databricks (January 2027 edition)
# 5.5 Hands-on: the support agent in LangGraph — Step 6 — Check, deploy and query
# As printed in the book. See ERRATA.md for corrections.

agentbricks doctor .
agentbricks deploy
agentbricks endpoint invoke agent-bricks-support-agent \
  --path /api/invocations \
  --json "{\"id\":\"$(uuidgen)\",\"session_id\":\"$(uuidgen)\",\"input\":[{\"role\":\"user\",\"content\":\"Where is order 4417?\"}]}"
