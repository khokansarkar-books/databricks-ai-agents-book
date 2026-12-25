# Building AI Agents on Databricks (January 2027 edition)
# 17.3 Building the dataset from three sources
# As printed in the book. See ERRATA.md for corrections.

import mlflow
import mlflow.genai.datasets

mlflow.set_experiment("/Shared/support-supervisor-traces")

dataset = mlflow.genai.datasets.create_dataset(
    uc_table_name="support.eval.support_eval",
)
