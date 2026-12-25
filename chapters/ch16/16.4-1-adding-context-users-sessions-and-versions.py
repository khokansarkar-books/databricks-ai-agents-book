# Building AI Agents on Databricks (January 2027 edition)
# 16.4 Adding context: users, sessions and versions
# As printed in the book. See ERRATA.md for corrections.

@mlflow.trace(span_type=SpanType.AGENT, name="support-supervisor")
def handle(question: str, session_id: str, customer_id: str, channel: str) -> str:
    mlflow.update_current_trace(
        metadata={
            "mlflow.trace.session": session_id,
            "mlflow.trace.user": customer_id,   # an internal ID, never an email
            "app_version": APP_VERSION,
        },
        tags={"channel": channel},
        request_preview=question[:200],
    )
    with mlflow.start_span(name="route", span_type=SpanType.CHAIN) as span:
        route = choose_specialist(question)
        span.set_attributes({"route": route})
    answer = SPECIALISTS[route](question)
    mlflow.update_current_trace(response_preview=answer[:200])
    return answer
