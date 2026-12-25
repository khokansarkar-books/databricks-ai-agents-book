# Building AI Agents on Databricks (January 2027 edition)
# 18.7 Turning feedback into test cases
# As printed in the book. See ERRATA.md for corrections.

import mlflow.genai.datasets

dataset = mlflow.genai.datasets.get_dataset("support.eval.support_eval")
dataset = dataset.merge_records(
    mlflow.search_traces(
        experiment_ids=[exp_id],
        filter_string="tags.reviewed = 'true' AND tags.use = 'eval'",
    )
)
