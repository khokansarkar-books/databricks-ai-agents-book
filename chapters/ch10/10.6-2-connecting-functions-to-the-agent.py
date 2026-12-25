# Building AI Agents on Databricks (January 2027 edition)
# 10.6 Connecting functions to the agent
# As printed in the book. See ERRATA.md for corrections.

from databricks_langchain import UCFunctionToolkit

toolkit = UCFunctionToolkit(function_names=[
    "handbook.support_tools.get_order_status",
    "handbook.support_tools.refund_eligibility",
])
tools = toolkit.tools
