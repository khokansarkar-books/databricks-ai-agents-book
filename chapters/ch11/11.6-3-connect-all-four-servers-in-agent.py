# Building AI Agents on Databricks (January 2027 edition)
# 11.6 Hands-on: one agent, four MCP servers — Step 4 — Connect all four servers in agent/agent.py
# As printed in the book. See ERRATA.md for corrections.

host = w.config.host
mcp_client = DatabricksMultiServerMCPClient([
    DatabricksMCPServer(name="support-tools",
        url=f"{host}/api/2.0/mcp/functions/handbook/support_tools", workspace_client=w),
    DatabricksMCPServer(name="policy-search",
        url=f"{host}/api/2.0/mcp/ai-search/handbook/support/policy_index", workspace_client=w),
    DatabricksMCPServer(name="support-analytics",
        url=f"{host}/api/2.0/mcp/genie/{GENIE_SPACE_ID}", workspace_client=w),
    DatabricksMCPServer(name="shipping",
        url=f"{SHIPPING_APP_URL}/mcp", workspace_client=w),
])
