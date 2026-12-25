# Building AI Agents on Databricks (January 2027 edition)
# 16.3 Manual tracing
# As printed in the book. See ERRATA.md for corrections.

with mlflow.start_span(name="route", span_type=SpanType.CHAIN) as span:
    span.set_inputs({"question": question})
    route = choose_specialist(question)
    span.set_outputs({"route": route})
    span.set_attributes({"route": route})
