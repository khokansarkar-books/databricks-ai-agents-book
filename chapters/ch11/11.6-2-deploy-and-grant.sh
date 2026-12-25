# Building AI Agents on Databricks (January 2027 edition)
# 11.6 Hands-on: one agent, four MCP servers — Step 3 — Deploy and grant
# As printed in the book. See ERRATA.md for corrections.

DATABRICKS_USERNAME=$(databricks current-user me | jq -r .userName)
databricks sync . "/Users/$DATABRICKS_USERNAME/mcp-shipping"
databricks apps deploy mcp-shipping --source-code-path "/Workspace/Users/$DATABRICKS_USERNAME/mcp-shipping"
