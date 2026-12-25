"""The support agent's graph (Chapters 5, 6, 10, 12 and 15).

In a project created with `agentbricks init --framework langgraph support-agent` (5.5 Step 2),
use build_graph() where the template builds its graph. The template defines the model
endpoint; here it is read from the AGENT_MODEL environment variable.

policy_agent (the Genie Agent from Chapter 4) is not listed here: it is bound in agent.toml
(Chapter 6) and the Agent Bricks server adds it to the agent's tools.
"""
import os
from pathlib import Path

from databricks_langchain import ChatDatabricks
from langgraph.prebuilt import create_react_agent

from agent.tools.order_tools import uc_tools
from agent.tools.tickets import get_ticket, open_ticket

PROMPT_FILE = Path(__file__).parent / "prompts" / "system.md"   # prompts are files (Chapter 3)


def build_graph(extra_tools=(), checkpointer=None):
    """extra_tools: tools the server provides, such as policy_agent and the memory tools (15.3).
    checkpointer: needed for open_ticket's approval pause (12.5 Step 5)."""
    llm = ChatDatabricks(model=os.environ["AGENT_MODEL"])
    tools = uc_tools() + [get_ticket, open_ticket] + list(extra_tools)
    return create_react_agent(llm, tools=tools, prompt=PROMPT_FILE.read_text(),
                              checkpointer=checkpointer)
