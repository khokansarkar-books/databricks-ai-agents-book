# Building AI Agents on Databricks (January 2027 edition)
# 5.5 Hands-on: the support agent in LangGraph — Step 1 — Install and authenticate
# As printed in the book. See ERRATA.md for corrections.

uv tool install databricks-agentbricks        # or: pip install databricks-agentbricks
databricks auth login --host https://<your-workspace-url> --profile handbook
agentbricks login --profile handbook
