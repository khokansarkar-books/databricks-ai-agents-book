# Building AI Agents on Databricks (January 2027 edition)
# 16.7 Querying traces in code
# As printed in the book. See ERRATA.md for corrections.

import mlflow
from mlflow.entities import SpanType

exp = mlflow.get_experiment_by_name("/Shared/support-supervisor-traces")

failed = mlflow.search_traces(
    experiment_ids=[exp.experiment_id],
    filter_string="attributes.status = 'ERROR'",
    max_results=200,
)

slow_chat = mlflow.search_traces(
    experiment_ids=[exp.experiment_id],
    filter_string="attributes.execution_time_ms > 8000 AND tags.channel = 'chat'",
    order_by=["attributes.execution_time_ms DESC"],
    max_results=50,
)

one_session = mlflow.search_traces(
    experiment_ids=[exp.experiment_id],
    filter_string="metadata.`mlflow.trace.session` = 'sess-8812'",
    order_by=["attributes.timestamp_ms ASC"],
    return_type="list",
)
for trace in one_session:
    for span in trace.search_spans(span_type=SpanType.RETRIEVER):
        print(trace.info.trace_id, [d["metadata"]["doc_uri"] for d in span.outputs])
