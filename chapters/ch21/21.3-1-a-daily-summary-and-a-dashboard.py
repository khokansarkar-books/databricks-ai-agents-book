# Building AI Agents on Databricks (January 2027 edition)
# 21.3 A daily summary and a dashboard
# As printed in the book. See ERRATA.md for corrections.

# jobs/daily_trace_summary.py — runs every morning
from datetime import datetime, timedelta, timezone
import mlflow
import pandas as pd

exp = mlflow.get_experiment_by_name("/Shared/support-supervisor-traces")
since = int((datetime.now(timezone.utc) - timedelta(days=1)).timestamp() * 1000)

traces = mlflow.search_traces(
    experiment_ids=[exp.experiment_id],
    filter_string=f"tags.channel = 'chat' AND attributes.timestamp_ms > {since}",
    return_type="list",
)

rows = []
for t in traces:
    meta = t.info.trace_metadata
    base = {
        "day": datetime.fromtimestamp(t.info.request_time / 1000, tz=timezone.utc).date(),
        "trace_id": t.info.trace_id,
        "app_version": meta.get("app_version", "unknown"),
        "status": t.info.state,
        "latency_ms": t.info.execution_time_ms,
        "total_tokens": (t.info.token_usage or {}).get("total_tokens"),
    }
    feedback = t.search_assessments(type="feedback")
    for a in feedback or [None]:
        rows.append({**base,
                     "scorer": a.name if a else None,
                     "source": a.source.source_type if a else None,
                     "passed": (a.value in (True, "yes", "pass", "correct")) if a else None})

spark.createDataFrame(pd.DataFrame(rows)).write.mode("append") \
    .saveAsTable("support.ops.trace_feedback_daily")
