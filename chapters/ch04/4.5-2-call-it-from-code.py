# Building AI Agents on Databricks (January 2027 edition)
# 4.5 Hands-on: the support policy agent — Step 7 — Call it from code
# As printed in the book. See ERRATA.md for corrections.

from databricks.sdk import WorkspaceClient
from databricks_openai import DatabricksOpenAI

AGENT_ID = "<the agent's ID>"  # from the agent's URL
w = WorkspaceClient()
client = DatabricksOpenAI(workspace_client=w)
client.base_url = f"{w.config.host}/api/2.0/genie/agents/{AGENT_ID}"

stream = client.responses.create(
    model="genie-agent",
    input=[{"type": "message", "role": "user",
            "content": "Can I return an opened item?"}],
    stream=True,
)
for event in stream:
    if event.type == "response.output_text.delta":
        print(event.delta, end="")
