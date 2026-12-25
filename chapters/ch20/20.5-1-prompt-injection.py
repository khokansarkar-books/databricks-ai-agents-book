# Building AI Agents on Databricks (January 2027 edition)
# 20.5 Prompt injection
# As printed in the book. See ERRATA.md for corrections.

from mlflow.entities import SpanType
import mlflow

@mlflow.trace(span_type=SpanType.TOOL, name="create_ticket")
def create_ticket(order_id: str, summary: str, *, session) -> dict:
    order = orders.get(order_id)
    if order is None or order.customer_id != session.customer_id:
        raise PermissionError("This order does not belong to the signed-in customer.")
    if len(summary) > 2000:
        raise ValueError("Ticket summary is too long.")
    return ticketing.request_approval(order_id=order_id, summary=summary,
                                      requested_by=session.customer_id)
