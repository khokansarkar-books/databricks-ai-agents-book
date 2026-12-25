# Building AI Agents on Databricks (January 2027 edition)
# 23.6 Writes: propose, approve, apply
# As printed in the book. See ERRATA.md for corrections.

from databricks.sdk.service.sql import StatementParameterListItem as P
from langgraph.types import interrupt

@mlflow.trace(span_type=SpanType.TOOL, name="propose_forecast_change")
def propose_forecast_change(entity: str, cost_center: str, period: str,
                            proposed_amount: float, reason: str, *, session) -> dict:
    current = read_forecast_line(entity, cost_center, period, client=session.user_client)
    if current is None:
        raise PermissionError("No forecast line you can see for that entity, cost centre and period.")

    decision = interrupt({
        "type": "confirm_forecast_proposal",
        "entity": entity, "cost_center": cost_center, "period": period,
        "current_amount": current, "proposed_amount": proposed_amount, "reason": reason,
    })
    if not decision.get("confirmed"):
        return {"status": "cancelled"}

    session.agent_client.statement_execution.execute_statement(
        warehouse_id=WAREHOUSE_ID,
        statement="""
          INSERT INTO finance.planning.forecast_proposals
          VALUES (uuid(), :requested_by, current_timestamp(), :entity, :cost_center,
                  :period, :current_amount, :proposed_amount, :reason, :trace_id,
                  'PENDING', NULL, NULL, NULL)""",
        parameters=[
            P(name="requested_by", value=session.user_email),
            P(name="entity", value=entity),
            P(name="cost_center", value=cost_center),
            P(name="period", value=period, type="DATE"),
            P(name="current_amount", value=str(current), type="DECIMAL(18,2)"),
            P(name="proposed_amount", value=str(proposed_amount), type="DECIMAL(18,2)"),
            P(name="reason", value=reason),
            P(name="trace_id", value=mlflow.get_current_active_span().trace_id),
        ],
    )
    return {"status": "PENDING", "next_step": "A controller will review the proposal."}
