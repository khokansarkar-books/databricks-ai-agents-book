# Building AI Agents on Databricks (January 2027 edition)
# 5.5 Hands-on: the support agent in LangGraph — Step 4 — Add the order tool
# As printed in the book. See ERRATA.md for corrections.

import os
from databricks.sdk import WorkspaceClient
from databricks.sdk.service.sql import StatementParameterListItem
from langchain_core.tools import tool

w = WorkspaceClient()
WAREHOUSE_ID = os.environ["WAREHOUSE_ID"]   # a SQL warehouse the agent may use

@tool
def get_order_status(order_id: str) -> str:
    """Look up the shipping status and ETA of one Acme order by its order ID (digits only)."""
    res = w.statement_execution.execute_statement(
        warehouse_id=WAREHOUSE_ID,
        statement="SELECT status, eta FROM handbook.support.orders WHERE order_id = :order_id",
        parameters=[StatementParameterListItem(name="order_id", value=order_id)],
    )
    rows = res.result.data_array if res.result else None
    if not rows:
        return "not_found"
    status, eta = rows[0]
    return f"status={status}, eta={eta}"
