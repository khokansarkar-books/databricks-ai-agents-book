# Building AI Agents on Databricks (January 2027 edition)
# 5.5 Hands-on: the support agent in LangGraph — Step 4 — Add the order tool
# As printed in the book. See ERRATA.md for corrections.

from databricks_langchain import ChatDatabricks
from langgraph.prebuilt import create_react_agent

SYSTEM = open("agent/prompts/system.md").read()   # prompts are files (Chapter 3)
llm = ChatDatabricks(model=MODEL)                  # MODEL is defined by the template
graph = create_react_agent(llm, tools=[get_order_status], prompt=SYSTEM)
