# Building AI Agents on Databricks (January 2027 edition)
# 3.6 Hands-on: from laptop to workspace — Step 2 — Prove the IDE can reach the workspace
# As printed in the book. See ERRATA.md for corrections.

from databricks.connect import DatabricksSession

spark = DatabricksSession.builder.serverless().getOrCreate()
spark.sql("SELECT * FROM handbook.support.orders").show()
