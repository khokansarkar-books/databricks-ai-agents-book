# Building AI Agents on Databricks (January 2027 edition)
# 12.5 Hands-on: read and open tickets with approval — Step 5 — Run and resume
# As printed in the book. See ERRATA.md for corrections.

from langgraph.checkpoint.memory import MemorySaver
from langgraph.types import Command

graph = create_react_agent(llm, tools=tools + [get_ticket, open_ticket],
                           prompt=SYSTEM, checkpointer=MemorySaver())
cfg = {"configurable": {"thread_id": "demo-1"}}

first = graph.invoke({"messages": [{"role": "user",
    "content": "Order 4417 arrived broken and I want someone to call me."}]}, cfg)
# first contains the interrupt payload: show it to a reviewer

result = graph.invoke(Command(resume={"approved": True}), cfg)
