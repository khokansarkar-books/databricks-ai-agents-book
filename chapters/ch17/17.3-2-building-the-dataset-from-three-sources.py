# Building AI Agents on Databricks (January 2027 edition)
# 17.3 Building the dataset from three sources
# As printed in the book. See ERRATA.md for corrections.

traces = mlflow.search_traces(
    filter_string="attributes.status = 'OK' AND tags.channel = 'chat'",
    order_by=["attributes.timestamp_ms DESC"],
    max_results=120,
)
dataset = dataset.merge_records(traces)
