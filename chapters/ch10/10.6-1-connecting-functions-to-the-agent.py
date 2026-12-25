# Building AI Agents on Databricks (January 2027 edition)
# 10.6 Connecting functions to the agent
# As printed in the book. See ERRATA.md for corrections.

from databricks.sdk import WorkspaceClient
from databricks_langchain import (
    ChatDatabricks, DatabricksMCPServer, DatabricksMultiServerMCPClient,
)
from langgraph.prebuilt import create_react_agent

w = WorkspaceClient()
mcp_client = DatabricksMultiServerMCPClient([
    DatabricksMCPServer(
        name="support-tools",
        url=f"{w.config.host}/api/2.0/mcp/functions/handbook/support_tools",
        workspace_client=w,
    ),
])

async def build_agent():
    tools = await mcp_client.get_tools()          # get_order_status, refund_eligibility
    return create_react_agent(ChatDatabricks(model=MODEL), tools=tools, prompt=SYSTEM)  # policy_agent stays bound in agent.toml (Chapter 6)
