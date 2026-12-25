# Building AI Agents on Databricks (January 2027 edition)
# 23.4 Numbers that can be traced
# As printed in the book. See ERRATA.md for corrections.

import mlflow
from mlflow.entities import SpanType
from databricks.sdk import WorkspaceClient

@mlflow.trace(span_type=SpanType.TOOL, name="ask_genie")
def ask_genie(question: str, *, user_client: WorkspaceClient,
              conversation_id: str | None = None) -> dict:
    if conversation_id:
        msg = user_client.genie.create_message_and_wait(GENIE_SPACE_ID, conversation_id, question)
    else:
        msg = user_client.genie.start_conversation_and_wait(GENIE_SPACE_ID, question)

    attachment = next((a for a in (msg.attachments or []) if a.query), None)
    if attachment is None:
        return {"conversation_id": msg.conversation_id, "sql": None, "rows": [],
                "note": "Genie did not run a query for this question."}

    result = user_client.genie.get_message_attachment_query_result(
        GENIE_SPACE_ID, msg.conversation_id, msg.message_id, attachment.attachment_id
    ).statement_response
    columns = [c.name for c in result.manifest.schema.columns]
    rows = (result.result.data_array or []) if result.result else []
    return {
        "conversation_id": msg.conversation_id,
        "sql": attachment.query.query,
        "statement_id": result.statement_id,
        "columns": columns,
        "rows": rows[:200],
        "truncated": len(rows) > 200,
    }
