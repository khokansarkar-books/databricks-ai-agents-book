# Building AI Agents on Databricks (January 2027 edition)
# 19.5 Querying the deployed agent
# As printed in the book. See ERRATA.md for corrections.

agentbricks --profile prod endpoint invoke agent-bricks-support-supervisor \
  --path /api/invocations \
  --data '{"input": [{"role": "user", "content": "Can I return a jacket after five weeks?"}]}'
