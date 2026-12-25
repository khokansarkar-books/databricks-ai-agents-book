# Building AI Agents on Databricks (January 2027 edition)
# 16.5 Where traces live
# As printed in the book. See ERRATA.md for corrections.

import os
import mlflow
from mlflow.entities.trace_location import UnityCatalog

mlflow.set_tracking_uri("databricks")
os.environ["MLFLOW_TRACING_SQL_WAREHOUSE_ID"] = "<warehouse-id>"

experiment = mlflow.set_experiment(
    experiment_name="/Shared/support-supervisor-traces",
    trace_location=UnityCatalog(
        catalog_name="support",
        schema_name="agent_traces",
        table_prefix="support",
    ),
)
print(experiment.trace_location.full_otel_spans_table_name)
