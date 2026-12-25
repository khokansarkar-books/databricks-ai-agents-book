# Building AI Agents on Databricks (January 2027 edition)
# 20.3 Unity Gateway: one control point for models and tools
# As printed in the book. See ERRATA.md for corrections.

from databricks_langchain import ChatDatabricks

llm = ChatDatabricks(model="support-chat", use_ai_gateway=True)
