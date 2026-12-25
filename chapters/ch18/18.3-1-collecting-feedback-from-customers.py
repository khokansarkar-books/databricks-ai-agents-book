# Building AI Agents on Databricks (January 2027 edition)
# 18.3 Collecting feedback from customers
# As printed in the book. See ERRATA.md for corrections.

import mlflow
from fastapi import Depends, FastAPI, HTTPException
from mlflow.entities import AssessmentSource, AssessmentSourceType, SpanType

app = FastAPI()

@app.post("/chat")
@mlflow.trace(span_type=SpanType.AGENT, name="support-chat")
def chat(req: ChatRequest, user=Depends(current_user)) -> dict:
    answer = handle(req.question, session_id=req.session_id,
                    customer_id=user.internal_id, channel="chat")
    trace_id = mlflow.get_current_active_span().trace_id
    return {"answer": answer, "trace_id": trace_id}

@app.post("/feedback")
def feedback(req: FeedbackRequest, user=Depends(current_user)) -> dict:
    trace = mlflow.get_trace(req.trace_id)
    if trace.info.trace_metadata.get("mlflow.trace.user") != user.internal_id:
        raise HTTPException(status_code=403)   # customers rate only their own answers
    mlflow.log_feedback(
        trace_id=req.trace_id,
        name="user_feedback",
        value=req.thumbs_up,
        rationale=req.comment,
        source=AssessmentSource(
            source_type=AssessmentSourceType.HUMAN,
            source_id=user.internal_id,
        ),
    )
    return {"status": "ok"}
