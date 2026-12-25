"""Order and refund tools: Unity Catalog functions (Chapter 10, 10.5 and 10.7).

The functions are created by setup/03_support_tools.sql and setup/04_refund_eligibility.py.
"""
from databricks_langchain import UCFunctionToolkit

FUNCTIONS = [
    "handbook.support_tools.get_order_status",
    "handbook.support_tools.refund_eligibility",
]


def uc_tools():
    """Return get_order_status and refund_eligibility as LangChain tools."""
    return UCFunctionToolkit(function_names=FUNCTIONS).tools
